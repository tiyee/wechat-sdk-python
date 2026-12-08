"""Framework-independent Mini Program callbacks in JSON and XML."""

import json
import time
from dataclasses import dataclass
from typing import Any, Optional, Union

from ...core._callback import (
    DEFAULT_CALLBACK_MAX_SKEW_SECONDS,
    CallbackProtocol,
    decode_xml,
    encode_xml,
)
from ...core.request import JSON, renamed_keywords
from .contracts import EVENTS, EventSpec

__all__ = ["Callback", "Event", "parse_event"]


def _decode(body: bytes) -> JSON:
    if body.lstrip().startswith(b"<"):
        return decode_xml(body)
    data = json.loads(body)
    if not isinstance(data, dict):
        raise ValueError("Expected a callback object")
    return data


def _encode(data: JSON, as_xml: bool) -> bytes:
    if as_xml:
        return encode_xml(data)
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

    @renamed_keywords(appid="app_id")
    def __init__(
        self,
        token: str,
        *,
        app_id: str = "",
        encoding_aes_key: Optional[str] = None,
        callback_max_skew_seconds: int = DEFAULT_CALLBACK_MAX_SKEW_SECONDS,
    ):
        self._protocol = CallbackProtocol(
            token,
            app_id=app_id,
            encoding_aes_key=encoding_aes_key,
            callback_max_skew_seconds=callback_max_skew_seconds,
        )

    def verify(self, timestamp: str, nonce: str, signature: str) -> None:
        """校验 URL 接入验证或明文回调的 signature 参数。"""
        self._protocol.verify(timestamp, nonce, signature)

    def receive(
        self,
        body: bytes,
        *,
        timestamp: str,
        nonce: str,
        signature: str = "",
        msg_signature: str = "",
    ) -> Event:
        if not self._protocol.encrypted:
            self.verify(timestamp, nonce, signature)
            return parse_event(body)
        encrypted = _decode(body).get("Encrypt")
        return parse_event(
            self._protocol.open(encrypted, timestamp, nonce, msg_signature)
        )

    def reply(self, event: Event, *, nonce: str, **result: Any) -> bytes:
        body = event.reply(**result)
        if not self._protocol.encrypted or body == b"success":
            return body
        return _encode(self._protocol.seal(body, nonce), event.xml)
