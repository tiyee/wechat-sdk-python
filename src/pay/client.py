"""Authenticated WeChat Pay API v3 client using RSA credentials."""

import hashlib
import mimetypes
import time
from copy import deepcopy
from functools import partial
from pathlib import Path
from typing import Any, Callable, Mapping, Optional, Sequence, overload

import httpx

from .._transport import check_unsigned_gateway
from ..core.request import RequestParser, parse_body, renamed_keywords
from ..core.responses import ResultT
from ._resource import PayResource
from ._session import PAY_SYSTEM_CODES, PayJSONSession
from .exceptions import PayAPIError, PayNetworkError, PaySystemError
from .models.merchant_service.images import UploadImageMetadata
from .response_decoder import ResponseDecoder
from .result_processor import ResultProcessor
from .sign import (
    MerchantCredential,
    PayCryptoError,
    PlatformCredential,
    decrypt_resource,
)
from .utils._payment import build_payment_request, signature_input


class PayV3Client(PayJSONSession):
    """Sign API v3 requests and verify WeChat Pay responses.

    Supply the current encryption key first, followed by other trusted keys
    for signature verification during rotation. Downloads verify the file digest.
    """

    api_class = PayResource
    api_error = PayAPIError
    system_codes = PAY_SYSTEM_CODES
    network_error = PayNetworkError
    system_error = PaySystemError

    @renamed_keywords(wechatpay_serial="wechat_pay_serial")
    def __init__(
        self,
        *,
        merchant: MerchantCredential,
        platforms: Sequence[PlatformCredential],
        app_id: Optional[str] = None,
        wechat_pay_serial: Optional[str] = None,
        api_v3_key: Optional[bytes] = None,
        timeout: float = 10.0,
        http_client: Optional[httpx.Client] = None,
        async_http_client: Optional[httpx.AsyncClient] = None,
    ) -> None:
        if api_v3_key is not None and (
            not isinstance(api_v3_key, bytes) or len(api_v3_key) != 32
        ):
            raise ValueError("Expected a 32-byte API v3 key")
        if not platforms:
            raise ValueError("At least one trusted platform credential is required")
        self.merchant = merchant
        self.platforms = {p.identifier: p for p in platforms}
        if len(self.platforms) != len(platforms):
            raise ValueError("Duplicate platform credential identifier")
        if wechat_pay_serial is not None and wechat_pay_serial not in self.platforms:
            raise PayCryptoError("Unknown encryption credential")
        self._encryption_platform = (
            self.platforms[wechat_pay_serial]
            if wechat_pay_serial is not None
            else platforms[0]
        )
        self.api_v3_key = api_v3_key
        self.app_id = app_id
        self.mch_id = merchant.mch_id
        super().__init__(
            timeout=timeout,
            http_client=http_client,
            async_http_client=async_http_client,
        )
        self.response_decoder = ResponseDecoder()
        self.result_processor = ResultProcessor(self.system_error)

    def sign(self, message: bytes) -> str:
        return self.merchant.sign(message)

    def encrypt_sensitive(self, value: str) -> str:
        return self._encryption_platform.encrypt_sensitive(value)

    def decrypt_sensitive(self, ciphertext: str) -> str:
        return self.merchant.decrypt_sensitive(ciphertext)

    def decrypt_resource(self, resource: dict) -> bytes:
        if self.api_v3_key is None:
            raise ValueError("Configure api_v3_key on the client")
        return decrypt_resource(resource, self.api_v3_key)

    def verify_signature(self, headers: Mapping[str, str], body: bytes) -> None:
        """Verify a fresh signed response or callback using its original bytes."""
        headers = httpx.Headers(headers)
        try:
            serial = headers["Wechatpay-Serial"]
            timestamp = headers["Wechatpay-Timestamp"]
            nonce = headers["Wechatpay-Nonce"]
            signature = headers["Wechatpay-Signature"]
            platform_credential = self.platforms[serial]
        except KeyError as exc:
            raise PayCryptoError(
                "Missing signature header or unknown platform credential"
            ) from exc
        if (
            not timestamp.isascii()
            or not timestamp.isdigit()
            or len(timestamp) > 20
            or not nonce.isascii()
            or "\n" in nonce
        ):
            raise PayCryptoError("Invalid signature headers")
        if abs(int(time.time()) - int(timestamp)) > 300:
            raise PayCryptoError(
                "Payment signature timestamp outside the five-minute window"
            )
        platform_credential.verify(
            timestamp.encode("ascii")
            + b"\n"
            + nonce.encode("ascii")
            + b"\n"
            + body
            + b"\n",
            signature,
        )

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
        response_decoder=None,
        result_processor=None,
        **kwargs: Any,
    ) -> Any:
        """Send a signed request and verify the exact response bytes before parsing."""
        return self._payment_request(
            False,
            method,
            path,
            api=api,
            response_decoder=response_decoder,
            result_processor=result_processor,
            **kwargs,
        )

    async def _arequest(self, method, path, **options):
        return await self._payment_request(True, method, path, **options)

    def _payment_request(
        self,
        asynchronous,
        method: str,
        path: str,
        *,
        api=None,
        response_decoder=None,
        result_processor=None,
        **kwargs: Any,
    ) -> Any:
        if any(k not in {"params", "json", "content", "headers"} for k in kwargs):
            raise TypeError("Unsupported payment request option")
        return self._send(
            method,
            (api or self.api_class)._url(path),
            asynchronous=asynchronous,
            response_decoder=response_decoder,
            result_processor=result_processor,
            **kwargs,
        )

    def _send(
        self,
        method,
        url: httpx.URL,
        *,
        asynchronous=False,
        signed_body=None,
        unsigned_success=False,
        preserve_url=False,
        response_decoder=None,
        result_processor=None,
        **kwargs,
    ):
        headers = httpx.Headers(kwargs.pop("headers", {}))
        if "Authorization" in headers or "Host" in headers:
            raise ValueError("Authorization and Host are managed by PayV3Client")
        headers.setdefault("Accept", "application/json")
        headers.setdefault("Wechatpay-Serial", self._encryption_platform.identifier)
        if "files" not in kwargs:
            headers.setdefault("Content-Type", "application/json")
        http_client = self._async_client if asynchronous else self._client
        request = build_payment_request(
            http_client,
            method.upper(),
            url,
            preserve_url=preserve_url,
            headers=headers,
            **kwargs,
        )
        timestamp, nonce, message = signature_input(request, signed_body)
        signature = self.sign(message)
        request.headers["Authorization"] = (
            'WECHATPAY2-SHA256-RSA2048 mchid="{}",nonce_str="{}",timestamp="{}",serial_no="{}",signature="{}"'.format(
                self.merchant.mch_id, nonce, timestamp, self.merchant.serial, signature
            )
        )
        handle_response = partial(
            self._handle_result,
            method=method,
            url=url,
            result_processor=result_processor,
            unsigned_success=unsigned_success,
            response_decoder=response_decoder,
        )
        return self._exchange(
            asynchronous,
            handle_response,
            http_client.send,
            request,
            follow_redirects=False,
        )

    def _parse_response(
        self, response, path, *, unsigned_success=False, response_decoder=None
    ):
        check_unsigned_gateway(self, response, "wechatpay-")
        if (
            not unsigned_success
            or not response.is_success
            or "Wechatpay-Signature" in response.headers
        ):
            self.verify_signature(response.headers, response.content)
        return self._parse_payment_response(response, response_decoder)

    def _download(
        self,
        url: httpx.URL,
        hash_type: str,
        hash_value: str,
        *,
        bill: bool,
        asynchronous=False,
    ) -> bytes:
        algorithm = hash_type.lower()
        if algorithm not in {"sha1", "sha256", "sm3"}:
            raise ValueError("Unsupported download hash algorithm")
        return self._send(
            "GET",
            url,
            asynchronous=asynchronous,
            unsigned_success=True,
            preserve_url=True,
            headers={"Accept": "*/*"},
            response_decoder=partial(
                self.response_decoder.download,
                algorithm=algorithm,
                hash_value=hash_value,
                bill=bill,
            ),
        )

    def _upload_image(
        self,
        url: httpx.URL,
        filename: str,
        file: bytes,
        *,
        asynchronous=False,
        result_processor: Callable[[dict[str, Any]], ResultT],
    ) -> ResultT:
        if (
            Path(filename).suffix.lower() not in {".jpg", ".jpeg", ".png", ".bmp"}
            or not 0 < len(file) <= 2 * 1024 * 1024
        ):
            raise ValueError("Expected a JPG, PNG or BMP image of at most 2 MiB")
        metadata = UploadImageMetadata(
            filename=filename, sha256=hashlib.sha256(file).hexdigest()
        )
        meta = metadata.model_dump_json().encode()
        files = {
            "meta": (None, meta, "application/json"),
            "file": (filename, file, mimetypes.guess_type(filename)[0]),
        }
        return self._send(
            "POST",
            url,
            files=files,
            signed_body=meta,
            asynchronous=asynchronous,
            result_processor=result_processor,
        )

    def _sensitive_request(
        self,
        method,
        url,
        values,
        sensitive_fields,
        *,
        request_parser: Optional[RequestParser] = None,
        asynchronous=False,
        result_processor: Callable[[dict[str, Any]], ResultT],
    ) -> ResultT:
        if request_parser is None:
            values = deepcopy(values)
        elif method == "GET":
            raise ValueError("request_parser requires a request body")
        else:
            values = parse_body(values, request_parser)
        for field in sensitive_fields:
            *parents, child = field.split(".")
            records = [values]
            for parent in parents:
                nested = []
                for record in records:
                    value = record.get(parent)
                    if value is not None:
                        nested.extend(value if isinstance(value, list) else [value])
                records = nested
            for record in records:
                if record.get(child) is not None:
                    record[child] = self.encrypt_sensitive(record[child])
        return self._send(
            method,
            url,
            result_processor=result_processor,
            asynchronous=asynchronous,
            **{"params" if method == "GET" else "json": values},
        )


# The original public name continues to select the V3 protocol.
PayClient = PayV3Client
