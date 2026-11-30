"""微信支付 V3响应解码：JSON、204 空响应、图片和带摘要的下载文件。"""

import gzip
import hashlib
import hmac
import zlib
from typing import Any, Dict

import httpx

from ..core.response_decoder import JSONResponseDecoder
from .exceptions import PayCryptoError, PaySystemError


class ResponseDecoder(JSONResponseDecoder):
    def json(self, response):
        return (
            {}
            if response.status_code == 204
            else json_object(response, self.client.system_error)
        )

    @staticmethod
    def image(response):
        return response.content

    @staticmethod
    def download(response, *, algorithm, hash_value, bill):
        content = response.content
        digest = hashlib.new(algorithm, content).hexdigest()
        if (
            bill
            and not hmac.compare_digest(digest, hash_value.lower())
            and content.startswith(b"\x1f\x8b")
        ):
            try:
                decompressed = gzip.decompress(content)
            except (OSError, EOFError, zlib.error):
                raise PaySystemError(
                    "Invalid compressed WeChat Pay bill",
                    status_code=response.status_code,
                ) from None
            digest = hashlib.new(algorithm, decompressed).hexdigest()
        if not hmac.compare_digest(digest, hash_value.lower()):
            raise PayCryptoError("WeChat Pay download hash mismatch")
        return content


def json_object(
    response: httpx.Response, system_error=PaySystemError
) -> Dict[str, Any]:
    try:
        data = response.json()
    except ValueError:
        raise system_error(
            "WeChat Pay returned invalid JSON", status_code=response.status_code
        ) from None
    if not isinstance(data, dict):
        raise system_error(
            "WeChat Pay response must be a JSON object",
            status_code=response.status_code,
        )
    return data
