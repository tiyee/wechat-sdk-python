"""Wire decoding for JSON and media responses."""

from typing import Any

import httpx


class JSONResponseDecoder:
    """解码微信接口返回的JSON数据."""

    @staticmethod
    def json(response: httpx.Response) -> Any:
        """读取响应的 JSON 内容.

        Args:
            response (httpx.Response): 原始 HTTP 响应。

        Returns:
            Any: 解码后的 JSON 对象。
        """
        return response.json()


def decode_media(
    system_error, response: httpx.Response, allow_csv: bool = False
) -> Any:
    """区分媒体内容和微信返回的结构化错误.

    Args:
        system_error: 协议校验失败时使用的异常类型。
        response (httpx.Response): 原始 HTTP 响应。
        allow_csv (bool): 是否接受 CSV 账单或报表。

    Returns:
        Any: 文件字节或接口返回的错误数据。
    """
    if not response.is_success:
        return response.json()
    content = response.content
    if not content:
        raise system_error(
            "WeChat returned an empty media response",
            status_code=response.status_code,
        )
    mime = response.headers.get("Content-Type", "").partition(";")[0].strip().lower()
    if allow_csv:
        # WeChat can return a JSON error with the same MIME type as the bill.
        json_prefix = content.removeprefix(b"\xef\xbb\xbf").lstrip()
        if mime.endswith(("/json", "+json")) or json_prefix.startswith((b"{", b"[")):
            return response.json()
        return content
    if mime.startswith("text/") or mime.endswith(("/json", "+json")):
        return response.json()
    # Some downloads carry a JSON error or a video URL even under
    # application/octet-stream. A binary file may also start with a brace.
    if content.removeprefix(b"\xef\xbb\xbf").lstrip().startswith((b"{", b"[")):
        try:
            return response.json()
        except ValueError:
            pass
    return content
