import base64
import hmac
import json

import httpx
import pytest

from wechat_sdk_python.work import WorkProviderClient
from wechat_sdk_python.work.api.pay_tool import PayToolAPI


def test_open_order_signs_wire_names_for_python_and_legacy_fields():
    orders = []

    def respond(request):
        if request.url.path == "/cgi-bin/service/get_provider_token":
            return httpx.Response(
                200, json={"provider_access_token": "token", "expires_in": 60}
            )
        orders.append(json.loads(request.content))
        return httpx.Response(200, json={"order_id": "order"})

    options = {
        "ts": 1,
        "nonce_str": "nonce",
        "product_list": {"third_app": {"appid": 2}},
    }
    with httpx.Client(transport=httpx.MockTransport(respond)) as http:
        client = WorkProviderClient(
            corp_id="provider",
            provider_secret="secret",
            pay_key="pay-key",
            http_client=http,
        )
        PayToolAPI(client).open_order(custom_corp_id="buyer", **options)
        PayToolAPI(client).open_order(custom_corpid="buyer", **options)
        with pytest.raises(ValueError, match="must match"):
            PayToolAPI(client).open_order(custom_corp_id="buyer", custom_corpid="other")
        with pytest.raises(ValueError, match="signature"):
            PayToolAPI(client).open_order(custom_corp_id="buyer", sig="override")

    signed = hmac.digest(
        b"pay-key", b"appid=2&custom_corpid=buyer&nonce_str=nonce&ts=1", "sha256"
    )
    assert (
        orders
        == [dict(options, custom_corpid="buyer", sig=base64.b64encode(signed).decode())]
        * 2
    )
