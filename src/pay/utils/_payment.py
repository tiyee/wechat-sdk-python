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
    """Combine default, path and call parameters before signing the final request."""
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
