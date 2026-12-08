import base64
import json
import re

import httpx
import pytest
from cryptography.hazmat.primitives import hashes
from cryptography.hazmat.primitives.asymmetric import padding, rsa

from wechat_sdk_python.pay.aipay import PayAPIError, X402Client, X402Credential
from wechat_sdk_python.pay.aipay.exceptions import X402APIError, X402SystemError
from wechat_sdk_python.pay.aipay.x402 import PreorderAPI


def test_x402_signs_path_query_with_client_and_call_parameters():
    private_key = rsa.generate_private_key(public_exponent=65537, key_size=2048)

    def respond(request):
        assert request.url.params == httpx.QueryParams(
            {"locale": "zh", "cursor": "A/b", "kind": ["a", "b"], "limit": "3"}
        )
        attrs = dict(re.findall(r'(\w+)="([^"]+)"', request.headers["Authorization"]))
        message = b"\n".join(
            (
                b"GET",
                request.url.raw_path,
                attrs["timestamp"].encode(),
                attrs["nonce_str"].encode(),
                b"",
                b"",
            )
        )
        private_key.public_key().verify(
            base64.b64decode(attrs["signature"]),
            message,
            padding.PKCS1v15(),
            hashes.SHA256(),
        )
        return httpx.Response(200, json={"status": "ok"})

    with httpx.Client(
        transport=httpx.MockTransport(respond), params={"locale": "zh", "cursor": "old"}
    ) as http:
        client = X402Client(
            credential=X402Credential("dev", "key", private_key), http_client=http
        )
        assert client.request(
            "GET", "/aipay/example?cursor=A%2fb&kind=a&kind=b", params={"limit": 3}
        ) == {"status": "ok"}


def test_x402_uses_developer_key_and_exact_bytes(monkeypatch):
    private_key = rsa.generate_private_key(public_exponent=65537, key_size=2048)
    monkeypatch.setattr("wechat_sdk_python.pay.utils._payment.time.time", lambda: 123)
    monkeypatch.setattr(
        "wechat_sdk_python.pay.utils._payment.secrets.token_hex", lambda n: "testnonce"
    )
    required = {
        "skill_info": {"skill_id": "test", "skill_version": "1"},
        "pay_type": "GOODS_PAY",
        "pay_mode": "AUTH_AND_PAY",
        "expires_at": "900",
        "pay_items": [
            {
                "product_id": "1",
                "pay_data": {"type": "code_url", "value": "weixin://pay/test"},
            }
        ],
    }
    statuses = iter([200, 401, 400, 500])

    def respond(req):
        assert str(req.url) == "https://aipay.wxpapp.weixin.qq.com/aipay/preorder"
        auth = req.headers["authorization"]
        assert auth.startswith(
            'SKILLHUB-SHA256-RSA2048 developer_platform="SKILLHUB",developer_id="dev",pub_key_id="key",nonce_str="testnonce",timestamp="123"'
        )
        sig = re.search(r'signature="([^"]+)"', auth)[1]
        private_key.public_key().verify(
            base64.b64decode(sig),
            b"POST\n/aipay/preorder\n123\ntestnonce\n" + req.content + b"\n",
            padding.PKCS1v15(),
            hashes.SHA256(),
        )
        assert json.loads(req.content) == {"payment_required": required}
        status = next(statuses)
        return httpx.Response(
            status,
            json={
                200: {"payment_code": "once"},
                401: {"code": "SIGN_ERROR", "message": "bad key"},
                400: {"code": "PARAM_ERROR", "message": "expired"},
                500: {"code": "SYSTEM_ERROR", "message": "busy"},
            }[status],
        )

    with httpx.Client(transport=httpx.MockTransport(respond)) as http:
        with X402Client(
            credential=X402Credential("dev", "key", private_key), http_client=http
        ) as aipay:
            assert PreorderAPI(aipay).prepay(payment_required=required).model_dump(
                exclude_unset=True
            ) == {"payment_code": "once"}
            for code in ["SIGN_ERROR", "PARAM_ERROR"]:
                with pytest.raises(PayAPIError, match=code) as caught:
                    PreorderAPI(aipay).prepay(payment_required=required)
                assert isinstance(caught.value, X402APIError)
            with pytest.raises(X402SystemError, match="SYSTEM_ERROR"):
                PreorderAPI(aipay).prepay(payment_required=required)


@pytest.mark.parametrize(
    "error,code",
    [
        ({"errcode": 42, "errmsg": "denied"}, 42),
        ({"code": "PARAM_ERROR", "message": "denied"}, "PARAM_ERROR"),
    ],
)
def test_x402_error_precedes_prepay_model_validation(error, code):
    key = rsa.generate_private_key(public_exponent=65537, key_size=2048)
    response = httpx.Response(200, json=error)
    with httpx.Client(transport=httpx.MockTransport(lambda _: response)) as http:
        client = X402Client(
            credential=X402Credential("dev", "key", key), http_client=http
        )
        with pytest.raises(X402APIError) as caught:
            PreorderAPI(client).prepay(payment_required={})
        assert (caught.value.errcode, caught.value.errmsg) == (code, "denied")
