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
from typing import Any, Callable, Optional, overload

import httpx
from cryptography.hazmat.primitives import padding
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes

from wechat_sdk.core.request import renamed_keywords, validate_request
from wechat_sdk.core.responses import ResultT
from wechat_sdk.pay.v2.models.client import DecryptRefundNotificationResponse

from ..._transport import (
    ClientSession,
    raise_http_error,
    send_http,
    send_with_retries,
)
from ...core.response_decoder import decode_body
from ...core.session import add_access_token
from ..result_processor import PAY_SYSTEM_CODES
from ._resource import V2Resource
from .api import PayResources
from .exceptions import (
    PayV2APIError,
    PayV2CryptoError,
    PayV2NetworkError,
    PayV2SystemError,
)
from .frontend import PayV2Frontend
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
    root = ET.Element("xml")
    for name, value in values.items():
        if not re.fullmatch("[A-Za-z_][A-Za-z_0-9]*", name):
            raise ValueError("Invalid payment field name")
        ET.SubElement(root, name).text = str(value)
    return ET.tostring(root, encoding="utf-8")


class PayV2Client(PayResources, ClientSession):
    """Inject a separate certificate-configured HTTP client or PEM certificate/key paths."""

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
        cert_http_client=None,
        cert=None,
        timeout: float = 10,
    ):
        if not app_id or not mch_id or not api_key:
            raise ValueError("V2 app_id, mch_id and api_key are required")
        if cert is not None and cert_http_client is not None:
            raise ValueError("Provide cert or cert_http_client")
        self.secret_id = secret_id
        self._key = api_key
        self._cert_client = cert_http_client
        self._owns_cert = cert is not None
        if cert is not None:
            context = ssl.create_default_context()
            context.load_cert_chain(*cert)
            self._cert_client = httpx.Client(verify=context, timeout=timeout)
        self.app_id = app_id
        self.mch_id = mch_id
        super().__init__(http_client=http_client, timeout=timeout)
        self.response_decoder = ResponseDecoder(self)
        self.result_processor = ResultProcessor(self)
        self._init_resources(self)
        self.frontend = PayV2Frontend(self)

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

    def request(
        self,
        method: str,
        path: str,
        *,
        api=None,
        inject_access_token=True,
        allow_retry=True,
        allow_binary=False,
        allow_csv=False,
        response_decoder=None,
        result_processor=None,
        **options,
    ):
        url = (api or self.api_class)._url(path)
        if options.pop("follow_redirects", False):
            raise ValueError("WeChat API requests cannot follow redirects")
        if inject_access_token:
            add_access_token(self, url, options)
        handle_response = partial(
            self._handle_result,
            method=method,
            url=url,
            result_processor=result_processor,
            allow_binary=allow_binary,
            allow_csv=allow_csv,
            response_decoder=response_decoder,
        )
        return send_with_retries(
            self, method, url, handle_response, allow_retry=allow_retry, **options
        )

    @property
    def appid(self):
        return self.app_id

    @property
    def mchid(self):
        return self.mch_id

    def close(self):
        super().close()
        if self._owns_cert:
            self._cert_client.close()

    def sign(self, fields, algorithm: str = "HMAC-SHA256") -> str:
        return sign_fields(fields, self._key, algorithm)

    def _call(self, url, values, *, response_decoder=None, result_processor=None):
        path = url.path
        http = self._cert_client if path in _CERT_PATHS else self._client
        if http is None:
            raise ValueError("This V2 endpoint requires a merchant TLS certificate")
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
        response = send_http(
            self,
            http.post,
            url,
            content=_encode(params),
            headers={"Content-Type": "text/xml; charset=utf-8"},
            follow_redirects=False,
        )
        return self._handle_result(
            response,
            method="POST",
            url=url,
            result_processor=result_processor,
            algorithm=algorithm,
            response_decoder=response_decoder,
        )

    def _parse_response(self, response, path, *, algorithm=None, **kwargs):
        if (
            algorithm is None
            and path not in _FILES
            and not response.content.lstrip().startswith(b"<")
        ):
            data = decode_body(self, response, **kwargs)
            if isinstance(data, dict):
                self.result_processor.check_error(path, data, response.status_code)
            if not response.is_success:
                raise_http_error(self, response.status_code)
            if isinstance(data, dict) or (
                isinstance(data, bytes)
                and (
                    kwargs.get("allow_binary")
                    or kwargs.get("allow_csv")
                    or kwargs.get("response_decoder") is not None
                )
            ):
                return data
            raise self.system_error(
                "WeChat response must be a JSON object",
                status_code=response.status_code,
            )
        status = response.status_code
        content = response.content
        if (
            response.is_success
            and path in _FILES
            and content
            and not content.removeprefix(b"\xef\xbb\xbf").lstrip().startswith(b"<")
        ):
            decoder = kwargs.get("response_decoder")
            return (
                self.response_decoder.bill(response)
                if decoder is None
                else decoder(response)
            )
        try:
            data = self.response_decoder.xml(response)
        except PayV2SystemError as exc:
            if response.is_success:
                exc.status_code = status
                raise
            data = {}
        self.result_processor.check_return_code(data, response)
        if path not in _UNSIGNED or "sign" in data:
            signature = data.get("sign")
            if (
                not isinstance(signature, str)
                or not signature.isascii()
                or not hmac.compare_digest(
                    self.sign(data, algorithm or "MD5"), signature
                )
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
        self.result_processor.check_result_code(
            data, status, require_result=path != _FACE
        )
        self.result_processor.check_errcode(data, status)
        if not response.is_success:
            raise_http_error(self, status)
        decoder = kwargs.get("response_decoder")
        if decoder is not None and decoder not in (
            self.response_decoder.xml,
            self.response_decoder.bill,
        ):
            return decoder(response)
        return data

    @validate_request
    def decrypt_refund_notification(
        self, body: bytes
    ) -> DecryptRefundNotificationResponse:
        """接口英文名：POST {notify_url}

        该接口用于解密商户收到的 V2 退款结果并返回退款单号和状态。

        :param body: 原始通知报文字节。
        :type body: bytes
        :returns: DecryptRefundNotificationResponse 对象，包含 transaction_id、out_trade_no、refund_id、out_refund_no 等字段。
        :rtype: DecryptRefundNotificationResponse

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
        return _encode(
            {
                "return_code": "SUCCESS" if error is None else "FAIL",
                "return_msg": error or "OK",
            }
        )
