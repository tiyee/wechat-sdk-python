import base64
import datetime
import re
import time

import httpx
import pytest
from cryptography import x509
from cryptography.hazmat.primitives import hashes, serialization
from cryptography.hazmat.primitives.asymmetric import padding, rsa
from cryptography.x509.oid import NameOID

from wechat_sdk_python.pay.api.transactions import TransactionsAPI
from wechat_sdk_python.pay.api.transactions.native import NativeAPI
from wechat_sdk_python.pay.client import PayClient
from wechat_sdk_python.pay.sign import (
    MerchantCredential,
    PayCryptoError,
    PlatformCredential,
)
from wechat_sdk_python.pay.v2.api.micro_pay import MicroPayAPI


@pytest.fixture(scope="module", name="keys")
def keys_fixture():
    return (
        rsa.generate_private_key(public_exponent=65537, key_size=2048),
        rsa.generate_private_key(public_exponent=65537, key_size=2048),
    )


def cert(key, serial):
    name = x509.Name([x509.NameAttribute(NameOID.COMMON_NAME, "test")])
    now = datetime.datetime.now(datetime.timezone.utc)
    return (
        x509.CertificateBuilder()
        .subject_name(name)
        .issuer_name(name)
        .public_key(key.public_key())
        .serial_number(serial)
        .not_valid_before(now - datetime.timedelta(days=1))
        .not_valid_after(now + datetime.timedelta(days=1))
        .sign(key, hashes.SHA256())
    )


def test_credentials_from_files_and_encryption(tmp_path, keys):
    merchant_key, platform_key = keys
    merchant_cert = tmp_path / "merchant.pem"
    merchant_cert.write_bytes(
        cert(merchant_key, 123).public_bytes(serialization.Encoding.PEM)
    )
    private = tmp_path / "key.pem"
    private.write_bytes(
        merchant_key.private_bytes(
            serialization.Encoding.PEM,
            serialization.PrivateFormat.PKCS8,
            serialization.NoEncryption(),
        )
    )
    platform_cert = tmp_path / "platform.pem"
    platform_cert.write_bytes(
        cert(platform_key, 456).public_bytes(serialization.Encoding.PEM)
    )
    public = tmp_path / "public.pem"
    public.write_bytes(
        platform_key.public_key().public_bytes(
            serialization.Encoding.PEM, serialization.PublicFormat.SubjectPublicKeyInfo
        )
    )
    merchant = MerchantCredential.from_pem_files("123", merchant_cert, private)
    platform = PlatformCredential.from_certificate_file(platform_cert)
    other = PlatformCredential.from_public_key_file("PUB_KEY_ID_123", public)
    assert merchant.serial == "7B" and platform.identifier == "1C8"
    ciphertext = other.encrypt_sensitive("敏感信息")
    assert (
        platform_key.decrypt(
            base64.b64decode(ciphertext),
            padding.OAEP(
                mgf=padding.MGF1(hashes.SHA1()), algorithm=hashes.SHA1(), label=None
            ),
        ).decode()
        == "敏感信息"
    )
    ciphertext = merchant_key.public_key().encrypt(
        b"hello",
        padding.OAEP(
            mgf=padding.MGF1(hashes.SHA1()), algorithm=hashes.SHA1(), label=None
        ),
    )
    assert merchant.decrypt_sensitive(base64.b64encode(ciphertext).decode()) == "hello"
    private.write_bytes(
        platform_key.private_bytes(
            serialization.Encoding.PEM,
            serialization.PrivateFormat.PKCS8,
            serialization.NoEncryption(),
        )
    )
    with pytest.raises(PayCryptoError):
        MerchantCredential.from_pem_files("123", merchant_cert, private)


@pytest.mark.parametrize(
    "defaults,params",
    [
        ({}, {}),
        ({"language": "zh", "cursor": "client"}, None),
        ({"language": "zh", "cursor": "client"}, {"limit": 3, "filter": ["x", "y"]}),
    ],
)
def test_request_signs_exact_bytes_and_verifies_response(
    keys, monkeypatch, defaults, params
):
    monkeypatch.setattr(time, "time", lambda: 123)
    merchant_key, platform_key = keys
    merchant = MerchantCredential("123", "ABC", merchant_key)
    platform = PlatformCredential("PUB_KEY_ID_123", platform_key.public_key())
    path = "/v3/example?cursor=A%2fb&filter=a&filter=b"

    def handler(req):
        if defaults:
            assert req.url.params["cursor"] == "A/b"
            assert req.url.params["language"] == "zh"
            assert req.url.params.get_list("filter") == (
                ["x", "y"] if params else ["a", "b"]
            )
            if params:
                assert req.url.params["limit"] == "3"
        else:
            assert req.url.raw_path == path.encode()
        assert req.headers["Wechatpay-Serial"] == platform.identifier
        auth = dict(re.findall(r'(\w+)="([^"]+)"', req.headers["Authorization"]))
        message = b"\n".join(
            [
                req.method.encode(),
                req.url.raw_path,
                auth["timestamp"].encode(),
                auth["nonce_str"].encode(),
                req.content,
                b"",
            ]
        )
        merchant_key.public_key().verify(
            base64.b64decode(auth["signature"]),
            message,
            padding.PKCS1v15(),
            hashes.SHA256(),
        )
        body = b'{"success":true}'
        signature = base64.b64encode(
            platform_key.sign(
                b"123\nnonce\n" + body + b"\n", padding.PKCS1v15(), hashes.SHA256()
            )
        ).decode()
        return httpx.Response(
            200,
            content=body,
            headers={
                "Wechatpay-Serial": platform.identifier,
                "Wechatpay-Timestamp": "123",
                "Wechatpay-Nonce": "nonce",
                "Wechatpay-Signature": signature,
            },
        )

    with httpx.Client(transport=httpx.MockTransport(handler), params=defaults) as http:
        client = PayClient(merchant=merchant, platforms=[platform], http_client=http)
        assert client.request("POST", path, params=params, json={"name": "test"}) == {
            "success": True
        }
        with pytest.raises(PayCryptoError):
            client.verify_signature(
                {
                    "Wechatpay-Serial": platform.identifier,
                    "Wechatpay-Timestamp": "123",
                    "Wechatpay-Nonce": "nonce",
                    "Wechatpay-Signature": "AAAA",
                },
                b"tampered",
            )
        with pytest.raises(PayCryptoError):
            client.verify_signature({"Wechatpay-Serial": "unknown"}, b"{}")
        with pytest.raises(ValueError):
            client.request("GET", "//evil.example/path")


def test_payment_resources_require_their_protocol_client(keys):
    from wechat_sdk_python.pay import PayV2Client, PayV3Client
    from wechat_sdk_python.pay.api.certificates import CertificatesAPI
    from wechat_sdk_python.pay.frontend import PayFrontend
    from wechat_sdk_python.pay.notifications import Notifications
    from wechat_sdk_python.pay.v2.api.sec_api import SecApiAPI
    from wechat_sdk_python.pay.v2.frontend import PayV2Frontend

    merchant_key, platform_key = keys
    assert PayClient is PayV3Client
    with (
        PayV2Client(appid="wx", mchid="123", api_key="v2-key") as v2,
        PayV3Client(
            merchant=MerchantCredential("123", "A1", merchant_key),
            platforms=[PlatformCredential("B1", platform_key.public_key())],
        ) as v3,
    ):
        assert MicroPayAPI(v2).client is v2
        assert NativeAPI(v3).client is v3
        for resource in (SecApiAPI, MicroPayAPI, PayV2Frontend):
            with pytest.raises(TypeError, match="requires PayV2Client"):
                resource(v3)
        for resource in (TransactionsAPI, CertificatesAPI, PayFrontend, Notifications):
            with pytest.raises(TypeError, match="requires PayV3Client"):
                resource(v2)
        with pytest.raises(AttributeError):
            NativeAPI(v3).client = v2
