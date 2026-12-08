import base64
import hashlib
import json
import os
import time

import httpx
import pytest
from account_contracts import PNG, mock_account
from cryptography.hazmat.primitives import hashes, padding
from cryptography.hazmat.primitives.asymmetric import padding as rsa_padding
from cryptography.hazmat.primitives.asymmetric import rsa
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
from cryptography.hazmat.primitives.ciphers.aead import AESGCM

from wechat_sdk_python.core import WeChatAPIError
from wechat_sdk_python.miniapp import MiniAppClient
from wechat_sdk_python.miniapp.api.qr_code_link import QrCodeLinkAPI
from wechat_sdk_python.miniapp.api.user_info import UserInfoAPI
from wechat_sdk_python.miniapp.events import Callback
from wechat_sdk_python.miniapp.exceptions import MiniAppNetworkError, MiniAppSystemError


def b64(value):
    return base64.b64encode(value).decode()


@pytest.fixture(scope="module", name="keys")
def keys_fixture():
    return [
        rsa.generate_private_key(public_exponent=65537, key_size=2048) for _ in range(2)
    ]


def encrypted_reply(url, timestamp, key, platform, plaintext, *, fault=None):
    iv = os.urandom(12)
    encrypted = AESGCM(key).encrypt(
        iv, plaintext, f"{url}|wx-app|{timestamp}|sym-serial".encode()
    )
    body = json.dumps(
        {
            "iv": b64(iv),
            "data": b64(encrypted[:-16]),
            "authtag": b64(bytes(16) if fault == "ciphertext" else encrypted[-16:]),
        }
    ).encode()
    signature = platform.sign(
        f"{url}\nwx-app\n{timestamp}\n".encode() + body,
        rsa_padding.PSS(mgf=rsa_padding.MGF1(hashes.SHA256()), salt_length=32),
        hashes.SHA256(),
    )
    return httpx.Response(
        200,
        content=body,
        headers={
            "Wechatmp-TimeStamp": timestamp,
            "Wechatmp-AppId": "wx-app",
            "Wechatmp-Serial": "unknown" if fault == "serial" else "wx-serial",
            "Wechatmp-Signature": b64(
                signature if fault != "signature" else b"x" * 256
            ),
        },
    )


@pytest.mark.parametrize(
    "method,response",
    [
        ("create_qr_code", "image"),
        ("get_qr_code", "buffer"),
        ("get_unlimited_qr_code", "image"),
        ("get_qr_code", "api-error"),
        ("get_qr_code", "plain"),
        ("get_qr_code", "malformed-buffer"),
    ],
)
def test_encrypted_qr_image(keys, method, response):
    app, platform = keys
    key = os.urandom(32)

    def handle(request):
        timestamp = request.headers["Wechatmp-TimeStamp"]
        url = str(request.url.copy_with(query=None))
        if response == "plain":
            return httpx.Response(200, content=PNG)
        if response == "image":
            content = PNG
        else:
            data = {"_appid": "wx-app", "_n": "nonce", "_timestamp": int(timestamp)}
            data.update(
                {"errcode": 41002}
                if response == "api-error"
                else {"buffer": b64(PNG) if response == "buffer" else "invalid"}
            )
            content = json.dumps(data).encode()
        return encrypted_reply(url, timestamp, key, platform, content)

    config = {
        "key_serial": "sym-serial",
        "key": key,
        "private_key": app,
        "platform_keys": {"wx-serial": platform.public_key()},
    }
    with mock_account(
        MiniAppClient, handle, app_id="wx-app", encryption=config
    ) as client:
        generate = getattr(QrCodeLinkAPI(client).qr_code, method)
        if response == "api-error":
            with pytest.raises(WeChatAPIError) as err:
                generate("example")
            assert err.value.code == 41002
        elif response in ("plain", "malformed-buffer"):
            with pytest.raises(MiniAppSystemError):
                generate("example")
        else:
            assert generate("example") == PNG


@pytest.mark.parametrize(
    "fault",
    [
        "none",
        "signature",
        "ciphertext",
        "timestamp",
        "appid",
        "serial",
        "plain",
        "gateway",
        "api-error",
    ],
)
def test_encrypted_phone_request(keys, fault):
    app, platform = keys
    key = os.urandom(32)
    pss = rsa_padding.PSS(mgf=rsa_padding.MGF1(hashes.SHA256()), salt_length=32)
    aes = AESGCM(key)
    config = {
        "key_serial": "sym-serial",
        "key": key,
        "private_key": app,
        "platform_keys": {"wx-serial": platform.public_key()},
    }

    def handler(request):
        url = "https://api.weixin.qq.com/wxa/business/getuserphonenumber"
        assert (
            request.method == "POST" and str(request.url) == url + "?access_token=token"
        )
        timestamp = request.headers["Wechatmp-TimeStamp"]
        prefix = f"{url}\nwx-app\n{timestamp}\n".encode()
        sig = base64.b64decode(request.headers["Wechatmp-Signature"])
        app.public_key().verify(sig, prefix + request.content, pss, hashes.SHA256())
        envelope = json.loads(request.content)
        iv, data, tag = (
            base64.b64decode(envelope[k]) for k in ("iv", "data", "authtag")
        )
        aad = f"{url}|wx-app|{timestamp}|sym-serial".encode()
        plain = json.loads(aes.decrypt(iv, data + tag, aad))
        assert plain.pop("_n")
        assert plain == {
            "_appid": "wx-app",
            "_timestamp": int(timestamp),
            "code": "phone-code",
        }
        if fault == "gateway":
            return httpx.Response(503, text="unavailable")
        if fault == "plain":
            return httpx.Response(200, json={"errcode": 0})
        ts = str(int(timestamp) - 1000) if fault == "timestamp" else timestamp
        reply = {
            "_n": "nonce",
            "_appid": "other" if fault == "appid" else "wx-app",
            "_timestamp": int(ts),
            "errcode": 40001 if fault == "api-error" else 0,
        }
        return encrypted_reply(
            url, ts, key, platform, json.dumps(reply).encode(), fault=fault
        )

    with httpx.Client(
        base_url="https://transport.test", transport=httpx.MockTransport(handler)
    ) as http:
        with MiniAppClient(
            app_id="wx-app", http_client=http, encryption=config
        ) as client:
            client.token_store.set("access_token", "token")
            method = UserInfoAPI(client).phone_number.get_phone_number
            if fault == "none":
                assert method("phone-code").model_dump(exclude_unset=True) == {
                    "errcode": 0
                }
            elif fault == "api-error":
                with pytest.raises(WeChatAPIError) as err:
                    method("phone-code")
                assert err.value.code == 40001
            elif fault == "gateway":
                with pytest.raises(MiniAppNetworkError):
                    method("phone-code")
            else:
                with pytest.raises(MiniAppSystemError):
                    method("phone-code")


def test_secure_callback_and_reply(monkeypatch):
    key = os.urandom(32)
    with MiniAppClient(
        app_id="wx-app",
        callback_token="token",
        encoding_aes_key=b64(key).rstrip("="),
        callback_max_skew_seconds=10,
    ) as client:
        callback = client.callback
    payload = json.dumps(
        {
            "Event": "add_waybill",
            "FromUserName": "wx",
            "ToUserName": "provider",
            "OrderID": "one",
            "BizID": "biz",
            "Token": "echo",
        }
    ).encode()
    cipher = Cipher(algorithms.AES(key), modes.CBC(key[:16]))
    pad = padding.PKCS7(256).padder()
    raw = (
        pad.update(
            os.urandom(16) + len(payload).to_bytes(4, "big") + payload + b"wx-app"
        )
        + pad.finalize()
    )
    enc = cipher.encryptor()
    encrypted = b64(enc.update(raw) + enc.finalize())

    def signature(ts, nonce, content):
        return hashlib.sha1(
            "".join(sorted(["token", ts, nonce, content])).encode()
        ).hexdigest()

    now = int(time.time())
    monkeypatch.setattr(time, "time", lambda: now)
    ts = str(now)
    body = json.dumps({"Encrypt": encrypted}).encode()
    with pytest.raises(ValueError, match="signature"):
        callback.receive(body, timestamp=ts, nonce="abc", msg_signature="wrong")
    future = str(now + 11)
    with pytest.raises(ValueError, match="timestamp"):
        callback.receive(
            body,
            timestamp=future,
            nonce="abc",
            msg_signature=signature(future, "abc", encrypted),
        )
    event = callback.receive(
        body, timestamp=ts, nonce="abc", msg_signature=signature(ts, "abc", encrypted)
    )
    with pytest.raises(ValueError, match="Missing reply fields"):
        event.reply()
    reply = json.loads(
        callback.reply(
            event,
            nonce="abc",
            WayBillID="waybill",
            ResultCode=0,
            ResultMsg="ok",
            WaybillData="##bag##test##",
        )
    )
    assert reply["MsgSignature"] == signature(
        str(reply["TimeStamp"]), "abc", reply["Encrypt"]
    )
    dec = cipher.decryptor()
    raw = dec.update(base64.b64decode(reply["Encrypt"])) + dec.finalize()
    unpad = padding.PKCS7(256).unpadder()
    raw = unpad.update(raw) + unpad.finalize()
    end = 20 + int.from_bytes(raw[16:20], "big")
    assert raw[end:] == b"wx-app"
    fields = json.loads(raw[20:end])
    assert fields["Token"] == "echo" and fields["WayBillID"] == "waybill"
    assert fields["ToUserName"] == "wx" and fields["FromUserName"] == "provider"
    other = Callback("token", appid="other", encoding_aes_key=b64(key).rstrip("="))
    with pytest.raises(ValueError, match="recipient"):
        other.receive(
            body,
            timestamp=ts,
            nonce="abc",
            msg_signature=signature(ts, "abc", encrypted),
        )
