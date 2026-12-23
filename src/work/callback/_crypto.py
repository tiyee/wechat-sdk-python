"""企业微信回调签名及带接收方标识的加密报文."""

import base64
import binascii
import hmac
import re
import struct

from ...core._callback import (
    callback_signature,
    decrypt_callback_frame,
    encrypt_callback_frame,
)
from ..exceptions import (
    CallbackConfigError,
    CallbackDecryptError,
    CallbackFormatError,
    CallbackIdentityError,
    CallbackSignatureError,
)

MAX_BYTES = 2 * 1024 * 1024


class CipherBox:
    """绑定回调配置，逐次创建独立的加解密上下文."""

    def __init__(self, token: str, encoding_aes_key: str):
        """校验回调凭据并初始化 AES.

        Args:
            token: 回调签名令牌。
            encoding_aes_key: 不含末尾等号的 Base64 编码密钥。

        Raises:
            CallbackConfigError: 令牌为空或密钥格式不正确。
        """
        if (
            not isinstance(token, str)
            or not token.strip()
            or not isinstance(encoding_aes_key, str)
            or not re.fullmatch(r"[a-zA-Z0-9+/]{43}", encoding_aes_key)
        ):
            raise CallbackConfigError("Invalid callback credentials")
        self._token = token
        self._key = base64.b64decode(encoding_aes_key + "=", validate=True)

    def sign(self, timestamp: str, nonce: str, encrypted: str) -> str:
        """按企业微信指定的字典序计算签名.

        Args:
            timestamp: 查询参数中的原始时间戳文本。
            nonce: 随机串。
            encrypted: Base64 密文。

        Returns:
            str: 小写十六进制签名。
        """
        if (
            not isinstance(timestamp, str)
            or not re.fullmatch("[0-9]{1,20}", timestamp)
            or not isinstance(nonce, str)
            or not nonce
            or len(nonce) > 1024
            or not isinstance(encrypted, str)
            or not encrypted
            or len(encrypted) > MAX_BYTES
        ):
            raise CallbackFormatError("Invalid callback parameters")
        return callback_signature(self._token, timestamp, nonce, encrypted)

    def open(
        self, encrypted: str, signature: str, timestamp: str, nonce: str, receiver: str
    ) -> bytes:
        """先验签再校验密文、长度与接收方.

        Args:
            encrypted: 原始密文。
            signature: 查询参数中的签名。
            timestamp: 时间戳文本。
            nonce: 随机串。
            receiver: 预期接收方标识。

        Returns:
            bytes: 经过校验的正文原始字节。

        Raises:
            CallbackSignatureError: 签名不匹配。
            CallbackDecryptError: 密文、填充或长度不合法。
            CallbackIdentityError: 接收方与配置不符。
        """
        expected = self.sign(timestamp, nonce, encrypted)
        if (
            not isinstance(signature, str)
            or not signature.isascii()
            or not hmac.compare_digest(expected, signature)
        ):
            raise CallbackSignatureError("Invalid callback signature")
        try:
            ciphertext = base64.b64decode(encrypted, validate=True)
            if not ciphertext or len(ciphertext) % 32:
                raise ValueError
            frame = decrypt_callback_frame(self._key, ciphertext)
            end = 20 + struct.unpack_from("!I", frame, 16)[0]
            if end <= 20 or end > len(frame):
                raise ValueError
        except (ValueError, binascii.Error, struct.error):
            raise CallbackDecryptError("Invalid callback ciphertext") from None
        if not hmac.compare_digest(frame[end:], receiver.encode()):
            raise CallbackIdentityError("Unexpected callback recipient")
        return frame[20:end]

    def seal(self, content: bytes, receiver: str) -> str:
        """构造带随机前缀和接收方的加密数据包.

        Args:
            content: 非空消息字节。
            receiver: 回复所属的接收方标识。

        Returns:
            str: Base64 编码的密文。
        """
        if not content or len(content) > MAX_BYTES:
            raise CallbackFormatError("Invalid callback content size")
        return encrypt_callback_frame(self._key, content, receiver.encode())
