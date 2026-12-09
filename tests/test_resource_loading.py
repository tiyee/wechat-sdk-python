"""Check resource loading in an interpreter unaffected by pytest collection."""

import subprocess
import sys
from importlib import import_module
from inspect import getmembers, isclass, signature
from pkgutil import walk_packages


def test_client_startup_and_explicit_resource_imports():
    subprocess.run([sys.executable, __file__], check=True)


def check_imports():
    import httpx
    from cryptography.hazmat.primitives.asymmetric import rsa

    from wechat_sdk_python.channels import ChannelsClient
    from wechat_sdk_python.core import BaseWeChatAPI
    from wechat_sdk_python.miniapp import MiniAppClient
    from wechat_sdk_python.official_account import OfficialAccountClient
    from wechat_sdk_python.pay import PayV2Client, PayV3Client
    from wechat_sdk_python.pay.aipay import X402Client, X402Credential
    from wechat_sdk_python.pay.sign import MerchantCredential, PlatformCredential
    from wechat_sdk_python.store import StoreClient
    from wechat_sdk_python.work import WorkClient

    key = rsa.generate_private_key(public_exponent=65537, key_size=2048)
    with httpx.Client(transport=httpx.MockTransport(lambda _: None)) as http:
        miniapp = MiniAppClient(http_client=http)
        store = StoreClient(http_client=http)
        pay = PayV3Client(
            merchant=MerchantCredential("123", "A1", key),
            platforms=[PlatformCredential("B1", key.public_key())],
            http_client=http,
        )
        clients = (
            miniapp,
            store,
            pay,
            OfficialAccountClient(http_client=http),
            ChannelsClient(http_client=http),
            WorkClient(http_client=http),
            PayV2Client(app_id="wx", mch_id="123", api_key="key", http_client=http),
            X402Client(credential=X402Credential("dev", "id", key), http_client=http),
        )
        for client in clients:
            assert not any(isinstance(v, BaseWeChatAPI) for v in vars(client).values())
        assert not hasattr(store, "shop")
        loaded = {name for name in sys.modules if name.startswith("wechat_sdk_python.")}
        assert not {m for m in loaded if ".api." in m and not m.endswith("._api")}
        assert loaded.isdisjoint(
            {
                "wechat_sdk_python.pay.frontend",
                "wechat_sdk_python.pay.v2.frontend",
                "wechat_sdk_python.pay.notifications",
                "wechat_sdk_python.pay.aipay.x402",
            }
        )

        from wechat_sdk_python.miniapp.api.user_login import UserLoginAPI
        from wechat_sdk_python.pay.api import BillAPI

        assert UserLoginAPI(miniapp).client is miniapp
        assert BillAPI(pay).client is pay
        assert "wechat_sdk_python.pay.api.transactions" not in sys.modules

        for client in clients:
            if isinstance(client, X402Client):
                continue
            product = type(client).__module__.rpartition(".")[0]
            for mode in ("api", "aio_api"):
                check_resource_bindings(client, import_module(f"{product}.{mode}"))


def check_resource_bindings(client, package):
    for info in walk_packages(package.__path__, package.__name__ + "."):
        for _, cls in getmembers(import_module(info.name), isclass):
            if cls.__module__ != info.name:
                continue
            if tuple(signature(cls.__init__).parameters) != ("self", "client"):
                continue
            resource = cls(client)
            for name, value in vars(resource).items():
                assert not type(value).__module__.startswith(package.__name__ + "."), (
                    f"{info.name}.{cls.__name__}.{name} holds a child resource"
                )


if __name__ == "__main__":
    check_imports()
