"""微信支付 V3 响应解码：JSON、204 空响应、图片和带摘要的下载文件."""

import gzip
import hashlib
import hmac
import zlib
from typing import Any, Dict

import httpx

from ..core.response_decoder import JSONResponseDecoder
from .exceptions import PayCryptoError, PaySystemError


class ResponseDecoder(JSONResponseDecoder):
    """微信支付的HTTP响应解码器."""

    @staticmethod
    def json(response):
        """读取响应的 JSON 内容.

        Args:
            response: 原始 HTTP 响应。

        Returns:
            解码后的 JSON 对象。
        """
        return (
            {} if response.status_code == 204 else json_object(response, PaySystemError)
        )

    @staticmethod
    def image(response):
        """读取支付接口返回的图片字节.

        Args:
            response: 原始 HTTP 响应。

        Returns:
            图片字节数据。
        """
        return response.content

    @staticmethod
    def download(response, *, algorithm, hash_value, bill):
        """解码下载结果并识别接口错误.

        Args:
            response: 原始 HTTP 响应。
            algorithm: 签名算法。
            hash_value: 预期的文件摘要。
            bill: 是否请求账单。

        Returns:
            下载的文件字节或结构化响应。
        """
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
    """将响应正文解析为 JSON 对象.

    Args:
        response (httpx.Response): 原始 HTTP 响应。
        system_error: 协议校验失败时使用的异常类型。

    Returns:
        Dict[str, Any]: 解码后的 JSON 对象。
    """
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
