import asyncio
import gc
import weakref

import httpx
import pytest
from cryptography.hazmat.primitives.asymmetric import rsa

from wechat_sdk_python.channels import ChannelsClient
from wechat_sdk_python.miniapp import MiniAppClient
from wechat_sdk_python.official_account import OfficialAccountClient
from wechat_sdk_python.pay import PayV2Client, PayV3Client
from wechat_sdk_python.pay.aipay import X402Client, X402Credential
from wechat_sdk_python.pay.sign import MerchantCredential, PlatformCredential
from wechat_sdk_python.store import StoreClient
from wechat_sdk_python.work import WorkClient


@pytest.fixture(scope="module", name="key")
def key_fixture():
    return rsa.generate_private_key(public_exponent=65537, key_size=2048)


@pytest.mark.parametrize("asynchronous", [False, True])
@pytest.mark.parametrize(
    "client_class",
    [
        ChannelsClient,
        MiniAppClient,
        OfficialAccountClient,
        StoreClient,
        WorkClient,
        PayV2Client,
        PayV3Client,
        X402Client,
    ],
)
def test_saved_response_tools_do_not_keep_client_alive(client_class, asynchronous, key):
    options = {
        PayV2Client: dict(app_id="wx", mch_id="123", api_key="key"),
        PayV3Client: dict(
            merchant=MerchantCredential("123", "A1", key),
            platforms=[PlatformCredential("B1", key.public_key())],
        ),
        X402Client: dict(credential=X402Credential("dev", "id", key)),
    }
    client = client_class(**options.get(client_class, {}))
    ref = weakref.ref(client)
    decoder, processor = client.response_decoder, client.result_processor
    if asynchronous:
        asyncio.run(client.aclose())
    else:
        client.close()
    del client
    gc.collect()
    assert ref() is None
    assert decoder.json(httpx.Response(200, json={"ok": True})) == {"ok": True}
    assert processor.binary(b"data") == b"data"
