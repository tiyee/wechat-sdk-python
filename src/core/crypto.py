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
    Protocol,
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
    return json.dumps(
        value, ensure_ascii=False, separators=(",", ":"), allow_nan=False
    ).encode()


def _b64(value: bytes) -> str:
    return base64.b64encode(value).decode("ascii")


@dataclass(frozen=True, repr=False)
class APIEncryption:
    """API 安全配置。key 为解码后的 32 字节密钥，平台公钥按后台证书编号索引。"""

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
        if len(key) != 32:
            raise ValueError("AES-256-GCM requires a 32-byte key")
        object.__setattr__(self, "app_id", app_id)
        object.__setattr__(self, "key_serial", key_serial)
        object.__setattr__(self, "key", key)
        object.__setattr__(self, "private_key", private_key)
        object.__setattr__(self, "platform_keys", platform_keys)

    @property
    def appid(self) -> str:
        return self.app_id


class EncryptionSettings(TypedDict):
    key_serial: str
    key: bytes
    private_key: rsa.RSAPrivateKey
    platform_keys: Mapping[str, rsa.RSAPublicKey]


EncryptionConfig = Union[APIEncryption, EncryptionSettings]


def _aad(config: APIEncryption, url: str, timestamp: str) -> bytes:
    return f"{url}|{config.app_id}|{timestamp}|{config.key_serial}".encode()


def _message(config: APIEncryption, url: str, timestamp: str, content: bytes) -> bytes:
    return f"{url}\n{config.app_id}\n{timestamp}\n".encode() + content


def _seal(
    config: APIEncryption, url: str, fields: Dict[str, Any]
) -> Tuple[bytes, Dict[str, str]]:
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


class _EncryptedResponseDecoder(Protocol):
    def encrypted(self, response: httpx.Response) -> Dict[str, Any]: ...


class _APIEncryptionMixin:
    """Client methods for WeChat service communication encryption."""

    if TYPE_CHECKING:
        system_error: type[WeChatSystemError]
        response_decoder: _EncryptedResponseDecoder

    encryption: Optional[APIEncryption] = None

    def _configure_encryption(
        self, app_id: Optional[str], encryption: Optional[EncryptionConfig]
    ) -> Optional[str]:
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
        """使用服务通信密钥加密请求字段，返回密文请求体和签名请求头。"""
        if self.encryption is None:
            raise ValueError("Configure encryption on the client")
        endpoint = str(httpx.URL(url).copy_with(query=None))
        return _seal(self.encryption, endpoint, fields)

    def decrypt_response(self, response: httpx.Response) -> Dict[str, Any]:
        """使用平台公钥验证微信服务通信响应签名，并解密响应内容。"""
        if self.encryption is None:
            raise ValueError("Configure encryption on the client")
        check_unsigned_gateway(self, response, "wechatmp-")
        return cast(Dict[str, Any], _open(self.encryption, response, self.system_error))

    def _decrypt_image_response(
        self, response: httpx.Response
    ) -> Union[Dict[str, Any], bytes]:
        if self.encryption is None:
            raise ValueError("Configure encryption on the client")
        check_unsigned_gateway(self, response, "wechatmp-")
        return _open(self.encryption, response, self.system_error, allow_image=True)

    def _encryptable_request(
        self,
        method: str,
        api,
        path: str,
        *,
        asynchronous=False,
        params: Optional[Dict[str, Any]] = None,
        json: Optional[Dict[str, Any]] = None,
        request_parser: Optional[RequestParser] = None,
        **options: Any,
    ):
        if request_parser is not None:
            json = parse_body(json, request_parser)
        client = cast("AccountTokenSession", self)
        request = client.arequest if asynchronous else client.request
        if self.encryption is None:
            return request(method, path, api=api, params=params, json=json, **options)
        content, headers = self.encrypt_request(
            api._url(path), {**(params or {}), **(json or {})}
        )
        options["response_decoder"] = (
            self._decrypt_image_response
            if options.get("allow_binary")
            else self.response_decoder.encrypted
        )
        return request(
            "POST", path, api=api, headers=headers, content=content, **options
        )
