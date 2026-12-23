"""Payment request signing primitives shared across protocols."""

import secrets
import time
from typing import Optional

import httpx


def build_payment_request(
    client: httpx.Client,
    method: str,
    url: httpx.URL,
    *,
    preserve_url: bool = False,
    **options,
) -> httpx.Request:
    """Combine default, path and call parameters before signing the final request.

    Args:
        client (httpx.Client): 绑定的客户端实例。
        method (str): HTTP 请求方法。
        url (httpx.URL): 请求地址。
        preserve_url (bool): 是否保留原始 URL 的编码形式。
        **options: 传递给下层调用的选项。

    Returns:
        httpx.Request: 用于计算签名和发送的同一个请求。
    """
    if url.query and not preserve_url:
        params = options.pop("params", None)
        if params or client.params:
            # HTTPX applies client defaults, then replaces the URL query with params.
            options["params"] = url.params.merge(params)
    request = client.build_request(method, url, **options)
    if preserve_url:
        # The platform supplies a complete download URL, including its encoded token.
        request.url = url
    return request


def signature_input(request: httpx.Request, body: Optional[bytes] = None):
    """按照支付协议生成待签名消息.

    Args:
        request (httpx.Request): 本次 HTTP 请求。
        body (Optional[bytes]): 请求或回调的消息体。

    Returns:
        时间戳、随机串和待签名消息组成的元组。
    """
    timestamp, nonce = str(int(time.time())), secrets.token_hex(16)
    message = b"\n".join(
        (
            request.method.encode("ascii"),
            request.url.raw_path,
            timestamp.encode("ascii"),
            nonce.encode("ascii"),
            request.content if body is None else body,
            b"",
        )
    )
    return timestamp, nonce, message
