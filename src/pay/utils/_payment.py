"""Payment request signing primitives shared across protocols."""

import secrets
import time
from typing import Optional

import httpx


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
