"""WeChat push protocol primitives shared by callback clients.

Attributes:
    DEFAULT_CALLBACK_MAX_SKEW_SECONDS: 默认允许的回调时间戳偏差秒数。
"""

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


def callback_signature(token: str, *values: str) -> str:
    """按微信协议对回调字段排序并计算签名.

    Args:
        token (str): 回调签名令牌。
        *values (str): 时间戳、随机串及加密模式下的原始密文。

    Returns:
        str: 小写十六进制签名。
    """
    return hashlib.sha1("".join(sorted((token, *values))).encode()).hexdigest()


def decrypt_callback_frame(key: bytes, ciphertext: bytes) -> bytes:
    """解密已验签的微信回调帧，交由调用方校验长度和接收身份.

    Args:
        key (bytes): 从 EncodingAESKey 解码的 32 字节密钥。
        ciphertext (bytes): 经过 Base64 解码的密文。

    Returns:
        bytes: 去除填充后的帧，含随机前缀、长度、正文和接收方标识。
    """
    decryptor = Cipher(algorithms.AES(key), modes.CBC(key[:16])).decryptor()
    padded = decryptor.update(ciphertext) + decryptor.finalize()
    unpadder = padding.PKCS7(256).unpadder()
    return unpadder.update(padded) + unpadder.finalize()


def encrypt_callback_frame(key: bytes, body: bytes, receiver: bytes) -> str:
    """封装并加密微信回调回复.

    Args:
        key (bytes): 从 EncodingAESKey 解码的 32 字节密钥。
        body (bytes): 回复正文。
        receiver (bytes): 当前回调协议指定的接收方标识。

    Returns:
        str: Base64 编码的密文。
    """
    plain = os.urandom(16) + len(body).to_bytes(4, "big") + body + receiver
    padder = padding.PKCS7(256).padder()
    padded = padder.update(plain) + padder.finalize()
    encryptor = Cipher(algorithms.AES(key), modes.CBC(key[:16])).encryptor()
    return base64.b64encode(encryptor.update(padded) + encryptor.finalize()).decode()


class _CallbackTree(ET.TreeBuilder):
    """拒绝包含文档类型声明的回调XML文档."""

    def doctype(self, name, pubid, system):
        """拒绝包含文档类型声明的 XML 消息.

        Args:
            name: 名称。
            pubid: XML 文档类型的公共标识符。
            system: XML 文档类型的系统标识符。
        """
        raise ValueError("Unexpected callback XML document type")


def _xml_value(node: ET.Element) -> Any:
    """将 XML 节点转换为业务字段值.

    Args:
        node (ET.Element): 当前 XML 节点。

    Returns:
        Any: 节点文本或由子节点组成的字段字典。
    """
    if not len(node):
        return node.text or ""
    values: JSON = {}
    for child in node:
        values.setdefault(child.tag, []).append(_xml_value(child))
    return {k: v[0] if len(v) == 1 else v for k, v in values.items()}


def xml_root(body: bytes) -> ET.Element:
    """校验并读取 XML 消息的根节点.

    Args:
        body (bytes): 请求或回调的消息体。

    Returns:
        ET.Element: 解析后的根节点。
    """
    root = ET.fromstring(body, parser=ET.XMLParser(target=_CallbackTree()))
    if root.tag != "xml":
        raise ValueError("Expected a WeChat xml element")
    return root


def decode_xml(body: bytes) -> JSON:
    """将微信 XML 消息解析为字典.

    Args:
        body (bytes): 请求或回调的消息体。

    Returns:
        JSON: 解析得到的微信消息字段。
    """
    data = _xml_value(xml_root(body))
    if not isinstance(data, dict):
        raise ValueError("Expected a callback object")
    return data


def _xml_fields(parent: ET.Element, fields: JSON) -> None:
    """将业务字段写入 XML 子节点.

    Args:
        parent (ET.Element): 用于追加子元素的 XML 节点。
        fields (JSON): 业务字段及其取值。
    """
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
    """将微信消息字段编码为 XML 字节串.

    Args:
        data (JSON): 待处理的数据。

    Returns:
        bytes: 序列化后的 XML 正文。
    """
    root = ET.Element("xml")
    _xml_fields(root, data)
    return ET.tostring(root, encoding="utf-8").replace(b"\r", b"&#13;")


class CallbackProtocol:
    """Account-bound verification and encryption for WeChat push messages.

    Attributes:
        encrypted: 是否使用加密回调。
    """

    @renamed_keywords(appid="app_id")
    def __init__(
        self,
        token: str,
        *,
        app_id: str = "",
        encoding_aes_key: Optional[str] = None,
        callback_max_skew_seconds: int = DEFAULT_CALLBACK_MAX_SKEW_SECONDS,
    ):
        """配置推送签名校验与消息解密所需的账号信息.

        Args:
            token (str): 访问凭据。
            app_id (str): 当前应用的 AppID。
            encoding_aes_key (Optional[str]): 微信后台配置的 EncodingAESKey。
            callback_max_skew_seconds (int): 回调时间戳允许的最大偏差秒数。
        """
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
        """判断当前回调是否使用加密模式.

        Returns:
            bool: 启用安全模式时为 True。
        """
        return self._key is not None

    def _signature(self, *values: str) -> str:
        """生成回调校验签名.

        Args:
            *values (str): 按微信回调约定参与签名的字段值。

        Returns:
            str: 回调签名字符串。
        """
        return callback_signature(self._token, *values)

    def _check_timestamp(self, timestamp: str) -> None:
        """检查回调时间戳是否在允许偏差内.

        Args:
            timestamp (str): 参与校验或签名的时间戳。
        """
        if not timestamp.isascii() or not timestamp.isdecimal():
            raise ValueError("Invalid callback timestamp")
        if abs(int(time.time()) - int(timestamp)) > self._max_skew_seconds:
            raise ValueError("Callback timestamp outside the allowed time window")

    def verify(self, timestamp: str, nonce: str, signature: str) -> None:
        """校验 URL 接入验证或明文回调的 signature 参数.

        Args:
            timestamp (str): 参与校验或签名的时间戳。
            nonce (str): 参与签名的随机串。
            signature (str): 待校验或传入的签名。
        """
        if not hmac.compare_digest(
            self._signature(timestamp, nonce).encode(), signature.encode()
        ):
            raise ValueError("Invalid callback signature")
        self._check_timestamp(timestamp)

    def open(
        self, encrypted: object, timestamp: str, nonce: str, msg_signature: str
    ) -> bytes:
        """验签并解密微信推送的消息.

        Args:
            encrypted (object): 加密后的消息体。
            timestamp (str): 参与校验或签名的时间戳。
            nonce (str): 参与签名的随机串。
            msg_signature (str): 微信提供的加密消息签名。

        Returns:
            bytes: 通过校验的原始消息字节。
        """
        if self._key is None:
            raise ValueError("Configure a callback encryption key")
        if not isinstance(encrypted, str) or not hmac.compare_digest(
            self._signature(timestamp, nonce, encrypted).encode(),
            msg_signature.encode(),
        ):
            raise ValueError("Invalid encrypted callback signature")
        self._check_timestamp(timestamp)
        plain = decrypt_callback_frame(
            self._key, base64.b64decode(encrypted, validate=True)
        )
        end = 20 + int.from_bytes(plain[16:20], "big")
        if len(plain) < 20 or plain[end:] != self._app_id:
            raise ValueError("Invalid encrypted callback recipient")
        return plain[20:end]

    def seal(self, body: bytes, nonce: str) -> JSON:
        """加密回调回复并生成签名.

        Args:
            body (bytes): 请求或回调的消息体。
            nonce (str): 参与签名的随机串。

        Returns:
            JSON: 包含密文和签名的应答字段。
        """
        if self._key is None:
            raise ValueError("Configure a callback encryption key")
        encrypted = encrypt_callback_frame(self._key, body, self._app_id)
        ts = int(time.time())
        return {
            "Encrypt": encrypted,
            "MsgSignature": self._signature(str(ts), nonce, encrypted),
            "TimeStamp": ts,
            "Nonce": nonce,
        }
