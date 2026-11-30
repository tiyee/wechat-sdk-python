"""Wire decoding for JSON and media responses."""

from typing import Any, Callable, Optional

import httpx


class JSONResponseDecoder:
    def __init__(self, client):
        self.client = client

    @staticmethod
    def json(response: httpx.Response) -> Any:
        """读取响应的 JSON 内容。"""
        return response.json()


def decode_body(
    client,
    response: httpx.Response,
    *,
    allow_binary: bool = False,
    allow_csv: bool = False,
    response_decoder: Optional[Callable[[httpx.Response], Any]] = None,
) -> Any:
    try:
        if response_decoder is not None:
            return response_decoder(response)
        if response.is_success and (allow_binary or allow_csv):
            return decode_media(client, response, allow_csv)
        return client.response_decoder.json(response)
    except ValueError:
        return None


def decode_media(client, response: httpx.Response, allow_csv: bool = False) -> Any:
    if not response.is_success:
        return response.json()
    content = response.content
    if not content:
        raise client.system_error(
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
