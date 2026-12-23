"""WeChat Pay V2 XML, merchant-key signatures and certificate endpoints."""

import base64
import hashlib
import hmac
import json
import re
import secrets
import ssl
import time
import xml.etree.ElementTree as ET
from functools import partial
from typing import Any, Callable, Mapping, Optional, overload

import httpx
from cryptography.hazmat.primitives import padding
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes

from ..._transport import (
    ClientSession,
    raise_api_error,
    raise_http_error,
)
from ...core.request import renamed_keywords, validate_request
from ...core.responses import ResultT
from .._session import PAY_SYSTEM_CODES
from ._resource import V2Resource
from .exceptions import (
    PayV2APIError,
    PayV2CryptoError,
    PayV2NetworkError,
    PayV2SystemError,
)
from .models.client import DecryptRefundNotificationResponse
from .response_decoder import ResponseDecoder, _xml_fields
from .result_processor import ResultProcessor

_WORK_REDPACK = "/mmpaymkttransfers/sendworkwxredpack"
_WORK_PAYMENT = "/mmpaymkttransfers/promotion/paywwsptrans2pocket"
_WORK_PAYMENT_QUERY = "/mmpaymkttransfers/promotion/querywwsptrans2pocket"
_WORK_SIGNATURE_FIELDS = {
    _WORK_REDPACK: (
        "act_name",
        "mch_billno",
        "mch_id",
        "nonce_str",
        "re_openid",
        "total_amount",
        "wxappid",
    ),
    _WORK_PAYMENT: (
        "amount",
        "appid",
        "desc",
        "mch_id",
        "nonce_str",
        "openid",
        "partner_trade_no",
        "ww_msg_type",
    ),
}
_CERT_PATHS = {
    _WORK_REDPACK,
    _WORK_PAYMENT,
    _WORK_PAYMENT_QUERY,
    "/mmpaymkttransfers/queryworkwxredpack",
    "/secapi/pay/reverse",
    "/secapi/pay/refund",
    "/pay/downloadfundflow",
    "/mmpaymkttransfers/sendredpack",
    "/mmpaymkttransfers/gethbinfo",
}
_FILES = {"/pay/downloadbill", "/pay/downloadfundflow"}
_UNSIGNED = {
    _WORK_PAYMENT,
    _WORK_PAYMENT_QUERY,
    "/mmpaymkttransfers/sendredpack",
    "/mmpaymkttransfers/gethbinfo",
    "/payitil/report",
}
_FACE = "/face/get_wxpayface_authinfo"


def sign_fields(values, key: str, algorithm: str) -> str:
    """计算微信支付 V2 字段签名.

    Args:
        values: 待处理的字段值。
        key (str): 签名或加密所用的密钥。
        algorithm (str): 签名算法。

    Returns:
        str: 按指定算法计算的签名。
    """
    pairs = [
        f"{k}={v}"
        for k, v in sorted(values.items())
        if k != "sign" and v not in (None, "")
    ]
    message = "&".join([*pairs, "key=" + key]).encode()
    if algorithm == "MD5":
        return hashlib.md5(message).hexdigest().upper()
    if algorithm == "HMAC-SHA256":
        return hmac.new(key.encode(), message, hashlib.sha256).hexdigest().upper()
    raise ValueError("Unknown V2 signing algorithm")


def _encode(values):
    """将支付字段编码为 XML 字节串.

    Args:
        values: 待处理的字段值。

    Returns:
        编码后的消息字节。
    """
    root = ET.Element("xml")
    for name, value in values.items():
        if not re.fullmatch("[A-Za-z_][A-Za-z_0-9]*", name):
            raise ValueError("Invalid payment field name")
        ET.SubElement(root, name).text = str(value)
    return ET.tostring(root, encoding="utf-8")


class PayV2Client(ClientSession):
    """Inject a separate certificate-configured HTTP client or PEM certificate/key paths.

    Attributes:
        api_class: 请求使用的默认资源类。
        api_error: 微信返回业务错误时使用的异常类型。
        system_codes: 按系统异常处理的微信错误码。
        network_error: 网络传输失败时使用的异常类型。
        system_error: 系统错误对应的异常类型。
        secret_id: 当前账号的应用密钥。
        app_id: 应用 AppID。
        mch_id: 商户号。
        response_decoder: 响应解码器。
        result_processor: 处理协议校验后的业务数据的对象。
        appid: 应用 AppID。
        mchid: 商户号。
    """

    api_class = V2Resource
    api_error = PayV2APIError
    system_codes = PAY_SYSTEM_CODES
    network_error = PayV2NetworkError
    system_error = PayV2SystemError

    @renamed_keywords(appid="app_id", mchid="mch_id")
    def __init__(
        self,
        *,
        app_id: str,
        mch_id: str,
        api_key: str,
        secret_id: Optional[str] = None,
        http_client=None,
        async_http_client=None,
        cert_http_client=None,
        async_cert_http_client=None,
        cert=None,
        timeout: float = 10,
    ):
        """配置 PayV2Client 的调用凭据和 HTTP 连接.

        Args:
            app_id (str): 当前应用的 AppID。
            mch_id (str): 商户号。
            api_key (str): 商户配置的 API 密钥。
            secret_id (Optional[str]): 当前账号的应用密钥。
            http_client: 执行请求的 HTTP 客户端。
            async_http_client: 供异步请求复用的 HTTP 客户端。
            cert_http_client: 配置商户证书的同步 HTTP 客户端。
            async_cert_http_client: 配置商户证书的异步 HTTP 客户端。
            cert: 商户证书配置。
            timeout (float): HTTP 请求超时配置。
        """
        if not app_id or not mch_id or not api_key:
            raise ValueError("V2 app_id, mch_id and api_key are required")
        if cert is not None and (
            cert_http_client is not None or async_cert_http_client is not None
        ):
            raise ValueError("Provide cert or cert_http_client")
        self.secret_id = secret_id
        self._key = api_key
        self._cert_client = cert_http_client
        self._async_cert_client = async_cert_http_client
        self._cert_context = None
        self._owns_cert = cert is not None
        if cert is not None:
            context = ssl.create_default_context()
            context.load_cert_chain(*cert)
            self._cert_context = context
            self._cert_client = httpx.Client(verify=context, timeout=timeout)
        self.app_id = app_id
        self.mch_id = mch_id
        super().__init__(
            http_client=http_client,
            async_http_client=async_http_client,
            timeout=timeout,
        )
        self.response_decoder = ResponseDecoder()
        self.result_processor = ResultProcessor(self.system_error)

    @overload
    def request(
        self,
        method: str,
        path: str,
        *,
        result_processor: Callable[[Any], ResultT],
        **options: Any,
    ) -> ResultT: ...
    @overload
    def request(
        self, method: str, path: str, *, result_processor: None = None, **options: Any
    ) -> Any: ...

    @renamed_keywords(json="json_body")
    def request(
        self,
        method: str,
        path: str,
        *,
        api=None,
        data: Optional[Mapping[str, Any]] = None,
        json_body: Optional[Mapping[str, Any]] = None,
        require_cert: bool = False,
        response_decoder=None,
        result_processor=None,
    ):
        """Send the business fields from data or json_body (also accepted as json) as signed V2 XML.

        Known certificate endpoints use merchant TLS automatically. Set
        require_cert for an additional endpoint that requires a certificate.

        Args:
            method (str): HTTP 请求方法。
            path (str): 接口相对路径。
            api: 提供域名和路径校验的资源类。
            data (Optional[Mapping[str, Any]]): 待处理的数据。
            json_body (Optional[Mapping[str, Any]]): 以 JSON 形式提供的业务字段。
            require_cert (bool): 是否使用商户证书。
            response_decoder: 将 HTTP 响应解码为业务数据的函数。
            result_processor: 协议校验成功后调用的结果处理器。

        Returns:
            解码后的响应或结果处理器返回的对象。
        """
        return self._payment_request(
            False,
            method,
            path,
            api=api,
            response_decoder=response_decoder,
            result_processor=result_processor,
            data=data,
            json_body=json_body,
            require_cert=require_cert,
        )

    @renamed_keywords(json="json_body")
    async def _arequest(self, method, path, **options):
        """异步发送接口请求并处理响应.

        Args:
            method: HTTP 请求方法。
            path: 接口相对路径。
            **options: 本次请求的查询参数、正文、请求头等选项。

        Returns:
            解码后的响应或结果处理器返回的对象。
        """
        self._ensure_open()
        return await self._payment_request(True, method, path, **options)

    def _payment_request(
        self,
        asynchronous,
        method: str,
        path: str,
        *,
        api=None,
        data: Optional[Mapping[str, Any]] = None,
        json_body: Optional[Mapping[str, Any]] = None,
        require_cert: bool = False,
        response_decoder=None,
        result_processor=None,
    ):
        """构造支付请求并校验返回结果.

        Args:
            asynchronous: 是否使用异步请求。
            method (str): HTTP 请求方法。
            path (str): 接口相对路径。
            api: 提供域名和路径校验的资源类。
            data (Optional[Mapping[str, Any]]): 待处理的数据。
            json_body (Optional[Mapping[str, Any]]): 以 JSON 形式提供的业务字段。
            require_cert (bool): 是否使用商户证书。
            response_decoder: 将 HTTP 响应解码为业务数据的函数。
            result_processor: 协议校验成功后调用的结果处理器。

        Returns:
            处理器转换后的业务结果，异步调用时为相应的可等待对象。
        """
        if method.upper() != "POST":
            raise ValueError("WeChat Pay V2 XML requests require POST")
        if data is not None and json_body is not None:
            raise ValueError("Provide V2 business fields in either data or json_body")
        values = data if json_body is None else json_body
        if values is not None and not isinstance(values, Mapping):
            raise TypeError("V2 business fields must be a mapping")
        if api is None and path == _FACE:
            from .api.face import FaceAPI

            api = FaceAPI
        return self._post_xml(
            (api or self.api_class)._url(path),
            values if values is not None else {},
            require_cert=require_cert,
            asynchronous=asynchronous,
            result_processor=result_processor,
            response_decoder=response_decoder,
        )

    @property
    def appid(self):
        """读取兼容字段对应的应用 ID.

        Returns:
            应用 ID 字符串。
        """
        return self.app_id

    @property
    def mchid(self):
        """读取兼容字段对应的商户号.

        Returns:
            商户号字符串。
        """
        return self.mch_id

    def close(self):
        """关闭客户端持有的连接资源."""
        super().close()
        if self._owns_cert:
            self._cert_client.close()

    def sign(self, fields, algorithm: str = "HMAC-SHA256") -> str:
        """使用商户凭据生成签名.

        Args:
            fields: 业务字段及其取值。
            algorithm (str): 签名算法。

        Returns:
            str: 商户签名字符串。
        """
        return sign_fields(fields, self._key, algorithm)

    def _post_xml(
        self,
        url,
        values,
        *,
        asynchronous,
        require_cert,
        response_decoder,
        result_processor,
    ):
        """发送已签名的 XML 请求.

        Args:
            url: 请求地址。
            values: 待处理的字段值。
            asynchronous: 是否使用异步请求。
            require_cert: 是否使用商户证书。
            response_decoder: 将 HTTP 响应解码为业务数据的函数。
            result_processor: 协议校验成功后调用的结果处理器。

        Returns:
            处理器转换后的业务结果，异步调用时为相应的可等待对象。
        """
        path = url.path
        if require_cert or path in _CERT_PATHS:
            if asynchronous and self._cert_context and self._async_cert_client is None:
                self._async_cert_client = self._new_async_pool(
                    verify=self._cert_context
                )
            http_client = (
                self._async_cert_client if asynchronous else None
            ) or self._cert_client
            if http_client is None:
                raise ValueError("This V2 endpoint requires a merchant TLS certificate")
        else:
            http_client = self._async_client if asynchronous else self._client
        params = {k: v for k, v in values.items() if v is not None}
        for name in ("detail", "scene_info", "trades", "attach"):
            if isinstance(params.get(name), (dict, list)):
                params[name] = json.dumps(
                    params[name], ensure_ascii=False, separators=(",", ":")
                )
        app_key = (
            "wxappid"
            if path.endswith("/sendredpack") or path == _WORK_REDPACK
            else "appid"
        )
        if {
            "appid",
            "wxappid",
            "mch_id",
            "app_id",
            "mchid",
            "api_key",
            "sign",
            "cert",
            "secret_id",
        } & values.keys():
            raise ValueError("Configure V2 request credentials on the client")
        params[app_key] = self.app_id
        params["mch_id"] = self.mch_id
        if not path.startswith("/cgi-bin/"):
            params.setdefault("nonce_str", secrets.token_hex(16))
        if path == _FACE:
            params.setdefault("now", int(time.time()))
            params.setdefault("version", "1")
            params.setdefault("sign_type", "MD5")
        if path == "/pay/downloadfundflow":
            if params.setdefault("sign_type", "HMAC-SHA256") != "HMAC-SHA256":
                raise ValueError("Fund flow bills require HMAC-SHA256")
        algorithm = params.get("sign_type", "MD5")
        if (
            path in _UNSIGNED
            or path.startswith("/cgi-bin/")
            or path == "/tools/authcodetoopenid"
        ) and algorithm != "MD5":
            raise ValueError("This V2 endpoint requires MD5")
        if path in _WORK_SIGNATURE_FIELDS:
            if "workwx_sign" in params or algorithm != "MD5":
                raise ValueError("The client computes WeCom V2 signatures using MD5")
            secret = self._require_credential("secret_id")
            pairs = [
                f"{k}={params[k]}"
                for k in _WORK_SIGNATURE_FIELDS[path]
                if params.get(k) not in (None, "")
            ]
            message = "&".join([*pairs, "secret=" + secret]).encode()
            params["workwx_sign"] = hashlib.md5(message).hexdigest().upper()
        params["sign"] = self.sign(params, algorithm)
        handle_response = partial(
            self._handle_result,
            method="POST",
            url=url,
            result_processor=result_processor,
            algorithm=algorithm,
            response_decoder=response_decoder,
        )
        return self._exchange(
            asynchronous,
            handle_response,
            http_client.post,
            url,
            content=_encode(params),
            headers={"Content-Type": "text/xml; charset=utf-8"},
            follow_redirects=False,
        )

    def _check_return_code(self, data, response):
        """检查支付 V2 的通信结果.

        Args:
            data: 待处理的数据。
            response: 原始 HTTP 响应。
        """
        status = response.status_code
        if not data.get("return_code"):
            if not response.is_success:
                raise_http_error(self, status)
            raise PayV2SystemError(
                f"WeChat Pay V2 returned HTTP {status} without a return_code",
                status_code=status,
            )
        if data["return_code"] != "SUCCESS":
            raise_api_error(
                self,
                data.get("error_code") or data.get("err_code") or data["return_code"],
                data.get("return_msg", ""),
                status,
            )

    def _check_result_code(self, data, status, *, require_result):
        """检查支付 V2 的业务结果.

        Args:
            data: 待处理的数据。
            status: HTTP 状态码。
            require_result: 是否要求返回业务结果码。
        """
        if require_result and not data.get("result_code"):
            raise PayV2SystemError("Missing V2 result_code", status_code=status)
        if data.get("result_code", "SUCCESS") != "SUCCESS":
            raise_api_error(
                self,
                data.get("err_code", "FAIL"),
                data.get("err_code_des", ""),
                status,
            )

    def _parse_response(self, response, path, *, algorithm, response_decoder=None):
        """解码响应正文并检查协议错误.

        Args:
            response: 原始 HTTP 响应。
            path: 接口相对路径。
            algorithm: 签名算法。
            response_decoder: 将 HTTP 响应解码为业务数据的函数。

        Returns:
            协议校验通过后的业务数据。
        """
        status = response.status_code
        content = response.content
        if (
            response.is_success
            and path in _FILES
            and content
            and not content.removeprefix(b"\xef\xbb\xbf").lstrip().startswith(b"<")
        ):
            return (
                self.response_decoder.bill(response)
                if response_decoder is None
                else response_decoder(response)
            )
        try:
            data = self.response_decoder.xml(response)
        except PayV2SystemError as exc:
            if response.is_success:
                exc.status_code = status
                raise
            data = {}
        self._check_return_code(data, response)
        if path not in _UNSIGNED or "sign" in data:
            signature = data.get("sign")
            if (
                not isinstance(signature, str)
                or not signature.isascii()
                or not hmac.compare_digest(self.sign(data, algorithm), signature)
            ):
                raise PayV2CryptoError("Invalid V2 response signature")
        app_key = (
            "wxappid"
            if path.endswith("/sendredpack") or path == _WORK_REDPACK
            else "appid"
        )
        if (
            data.get("mch_id", self.mch_id) != self.mch_id
            or data.get(app_key, self.app_id) != self.app_id
        ):
            raise PayV2CryptoError("Unexpected V2 response merchant or app")
        self._check_result_code(data, status, require_result=path != _FACE)
        self._check_errcode(data, status)
        if not response.is_success:
            raise_http_error(self, status)
        if response_decoder is not None and response_decoder not in (
            self.response_decoder.xml,
            self.response_decoder.bill,
        ):
            return response_decoder(response)
        return data

    @validate_request
    def decrypt_refund_notification(
        self, body: bytes
    ) -> DecryptRefundNotificationResponse:
        """接口英文名：POST {notify_url}.

        该接口用于解密商户收到的 V2 退款结果并返回退款单号和状态。

        Args:
            body (bytes): 原始通知报文字节。

        Returns:
            DecryptRefundNotificationResponse: 包含 transaction_id、out_trade_no、refund_id、out_refund_no 等字段。

        Notes:
            https://pay.weixin.qq.com/doc/v2/merchant/4011940955.md
        """
        envelope = _xml_fields(body, "xml")
        if (
            envelope.get("return_code") != "SUCCESS"
            or envelope.get("mch_id") != self.mch_id
            or envelope.get("appid") != self.app_id
        ):
            raise PayV2CryptoError(
                "Unexpected V2 refund notification merchant or status"
            )
        key = hashlib.md5(self._key.encode()).hexdigest().encode()
        try:
            cipher = Cipher(algorithms.AES(key), modes.ECB()).decryptor()
            padded = (
                cipher.update(base64.b64decode(envelope["req_info"], validate=True))
                + cipher.finalize()
            )
            unpad = padding.PKCS7(128).unpadder()
            plaintext = unpad.update(padded) + unpad.finalize()
        except (ValueError, KeyError) as exc:
            raise PayV2CryptoError("Invalid V2 refund notification ciphertext") from exc
        data = _xml_fields(plaintext, "root")
        if not data.get("out_refund_no") or not data.get("refund_status"):
            raise PayV2CryptoError("Incomplete V2 refund notification")
        return self.result_processor.refund_notification(data)

    @staticmethod
    def refund_acknowledgement(error: Optional[str] = None) -> bytes:
        """构造退款通知的 XML 应答.

        Args:
            error (Optional[str]): 要报告的异常。

        Returns:
            bytes: 退款通知的确认正文。
        """
        return _encode(
            {
                "return_code": "SUCCESS" if error is None else "FAIL",
                "return_msg": error or "OK",
            }
        )
