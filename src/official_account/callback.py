"""处理公众号消息推送的 GET 验证和 POST 收发."""

import time
from dataclasses import dataclass, field
from typing import Literal, Optional
from xml.etree.ElementTree import ParseError

from ..core._callback import (
    DEFAULT_CALLBACK_MAX_SKEW_SECONDS,
    CallbackProtocol,
    decode_xml,
    encode_xml,
    xml_root,
)
from ..core.request import JSON, renamed_keywords
from .events import _EVENT_TYPES, EventMessage, ScanSubscribeEvent
from .messages import _MESSAGE_TYPES, Message
from .replies import Reply

CallbackMode = Literal["plain", "compatible", "secure"]


@dataclass(frozen=True)
class Incoming:
    """一次已验签的来信，回复时将此对象传回同一客户端.

    Attributes:
        message: 消息内容。
    """

    message: Message
    _nonce: str = field(repr=False)
    _callback: "Callback" = field(repr=False, compare=False)


def _parse_message(fields: JSON) -> Message:
    """根据消息类型构造公众号消息对象.

    Args:
        fields (JSON): 业务字段及其取值。

    Returns:
        Message: 与来信类型对应的消息对象。
    """
    kind = fields.get("MsgType")
    if not isinstance(kind, str) or not kind:
        raise ValueError("Missing or invalid MsgType")
    if kind != "event":
        return _MESSAGE_TYPES.get(kind, Message).model_validate(fields)
    event = fields.get("Event")
    if not isinstance(event, str) or not event:
        raise ValueError("Missing or invalid Event")
    key = fields.get("EventKey")
    if event == "subscribe" and isinstance(key, str) and key.startswith("qrscene_"):
        return ScanSubscribeEvent.model_validate(fields)
    return _EVENT_TYPES.get(event, EventMessage).model_validate(fields)


class Callback:
    """公众号客户端持有的消息回调处理器."""

    def __init__(
        self,
        token: str,
        *,
        app_id: Optional[str],
        encoding_aes_key: Optional[str],
        mode: Optional[CallbackMode],
        callback_max_skew_seconds: int = DEFAULT_CALLBACK_MAX_SKEW_SECONDS,
    ):
        """配置当前账号的消息回调校验方式.

        Args:
            token (str): 访问凭据。
            app_id (Optional[str]): 当前应用的 AppID。
            encoding_aes_key (Optional[str]): 微信后台配置的 EncodingAESKey。
            mode (Optional[CallbackMode]): 处理模式。
            callback_max_skew_seconds (int): 回调时间戳允许的最大偏差秒数。
        """
        if mode is None:
            mode = "secure" if encoding_aes_key is not None else "plain"
        if mode not in ("plain", "compatible", "secure"):
            raise ValueError("Unknown callback_mode")
        if mode == "plain" and encoding_aes_key is not None:
            raise ValueError("Plain mode cannot use encoding_aes_key")
        if mode != "plain" and (
            not encoding_aes_key or len(encoding_aes_key) != 43 or not app_id
        ):
            raise ValueError(
                "Encrypted callbacks require app_id and a 43-character encoding_aes_key"
            )
        self._protocol = CallbackProtocol(
            token,
            app_id=app_id or "",
            encoding_aes_key=encoding_aes_key,
            callback_max_skew_seconds=callback_max_skew_seconds,
        )

    @renamed_keywords(echostr="echo_str")
    def verify_url(
        self, *, signature: str, timestamp: str, nonce: str, echo_str: str
    ) -> bytes:
        """校验微信接入请求，返回可直接写入 HTTP 响应的 echostr.

        Args:
            signature (str): 待校验或传入的签名。
            timestamp (str): 参与校验或签名的时间戳。
            nonce (str): 参与签名的随机串。
            echo_str (str): 微信发送的验证字符串。

        Returns:
            bytes: 用于响应接入验证的字节串。
        """
        if not timestamp or not nonce:
            raise ValueError("Missing callback timestamp or nonce")
        self._protocol.verify(timestamp, nonce, signature)
        return echo_str.encode("utf-8")

    def receive(
        self,
        body: bytes,
        *,
        timestamp: str,
        nonce: str,
        signature: str = "",
        msg_signature: str = "",
        encrypt_type: Optional[str] = None,
    ) -> Incoming:
        """验签并解析原始 POST 请求体，兼容模式使用已验证的密文内容.

        Args:
            body (bytes): 请求或回调的消息体。
            timestamp (str): 参与校验或签名的时间戳。
            nonce (str): 参与签名的随机串。
            signature (str): 待校验或传入的签名。
            msg_signature (str): 微信提供的加密消息签名。
            encrypt_type (Optional[str]): 消息加密类型。

        Returns:
            Incoming: 通过验证的推送消息。
        """
        if not timestamp or not nonce:
            raise ValueError("Missing callback timestamp or nonce")
        try:
            if self._protocol.encrypted:
                if encrypt_type not in (None, "aes"):
                    raise ValueError("Expected an AES callback")
                envelope = xml_root(body)
                encrypted = envelope.findall("Encrypt")
                if len(encrypted) != 1 or len(encrypted[0]):
                    raise ValueError("Expected one Encrypt field")
                body = self._protocol.open(
                    encrypted[0].text, timestamp, nonce, msg_signature
                )
            else:
                self._protocol.verify(timestamp, nonce, signature)
                if encrypt_type not in (None, "", "raw") or msg_signature:
                    raise ValueError("Expected a plaintext callback")
            fields = decode_xml(body)
        except (ParseError, LookupError, RecursionError) as exc:
            raise ValueError("Invalid callback XML") from exc
        if "Encrypt" in fields:
            raise ValueError(
                "Expected a plaintext message after signature verification"
            )
        return Incoming(_parse_message(fields), nonce, self)

    def reply(self, incoming: Incoming, reply: Reply) -> bytes:
        """按来信的收发方构造被动回复，兼容和安全模式返回签名密文.

        Args:
            incoming (Incoming): 已验签的来信。
            reply (Reply): 要发送的回复内容。

        Returns:
            bytes: 可直接写入回调响应的消息字节。
        """
        if incoming._callback is not self:
            raise ValueError("Reply using the client that received this message")
        message = incoming.message
        body = encode_xml(
            {
                "ToUserName": message.from_user_name,
                "FromUserName": message.to_user_name,
                "CreateTime": int(time.time()),
                "MsgType": reply._msg_type,
                **reply._payload(message),
            }
        )
        if self._protocol.encrypted:
            return encode_xml(self._protocol.seal(body, incoming._nonce))
        return body

    @staticmethod
    def ack() -> bytes:
        """返回无业务回复时的微信确认正文.

        Returns:
            bytes: 微信要求的成功确认字节串。
        """
        return b"success"
