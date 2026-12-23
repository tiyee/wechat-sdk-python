"""WeChat Pay API v3 RSA credentials and cryptographic operations."""

import base64
import binascii
from dataclasses import dataclass
from pathlib import Path
from typing import Optional, Union

from cryptography import x509
from cryptography.exceptions import InvalidSignature, InvalidTag
from cryptography.hazmat.primitives import hashes, serialization
from cryptography.hazmat.primitives.asymmetric import padding, rsa
from cryptography.hazmat.primitives.ciphers.aead import AESGCM

from ..core.request import renamed_keywords
from .exceptions import PayCryptoError as PayCryptoError

PathLike = Union[str, Path]


def _public_key(key: object) -> rsa.RSAPublicKey:
    """检查传入的密钥是否为 RSA 公钥.

    Args:
        key (object): 键名。

    Returns:
        rsa.RSAPublicKey: 经过类型检查的 RSA 公钥。
    """
    if not isinstance(key, rsa.RSAPublicKey) or key.key_size < 2048:
        raise PayCryptoError("An RSA public key of at least 2048 bits is required")
    return key


def _decode(value: str) -> bytes:
    """解码 Base64 格式的微信支付数据.

    Args:
        value (str): 待解码的 Base64 字符串。

    Returns:
        bytes: 解码得到的原始字节。
    """
    try:
        return base64.b64decode(value, validate=True)
    except (ValueError, binascii.Error) as exc:
        raise PayCryptoError("Invalid base64 value") from exc


def _oaep() -> padding.OAEP:
    """构造微信支付敏感字段所用的填充参数.

    Returns:
        padding.OAEP: 协议要求的填充对象。
    """
    return padding.OAEP(
        mgf=padding.MGF1(algorithm=hashes.SHA1()), algorithm=hashes.SHA1(), label=None
    )


@dataclass(frozen=True, init=False)
class MerchantCredential:
    """Merchant ID, certificate serial, and matching RSA private key.

    Attributes:
        mch_id: 商户号。
        serial: 证书序列号。
        private_key: 私钥。
        mchid: 商户号。
    """

    mch_id: str
    serial: str
    private_key: rsa.RSAPrivateKey

    @renamed_keywords(mchid="mch_id")
    def __init__(
        self, mch_id: str, serial: str, private_key: rsa.RSAPrivateKey
    ) -> None:
        """校验商户号、证书序列号及签名私钥.

        Args:
            mch_id (str): 商户号。
            serial (str): 证书序列号或公钥 ID。
            private_key (rsa.RSAPrivateKey): 商户或应用私钥。
        """
        if not mch_id.isascii() or not mch_id.isdigit():
            raise PayCryptoError("Merchant ID must contain ASCII digits")
        if not serial or any(c not in "0123456789ABCDEF" for c in serial):
            raise PayCryptoError(
                "Merchant certificate serial must be uppercase hexadecimal"
            )
        if (
            not isinstance(private_key, rsa.RSAPrivateKey)
            or private_key.key_size < 2048
        ):
            raise PayCryptoError("An RSA private key of at least 2048 bits is required")
        object.__setattr__(self, "mch_id", mch_id)
        object.__setattr__(self, "serial", serial)
        object.__setattr__(self, "private_key", private_key)

    @property
    def mchid(self) -> str:
        """读取兼容字段对应的商户号.

        Returns:
            str: 商户号字符串。
        """
        return self.mch_id

    @classmethod
    @renamed_keywords(mchid="mch_id")
    def from_pem_files(
        cls,
        mch_id: str,
        certificate_path: PathLike,
        private_key_path: PathLike,
        password: Optional[bytes] = None,
    ) -> "MerchantCredential":
        """从 PEM 私钥和证书文件加载商户凭据.

        Args:
            mch_id (str): 商户号。
            certificate_path (PathLike): 证书文件路径。
            private_key_path (PathLike): 私钥文件路径。
            password (Optional[bytes]): 读取私钥文件所用的口令。

        Returns:
            'MerchantCredential': 商户签名凭据。
        """
        try:
            cert = x509.load_pem_x509_certificate(Path(certificate_path).read_bytes())
            key = serialization.load_pem_private_key(
                Path(private_key_path).read_bytes(), password=password
            )
        except (ValueError, TypeError) as exc:
            raise PayCryptoError("Invalid merchant certificate or private key") from exc
        if (
            not isinstance(key, rsa.RSAPrivateKey)
            or _public_key(cert.public_key()).public_numbers()
            != key.public_key().public_numbers()
        ):
            raise PayCryptoError("Merchant certificate and private key do not match")
        return cls(mch_id, format(cert.serial_number, "X"), key)

    def sign(self, message: bytes) -> str:
        """使用商户凭据生成签名.

        Args:
            message (bytes): 消息内容。

        Returns:
            str: 商户签名字符串。
        """
        signature = self.private_key.sign(message, padding.PKCS1v15(), hashes.SHA256())
        return base64.b64encode(signature).decode("ascii")

    def decrypt_sensitive(self, ciphertext: str) -> str:
        """解密微信支付返回的敏感字段.

        Args:
            ciphertext (str): 待解密的密文。

        Returns:
            str: 解密后的字段文本。
        """
        try:
            return self.private_key.decrypt(_decode(ciphertext), _oaep()).decode(
                "utf-8"
            )
        except (ValueError, UnicodeDecodeError) as exc:
            raise PayCryptoError("Sensitive field decryption failed") from exc


@dataclass(frozen=True)
class PlatformCredential:
    """Trusted WeChat Pay public key or platform certificate and its identifier.

    Attributes:
        identifier: 公钥 ID 或证书序列号。
        public_key: 平台公钥。
    """

    identifier: str
    public_key: rsa.RSAPublicKey

    def __post_init__(self) -> None:
        """校验初始化后的凭据配置."""
        if (
            not self.identifier
            or not self.identifier.isascii()
            or not all(c.isalnum() or c in "_-" for c in self.identifier)
        ):
            raise PayCryptoError("Invalid platform credential identifier")
        _public_key(self.public_key)

    @classmethod
    def from_public_key_file(
        cls, identifier: str, path: PathLike
    ) -> "PlatformCredential":
        """从公钥文件加载平台凭据.

        Args:
            identifier (str): 业务标识符。
            path (PathLike): 凭据文件路径。

        Returns:
            'PlatformCredential': 从公钥加载的平台凭据。
        """
        try:
            key = serialization.load_pem_public_key(Path(path).read_bytes())
        except (ValueError, TypeError) as exc:
            raise PayCryptoError("Invalid platform public key") from exc
        return cls(identifier, _public_key(key))

    @classmethod
    def from_certificate_file(cls, path: PathLike) -> "PlatformCredential":
        """从平台证书文件加载平台凭据.

        Args:
            path (PathLike): 凭据文件路径。

        Returns:
            'PlatformCredential': 从证书加载的平台凭据。
        """
        try:
            cert = x509.load_pem_x509_certificate(Path(path).read_bytes())
        except ValueError as exc:
            raise PayCryptoError("Invalid platform certificate") from exc
        return cls(format(cert.serial_number, "X"), _public_key(cert.public_key()))

    def verify(self, message: bytes, signature: str) -> None:
        """校验消息签名.

        Args:
            message (bytes): 消息内容。
            signature (str): 待校验或传入的签名。
        """
        try:
            self.public_key.verify(
                _decode(signature), message, padding.PKCS1v15(), hashes.SHA256()
            )
        except InvalidSignature as exc:
            raise PayCryptoError("WeChat Pay signature verification failed") from exc

    def encrypt_sensitive(self, value: str) -> str:
        """使用平台公钥加密敏感字段.

        Args:
            value (str): 待加密的敏感字段明文。

        Returns:
            str: 敏感字段的密文字符串。
        """
        try:
            encrypted = self.public_key.encrypt(value.encode("utf-8"), _oaep())
        except ValueError as exc:
            raise PayCryptoError("Sensitive field encryption failed") from exc
        return base64.b64encode(encrypted).decode("ascii")


def decrypt_resource(resource: dict, api_v3_key: bytes) -> bytes:
    """Decrypt an AEAD_AES_256_GCM resource or platform certificate.

    Args:
        resource (dict): 通知中的加密资源。
        api_v3_key (bytes): 微信支付 APIv3 密钥。

    Returns:
        bytes: 解密后的资源字节。
    """
    if len(api_v3_key) != 32 or resource.get("algorithm") != "AEAD_AES_256_GCM":
        raise PayCryptoError("Expected AEAD_AES_256_GCM and a 32-byte API v3 key")
    try:
        return AESGCM(api_v3_key).decrypt(
            resource["nonce"].encode(),
            base64.b64decode(resource["ciphertext"], validate=True),
            resource.get("associated_data", "").encode(),
        )
    except (InvalidTag, ValueError, KeyError, TypeError, AttributeError) as exc:
        raise PayCryptoError("Invalid encrypted payment resource") from exc
