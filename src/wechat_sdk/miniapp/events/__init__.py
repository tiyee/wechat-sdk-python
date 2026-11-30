"""Framework-independent Mini Program callbacks in JSON and XML."""

import base64
import hashlib
import hmac
import json
import os
import time
from dataclasses import dataclass
from typing import Any, Optional, Union
from xml.etree import ElementTree as ET

from cryptography.hazmat.primitives import padding
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes

from ...core.request import JSON
from .contracts import EVENTS, EventSpec

__all__ = ["Callback", "Event", "parse_event"]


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


def _decode(body: bytes) -> JSON:
    if body.lstrip().startswith(b"<"):
        root = ET.fromstring(body, parser=ET.XMLParser(target=_CallbackTree()))
        if root.tag != "xml":
            raise ValueError("Expected a WeChat xml element")
        data = _xml_value(root)
    else:
        data = json.loads(body)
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


def _encode(data: JSON, xml: bool) -> bytes:
    if xml:
        root = ET.Element("xml")
        _xml_fields(root, data)
        return ET.tostring(root, encoding="utf-8")
    return json.dumps(data, ensure_ascii=False, separators=(",", ":")).encode()


@dataclass
class Event:
    name: str
    payload: JSON
    spec: EventSpec
    xml: bool

    def reply(self, **result: Any) -> bytes:
        """构造业务应答，自动回填收发方及文档要求原样返回的字段。"""
        if not self.spec.reply_event:
            if result:
                raise ValueError("This event expects a success acknowledgement")
            return b"success"
        reply = dict(
            result,
            ToUserName=self.payload["FromUserName"],
            FromUserName=self.payload["ToUserName"],
            CreateTime=int(time.time()),
            MsgType="event",
            Event=self.spec.reply_event,
        )
        for key in self.spec.echo:
            reply[key] = self.payload[key]
        missing = set(self.spec.required) - reply.keys()
        if missing:
            raise ValueError("Missing reply fields: " + ", ".join(sorted(missing)))
        return _encode(reply, self.xml)


def parse_event(body: Union[str, bytes]) -> Event:
    """解析已验签的事件数据。接收微信 HTTP 回调请使用 Callback.receive。"""
    raw = body.encode() if isinstance(body, str) else body
    payload = _decode(raw)
    name = payload.get("Event")
    if name is None:
        name = {
            "3": "charge_mp_service_quota_notify",
            "4": "charge_mp_service_validity_notify",
        }.get(str(payload.get("event_type")))
    if not isinstance(name, str) or name.lower() not in EVENTS:
        raise ValueError("Unknown Mini Program event")
    name = name.lower()
    return Event(name, payload, EVENTS[name], raw.lstrip().startswith(b"<"))


class Callback:
    """校验消息推送签名；配置 EncodingAESKey 后对回调与业务应答启用安全模式。"""

    def __init__(
        self, token: str, *, appid: str = "", encoding_aes_key: Optional[str] = None
    ):
        if not token:
            raise ValueError("A callback token is required")
        self._token = token
        self._appid = appid.encode()
        self._key = None
        if encoding_aes_key is not None:
            self._key = base64.b64decode(encoding_aes_key + "=", validate=True)
            if len(self._key) != 32 or not appid:
                raise ValueError("Secure callbacks require AppID and a 32-byte key")

    def _signature(self, *values: str) -> str:
        return hashlib.sha1(
            "".join(sorted((self._token, *values))).encode()
        ).hexdigest()

    def verify(self, timestamp: str, nonce: str, signature: str) -> None:
        """校验 URL 接入验证或明文回调的 signature 参数。"""
        if not hmac.compare_digest(self._signature(timestamp, nonce), signature):
            raise ValueError("Invalid callback signature")

    def receive(
        self,
        body: bytes,
        *,
        timestamp: str,
        nonce: str,
        signature: str = "",
        msg_signature: str = "",
    ) -> Event:
        if self._key is None:
            self.verify(timestamp, nonce, signature)
            return parse_event(body)
        encrypted = _decode(body).get("Encrypt")
        if not isinstance(encrypted, str) or not hmac.compare_digest(
            self._signature(timestamp, nonce, encrypted), msg_signature
        ):
            raise ValueError("Invalid encrypted callback signature")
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
        if len(plain) < 20 or plain[end:] != self._appid:
            raise ValueError("Invalid encrypted callback recipient")
        return parse_event(plain[20:end])

    def reply(self, event: Event, *, nonce: str, **result: Any) -> bytes:
        body = event.reply(**result)
        if self._key is None or body == b"success":
            return body
        plain = os.urandom(16) + len(body).to_bytes(4, "big") + body + self._appid
        padder = padding.PKCS7(256).padder()
        padded = padder.update(plain) + padder.finalize()
        encryptor = Cipher(
            algorithms.AES(self._key), modes.CBC(self._key[:16])
        ).encryptor()
        encrypted = base64.b64encode(
            encryptor.update(padded) + encryptor.finalize()
        ).decode()
        ts = int(time.time())
        return _encode(
            {
                "Encrypt": encrypted,
                "MsgSignature": self._signature(str(ts), nonce, encrypted),
                "TimeStamp": ts,
                "Nonce": nonce,
            },
            event.xml,
        )
