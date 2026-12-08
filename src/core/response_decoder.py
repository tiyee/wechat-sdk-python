"""Wire decoding for JSON and media responses."""

from typing import Any

import httpx


class JSONResponseDecoder:
    @staticmethod
    def json(response: httpx.Response) -> Any:
        """读取响应的 JSON 内容。"""
        return response.json()


def decode_media(
    system_error, response: httpx.Response, allow_csv: bool = False
) -> Any:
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
