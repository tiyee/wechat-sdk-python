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
    """解析推送消息正文.

    Args:
        body (bytes): 请求或回调的消息体。

    Returns:
        JSON: 解码后的事件字段。
    """
    if body.lstrip().startswith(b"<"):
        return decode_xml(body)
    data = json.loads(body)
    if not isinstance(data, dict):
        raise ValueError("Expected a callback object")
    return data


def _encode(data: JSON, as_xml: bool) -> bytes:
    """编码消息正文.

    Args:
        data (JSON): 待处理的数据。
        as_xml (bool): 是否使用 XML 编码。

    Returns:
        bytes: 编码后的消息字节。
    """
    if as_xml:
        return encode_xml(data)
    return json.dumps(data, ensure_ascii=False, separators=(",", ":")).encode()


@dataclass
class Event:
    """已解析的小程序推送消息及其应答约定.

    Attributes:
        name: 事件名称。
        payload: 推送的原始业务字段。
        spec: 当前事件的应答约定。
        xml: 原始消息是否采用 XML 格式。
    """

    name: str
    payload: JSON
    spec: EventSpec
    xml: bool

    def reply(self, **result: Any) -> bytes:
        """构造业务应答，自动回填收发方及文档要求原样返回的字段.

        Args:
            **result (Any): 业务处理结果。

        Returns:
            bytes: 可直接写入回调响应的消息字节。
        """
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
    """解析已验签的事件数据.

    接收微信 HTTP 回调请使用 Callback.receive。

    Args:
        body (Union[str, bytes]): 请求或回调的消息体。

    Returns:
        Event: 带应答约定的推送事件。
    """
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
    """校验消息推送签名；配置 EncodingAESKey 后对回调与业务应答启用安全模式."""

    @renamed_keywords(appid="app_id")
    def __init__(
        self,
        token: str,
        *,
        app_id: str = "",
        encoding_aes_key: Optional[str] = None,
        callback_max_skew_seconds: int = DEFAULT_CALLBACK_MAX_SKEW_SECONDS,
    ):
        """配置当前账号的消息回调校验方式.

        Args:
            token (str): 访问凭据。
            app_id (str): 当前应用的 AppID。
            encoding_aes_key (Optional[str]): 微信后台配置的 EncodingAESKey。
            callback_max_skew_seconds (int): 回调时间戳允许的最大偏差秒数。
        """
        self._protocol = CallbackProtocol(
            token,
            app_id=app_id,
            encoding_aes_key=encoding_aes_key,
            callback_max_skew_seconds=callback_max_skew_seconds,
        )

    def verify(self, timestamp: str, nonce: str, signature: str) -> None:
        """校验 URL 接入验证或明文回调的 signature 参数.

        Args:
            timestamp (str): 参与校验或签名的时间戳。
            nonce (str): 参与签名的随机串。
            signature (str): 待校验或传入的签名。
        """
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
        """校验并解析微信回调.

        Args:
            body (bytes): 请求或回调的消息体。
            timestamp (str): 参与校验或签名的时间戳。
            nonce (str): 参与签名的随机串。
            signature (str): 待校验或传入的签名。
            msg_signature (str): 微信提供的加密消息签名。

        Returns:
            Event: 通过验证的推送消息。
        """
        if not self._protocol.encrypted:
            self.verify(timestamp, nonce, signature)
            return parse_event(body)
        encrypted = _decode(body).get("Encrypt")
        return parse_event(
            self._protocol.open(encrypted, timestamp, nonce, msg_signature)
        )

    def reply(self, event: Event, *, nonce: str, **result: Any) -> bytes:
        """根据收到的消息构造回复.

        Args:
            event (Event): 收到的推送事件。
            nonce (str): 参与签名的随机串。
            **result (Any): 业务处理结果。

        Returns:
            bytes: 可直接写入回调响应的消息字节。
        """
        body = event.reply(**result)
        if not self._protocol.encrypted or body == b"success":
            return body
        return _encode(self._protocol.seal(body, nonce), event.xml)
