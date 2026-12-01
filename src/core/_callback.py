"""WeChat push protocol primitives shared by callback clients."""

import base64
import hashlib
import hmac
import os
import re
import time
from typing import Any, Optional
from xml.etree import ElementTree as ET

from cryptography.hazmat.primitives import padding
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes

from .request import JSON, renamed_keywords

DEFAULT_CALLBACK_MAX_SKEW_SECONDS = 300

_INVALID_XML_TEXT = re.compile(
    r"[^\x09\x0a\x0d\x20-\ud7ff\ue000-\ufffd\U00010000-\U0010ffff]"
)


class _CallbackTree(ET.TreeBuilder):
    def doctype(self, name, pubid, system):
        raise ValueError("Unexpected callback XML document type")


def _xml_value(node: ET.Element) -> Any:
    if not len(node):
        return node.text or ""
    values: JSON = {}
    for child in node:
        values.setdefault(child.tag, []).append(_xml_value(child))
    return {k: v[0] if len(v) == 1 else v for k, v in values.items()}


def xml_root(body: bytes) -> ET.Element:
    root = ET.fromstring(body, parser=ET.XMLParser(target=_CallbackTree()))
    if root.tag != "xml":
        raise ValueError("Expected a WeChat xml element")
    return root


def decode_xml(body: bytes) -> JSON:
    data = _xml_value(xml_root(body))
    if not isinstance(data, dict):
        raise ValueError("Expected a callback object")
    return data


def _xml_fields(parent: ET.Element, fields: JSON) -> None:
    for key, value in fields.items():
        for item in value if isinstance(value, list) else [value]:
            child = ET.SubElement(parent, key)
            if isinstance(item, dict):
                _xml_fields(child, item)
            else:
                child.text = str(item)
                if _INVALID_XML_TEXT.search(child.text):
                    raise ValueError(f"Invalid XML text in {key}")


def encode_xml(data: JSON) -> bytes:
    root = ET.Element("xml")
    _xml_fields(root, data)
    return ET.tostring(root, encoding="utf-8").replace(b"\r", b"&#13;")


class CallbackProtocol:
    """Account-bound verification and encryption for WeChat push messages."""

    @renamed_keywords(appid="app_id")
    def __init__(
        self,
        token: str,
        *,
        app_id: str = "",
        encoding_aes_key: Optional[str] = None,
        callback_max_skew_seconds: int = DEFAULT_CALLBACK_MAX_SKEW_SECONDS,
    ):
        if not token:
            raise ValueError("A callback token is required")
        if type(callback_max_skew_seconds) is not int or callback_max_skew_seconds < 0:
            raise ValueError("callback_max_skew_seconds must be a non-negative integer")
        self._max_skew_seconds = callback_max_skew_seconds
        self._token = token
        self._app_id = app_id.encode()
        self._key = None
        if encoding_aes_key is not None:
            self._key = base64.b64decode(encoding_aes_key + "=", validate=True)
            if len(self._key) != 32 or not app_id:
                raise ValueError("Secure callbacks require AppID and a 32-byte key")

    @property
    def encrypted(self) -> bool:
        return self._key is not None

    def _signature(self, *values: str) -> str:
        return hashlib.sha1(
            "".join(sorted((self._token, *values))).encode()
        ).hexdigest()

    def _check_timestamp(self, timestamp: str) -> None:
        if not timestamp.isascii() or not timestamp.isdecimal():
            raise ValueError("Invalid callback timestamp")
        if abs(int(time.time()) - int(timestamp)) > self._max_skew_seconds:
            raise ValueError("Callback timestamp outside the allowed time window")

    def verify(self, timestamp: str, nonce: str, signature: str) -> None:
        """校验 URL 接入验证或明文回调的 signature 参数。"""
        if not hmac.compare_digest(
            self._signature(timestamp, nonce).encode(), signature.encode()
        ):
            raise ValueError("Invalid callback signature")
        self._check_timestamp(timestamp)

    def open(
        self, encrypted: object, timestamp: str, nonce: str, msg_signature: str
    ) -> bytes:
        if self._key is None:
            raise ValueError("Configure a callback encryption key")
        if not isinstance(encrypted, str) or not hmac.compare_digest(
            self._signature(timestamp, nonce, encrypted).encode(),
            msg_signature.encode(),
        ):
            raise ValueError("Invalid encrypted callback signature")
        self._check_timestamp(timestamp)
        decryptor = Cipher(
            algorithms.AES(self._key), modes.CBC(self._key[:16])
        ).decryptor()
        padded = (
            decryptor.update(base64.b64decode(encrypted, validate=True))
            + decryptor.finalize()
        )
        unpadder = padding.PKCS7(256).unpadder()
        plain = unpadder.update(padded) + unpadder.finalize()
        end = 20 + int.from_bytes(plain[16:20], "big")
        if len(plain) < 20 or plain[end:] != self._app_id:
            raise ValueError("Invalid encrypted callback recipient")
        return plain[20:end]

    def seal(self, body: bytes, nonce: str) -> JSON:
        if self._key is None:
            raise ValueError("Configure a callback encryption key")
        plain = os.urandom(16) + len(body).to_bytes(4, "big") + body + self._app_id
        padder = padding.PKCS7(256).padder()
        padded = padder.update(plain) + padder.finalize()
        encryptor = Cipher(
            algorithms.AES(self._key), modes.CBC(self._key[:16])
        ).encryptor()
        encrypted = base64.b64encode(
            encryptor.update(padded) + encryptor.finalize()
        ).decode()
        ts = int(time.time())
        return {
            "Encrypt": encrypted,
            "MsgSignature": self._signature(str(ts), nonce, encrypted),
            "TimeStamp": ts,
            "Nonce": nonce,
        }
