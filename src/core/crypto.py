"""WeChat API encryption using AES-256-GCM and RSA-PSS."""

import base64
import json
import os
import time
from dataclasses import dataclass
from typing import (
    TYPE_CHECKING,
    Any,
    Dict,
    Mapping,
    Optional,
    Tuple,
    TypedDict,
    Union,
    cast,
)

import httpx
from cryptography.exceptions import InvalidSignature, InvalidTag
from cryptography.hazmat.primitives import hashes
from cryptography.hazmat.primitives.asymmetric import padding, rsa
from cryptography.hazmat.primitives.ciphers.aead import AESGCM

from .._transport import check_unsigned_gateway
from .exceptions import WeChatSystemError
from .request import RequestParser, parse_body, renamed_keywords

if TYPE_CHECKING:
    from .._account_client import AccountTokenSession


_PSS = padding.PSS(mgf=padding.MGF1(hashes.SHA256()), salt_length=32)


def _json(value: Any) -> bytes:
    """序列化请求中的 JSON 数据.

    Args:
        value (Any): 需要序列化的业务数据。

    Returns:
        bytes: 序列化后的 UTF-8 字节串。
    """
    return json.dumps(
        value, ensure_ascii=False, separators=(",", ":"), allow_nan=False
    ).encode()


def _b64(value: bytes) -> str:
    """将字节串编码为 Base64 文本.

    Args:
        value (bytes): 需要编码的原始字节。

    Returns:
        str: 编码后的 Base64 字符串。
    """
    return base64.b64encode(value).decode("ascii")


@dataclass(frozen=True, repr=False)
class APIEncryption:
    """API 安全配置.

    key 为解码后的 32 字节密钥，平台公钥按后台证书编号索引。

    Attributes:
        app_id: 应用 AppID。
        key_serial: 密钥序列号。
        key: 接口加密密钥。
        private_key: 私钥。
        platform_keys: 按序列号索引的平台公钥。
        appid: 应用 AppID。
    """

    app_id: str
    key_serial: str
    key: bytes
    private_key: rsa.RSAPrivateKey
    platform_keys: Mapping[str, rsa.RSAPublicKey]

    @renamed_keywords(appid="app_id")
    def __init__(
        self,
        app_id: str,
        key_serial: str,
        key: bytes,
        private_key: rsa.RSAPrivateKey,
        platform_keys: Mapping[str, rsa.RSAPublicKey],
    ) -> None:
        """绑定应用及服务通信加密使用的密钥.

        Args:
            app_id (str): 当前应用的 AppID。
            key_serial (str): 密钥序列号。
            key (bytes): 签名或加密所用的密钥。
            private_key (rsa.RSAPrivateKey): 商户或应用私钥。
            platform_keys (Mapping[str, rsa.RSAPublicKey]): 按序列号索引的平台公钥。
        """
        if len(key) != 32:
            raise ValueError("AES-256-GCM requires a 32-byte key")
        object.__setattr__(self, "app_id", app_id)
        object.__setattr__(self, "key_serial", key_serial)
        object.__setattr__(self, "key", key)
        object.__setattr__(self, "private_key", private_key)
        object.__setattr__(self, "platform_keys", platform_keys)

    @property
    def appid(self) -> str:
        """读取兼容字段对应的应用 ID.

        Returns:
            str: 应用 ID 字符串。
        """
        return self.app_id


class EncryptionSettings(TypedDict):
    """配置服务通信加密所需的密钥及证书.

    Attributes:
        key_serial: 密钥序列号。
        key: 接口加密密钥。
        private_key: 私钥。
        platform_keys: 按序列号索引的平台公钥。
    """

    key_serial: str
    key: bytes
    private_key: rsa.RSAPrivateKey
    platform_keys: Mapping[str, rsa.RSAPublicKey]


EncryptionConfig = Union[APIEncryption, EncryptionSettings]


def _aad(config: APIEncryption, url: str, timestamp: str) -> bytes:
    """构造消息加密使用的附加认证数据.

    Args:
        config (APIEncryption): 业务配置。
        url (str): 请求地址。
        timestamp (str): 参与校验或签名的时间戳。

    Returns:
        bytes: 用于认证的附加数据字节。
    """
    return f"{url}|{config.app_id}|{timestamp}|{config.key_serial}".encode()


def _message(config: APIEncryption, url: str, timestamp: str, content: bytes) -> bytes:
    """按协议排列待签名的消息字段.

    Args:
        config (APIEncryption): 业务配置。
        url (str): 请求地址。
        timestamp (str): 参与校验或签名的时间戳。
        content (bytes): 响应正文。

    Returns:
        bytes: 按协议拼接的消息字节。
    """
    return f"{url}\n{config.app_id}\n{timestamp}\n".encode() + content


def _seal(
    config: APIEncryption, url: str, fields: Dict[str, Any]
) -> Tuple[bytes, Dict[str, str]]:
    """加密请求体并构造相应的请求头.

    Args:
        config (APIEncryption): 业务配置。
        url (str): 请求地址。
        fields (Dict[str, Any]): 业务字段及其取值。

    Returns:
        Tuple[bytes, Dict[str, str]]: 加密后的正文和请求头。
    """
    timestamp = int(time.time())
    iv = os.urandom(12)
    payload = dict(
        fields, _appid=config.app_id, _n=_b64(os.urandom(18)), _timestamp=timestamp
    )
    sealed = AESGCM(config.key).encrypt(
        iv, _json(payload), _aad(config, url, str(timestamp))
    )
    content = _json(
        {"iv": _b64(iv), "data": _b64(sealed[:-16]), "authtag": _b64(sealed[-16:])}
    )
    signature = config.private_key.sign(
        _message(config, url, str(timestamp), content), _PSS, hashes.SHA256()
    )
    return content, {
        "Content-Type": "application/json",
        "Wechatmp-AppId": config.app_id,
        "Wechatmp-TimeStamp": str(timestamp),
        "Wechatmp-Signature": _b64(signature),
    }


def _open(
    config: APIEncryption,
    response: httpx.Response,
    system_error,
    *,
    allow_image: bool = False,
) -> Union[Dict[str, Any], bytes]:
    """校验并解密接口响应.

    Args:
        config (APIEncryption): 业务配置。
        response (httpx.Response): 原始 HTTP 响应。
        system_error: 协议校验失败时使用的异常类型。
        allow_image (bool): 是否允许返回图片。

    Returns:
        Union[Dict[str, Any], bytes]: 解密后的业务字段或原始文件字节。
    """
    url = str(response.request.url.copy_with(query=None))
    headers = response.headers
    try:
        ts = headers["Wechatmp-TimeStamp"]
        if (
            headers["Wechatmp-AppId"] != config.app_id
            or abs(time.time() - int(ts)) > 300
        ):
            raise ValueError
        suffix = (
            "" if headers["Wechatmp-Serial"] in config.platform_keys else "-Deprecated"
        )
        key = config.platform_keys[headers["Wechatmp-Serial" + suffix]]
        signature = base64.b64decode(
            headers["Wechatmp-Signature" + suffix], validate=True
        )
        key.verify(
            signature,
            _message(config, url, ts, response.content),
            _PSS,
            hashes.SHA256(),
        )
        envelope = response.json()
        iv, data, tag = (
            base64.b64decode(envelope[k], validate=True)
            for k in ("iv", "data", "authtag")
        )
        if len(iv) != 12 or len(tag) != 16:
            raise ValueError
        decrypted = AESGCM(config.key).decrypt(iv, data + tag, _aad(config, url, ts))
        # Binary replies have no inner JSON fields. The authenticated URL, AppID
        # and timestamp above bind the image to this signed response.
        if allow_image and decrypted.startswith(
            (b"\x89PNG\r\n\x1a\n", b"\xff\xd8\xff")
        ):
            return decrypted
        plain = json.loads(decrypted)
        if (
            not isinstance(plain, dict)
            or plain.pop("_appid") != config.app_id
            or plain.pop("_timestamp") != int(ts)
        ):
            raise ValueError
        plain.pop("_n")
        return plain
    except (KeyError, ValueError, TypeError, InvalidTag, InvalidSignature):
        pass
    raise system_error(
        "Invalid encrypted WeChat response", status_code=response.status_code
    )


class _APIEncryptionMixin:
    """Client methods for WeChat service communication encryption.

    Attributes:
        encryption: 通信加密配置。
    """

    if TYPE_CHECKING:
        system_error: type[WeChatSystemError]

    encryption: Optional[APIEncryption] = None

    def _configure_encryption(
        self, app_id: Optional[str], encryption: Optional[EncryptionConfig]
    ) -> Optional[str]:
        """核对账号标识并配置接口加密.

        Args:
            app_id (Optional[str]): 当前应用的 AppID。
            encryption (Optional[EncryptionConfig]): 接口加密所需的密钥和证书配置。

        Returns:
            Optional[str]: 配置对应的应用 ID。
        """
        if isinstance(encryption, APIEncryption):
            if app_id is not None and app_id != encryption.app_id:
                raise ValueError("Encryption AppID must match the client")
            app_id = encryption.app_id
        elif encryption is not None:
            if not app_id:
                raise ValueError(
                    "Configure app_id on the client for content encryption"
                )
            encryption = APIEncryption(app_id=app_id, **encryption)
        self.encryption = encryption
        return app_id

    def encrypt_request(
        self, url: Union[str, httpx.URL], fields: Dict[str, Any]
    ) -> Tuple[bytes, Dict[str, str]]:
        """使用服务通信密钥加密请求字段，返回密文请求体和签名请求头.

        Args:
            url (Union[str, httpx.URL]): 请求地址。
            fields (Dict[str, Any]): 业务字段及其取值。

        Returns:
            Tuple[bytes, Dict[str, str]]: 加密后的正文和请求头。
        """
        if self.encryption is None:
            raise ValueError("Configure encryption on the client")
        endpoint = str(httpx.URL(url).copy_with(query=None))
        return _seal(self.encryption, endpoint, fields)

    def decrypt_response(self, response: httpx.Response) -> Dict[str, Any]:
        """使用平台公钥验证微信服务通信响应签名，并解密响应内容.

        Args:
            response (httpx.Response): 原始 HTTP 响应。

        Returns:
            Dict[str, Any]: 完成验签和解密的业务字段。
        """
        if self.encryption is None:
            raise ValueError("Configure encryption on the client")
        check_unsigned_gateway(self, response, "wechatmp-")
        return cast(Dict[str, Any], _open(self.encryption, response, self.system_error))

    def _decrypt_image_response(
        self, response: httpx.Response
    ) -> Union[Dict[str, Any], bytes]:
        """读取图片内容或解密结构化响应.

        Args:
            response (httpx.Response): 原始 HTTP 响应。

        Returns:
            Union[Dict[str, Any], bytes]: 解密后的 JSON 数据或图片字节。
        """
        if self.encryption is None:
            raise ValueError("Configure encryption on the client")
        check_unsigned_gateway(self, response, "wechatmp-")
        return _open(self.encryption, response, self.system_error, allow_image=True)

    @renamed_keywords(json="json_body")
    def _encryptable_request(
        self,
        method: str,
        api,
        path: str,
        *,
        asynchronous=False,
        params: Optional[Dict[str, Any]] = None,
        json_body: Optional[Dict[str, Any]] = None,
        request_parser: Optional[RequestParser] = None,
        **options: Any,
    ):
        """根据加密配置发送接口请求.

        Args:
            method (str): HTTP 请求方法。
            api: 提供域名和路径校验的资源类。
            path (str): 接口相对路径。
            asynchronous: 是否使用异步请求。
            params (Optional[Dict[str, Any]]): URL 查询参数。
            json_body (Optional[Dict[str, Any]]): 以 JSON 形式提供的业务字段。
            request_parser (Optional[RequestParser]): 用于校验和转换请求体的函数。
            **options (Any): 本次请求的查询参数、正文、请求头等选项。

        Returns:
            处理器转换后的业务结果，异步调用时为相应的可等待对象。
        """
        request_body = (
            parse_body(json_body, request_parser)
            if request_parser is not None
            else json_body
        )
        client = cast("AccountTokenSession", self)
        request = client.arequest if asynchronous else client.request
        if self.encryption is None:
            return request(
                method, path, api=api, params=params, json=request_body, **options
            )
        content, headers = self.encrypt_request(
            api._url(path), {**(params or {}), **(request_body or {})}
        )
        options["response_decoder"] = (
            self._decrypt_image_response
            if options.get("allow_binary")
            else self.decrypt_response
        )
        return request(
            "POST", path, api=api, headers=headers, content=content, **options
        )
