"""Async resource parity, transport ownership and protocol integration."""

import ast
import asyncio
import inspect
from importlib import import_module
from io import BytesIO
from pathlib import Path

import httpx
import pytest
from cryptography.hazmat.primitives.asymmetric import rsa

import wechat_sdk_python
from wechat_sdk_python.channels import ChannelsClient
from wechat_sdk_python.core import MemoryTokenStore
from wechat_sdk_python.miniapp import MiniAppClient
from wechat_sdk_python.official_account import OfficialAccountClient
from wechat_sdk_python.pay import PayV2Client, PayV3Client
from wechat_sdk_python.pay.aio_api import TransactionsAPI
from wechat_sdk_python.pay.aipay import X402Client, X402Credential
from wechat_sdk_python.pay.aipay.aio_api.x402 import PreorderAPI
from wechat_sdk_python.pay.sign import (
    MerchantCredential,
    PayCryptoError,
    PlatformCredential,
)
from wechat_sdk_python.pay.v2.aio_api import SecApiAPI
from wechat_sdk_python.store import StoreClient
from wechat_sdk_python.work import WorkClient, WorkThirdPartyClient
from wechat_sdk_python.work.aio_api.media import MediaAPI


def test_async_resources_match_the_sync_declarations():
    root = Path(wechat_sdk_python.__file__).parent
    sources = [
        (path, api.parent / "aio_api" / path.relative_to(api))
        for api in root.rglob("api")
        for path in api.rglob("*.py")
    ]
    sources.append((root / "pay/aipay/x402.py", root / "pay/aipay/aio_api/x402.py"))
    for original, mirror in sources:
        module = ".".join(
            ("wechat_sdk_python", *mirror.relative_to(root).with_suffix("").parts)
        )
        async_module = import_module(module.removesuffix(".__init__"))
        tree = ast.parse(mirror.read_text(encoding="utf-8"))
        classes = {c.name: c for c in tree.body if isinstance(c, ast.ClassDef)}
        for cls in ast.parse(original.read_text(encoding="utf-8")).body:
            if not isinstance(cls, ast.ClassDef):
                continue
            async_cls = getattr(async_module, cls.name)
            async_methods = {
                f.name: f
                for f in classes[cls.name].body
                if isinstance(f, ast.AsyncFunctionDef)
            }
            for method in cls.body:
                if not isinstance(method, ast.FunctionDef) or not (
                    ast.get_docstring(method) or ""
                ).startswith("接口英文名："):
                    continue
                counterpart = async_methods[method.name]
                assert ast.dump(method.args) == ast.dump(counterpart.args)
                assert ast.dump(method.returns) == ast.dump(counterpart.returns)
                assert ast.get_docstring(method) == ast.get_docstring(counterpart)
                assert inspect.iscoroutinefunction(getattr(async_cls, method.name))


@pytest.mark.parametrize(
    "client_type", [ChannelsClient, MiniAppClient, OfficialAccountClient, StoreClient]
)
def test_async_accounts_share_one_refresh_and_allow_concurrent_http(client_type):
    async def exercise():
        refreshes = 0
        in_flight = 0
        both_started = asyncio.Event()

        async def respond(request):
            nonlocal refreshes, in_flight
            if request.url.path.endswith("/stable_token"):
                refreshes += 1
                await asyncio.sleep(0)
                return httpx.Response(
                    200, json={"access_token": "token", "expires_in": 7200}
                )
            assert request.url.params["access_token"] == "token"
            in_flight += 1
            if in_flight == 2:
                both_started.set()
            await asyncio.wait_for(both_started.wait(), timeout=2)
            return httpx.Response(200, json={"ok": True})

        async with httpx.AsyncClient(transport=httpx.MockTransport(respond)) as http:
            store = MemoryTokenStore()
            options = dict(
                app_id="app",
                secret_id="secret",
                token_store=store,
                async_http_client=http,
            )
            async with client_type(**options) as a, client_type(**options) as b:
                calls = [
                    c.arequest(
                        "GET", "/business", result_processor=lambda result: result["ok"]
                    )
                    for c in (a, b)
                ]
                assert await asyncio.gather(*calls) == [True, True]
                assert refreshes == 1 and a.get_access_token() == "token"
            assert not http.is_closed

    asyncio.run(exercise())


def test_async_work_nested_credentials_and_streaming_upload():
    async def exercise():
        paths = []

        async def respond(request):
            path = request.url.path
            paths.append(path)
            if path.endswith("/get_suite_token"):
                return httpx.Response(
                    200, json={"suite_access_token": "suite", "expires_in": 7200}
                )
            if path.endswith("/get_corp_token"):
                assert request.url.params["suite_access_token"] == "suite"
                return httpx.Response(
                    200, json={"access_token": "corp", "expires_in": 7200}
                )
            assert request.url.params["access_token"] == "corp"
            assert request.url.params["type"] == "file"
            body = await request.aread()
            assert b"filelength=7" in body and b"payload" in body
            return httpx.Response(200, json={"media_id": "uploaded"})

        async with httpx.AsyncClient(transport=httpx.MockTransport(respond)) as http:
            async with WorkThirdPartyClient(
                suite_id="s",
                suite_secret="secret",
                suite_ticket="t",
                auth_corp_id="corp",
                permanent_code="p",
                async_http_client=http,
            ) as client:
                result = await MediaAPI(client).upload(
                    media_type="file", media=("log.txt", BytesIO(b"payload"))
                )
                assert result.media_id == "uploaded"
            assert paths == [
                "/cgi-bin/service/get_suite_token",
                "/cgi-bin/service/get_corp_token",
                "/cgi-bin/media/upload",
            ]

    asyncio.run(exercise())


def test_async_payments_use_protocol_specific_transports_and_checks():
    async def exercise():
        key = rsa.generate_private_key(public_exponent=65537, key_size=2048)

        async def respond(request):
            if request.url.path.startswith("/v3/"):
                assert request.headers["Authorization"].startswith("WECHATPAY2-")
                return httpx.Response(200, json={})
            assert request.headers["Authorization"].startswith("SKILLHUB-")
            return httpx.Response(200, json={"payment_code": "once"})

        async def tls(request):
            assert request.url.path == "/secapi/pay/reverse"
            assert b"<out_trade_no>order</out_trade_no>" in request.content
            assert b"<sign>" in request.content
            return httpx.Response(
                200, content=b"<xml><return_code>SUCCESS</return_code></xml>"
            )

        async with (
            httpx.AsyncClient(transport=httpx.MockTransport(respond)) as http,
            httpx.AsyncClient(transport=httpx.MockTransport(tls)) as cert,
        ):
            async with PayV2Client(
                app_id="app",
                mch_id="123",
                api_key="key",
                async_http_client=http,
                async_cert_http_client=cert,
            ) as client:
                with pytest.raises(PayCryptoError, match="signature"):
                    await SecApiAPI(client).reverse(out_trade_no="order")
                for body_key in ("json_body", "json"):
                    with pytest.raises(PayCryptoError, match="signature"):
                        await client.arequest(
                            "POST",
                            "/secapi/pay/reverse",
                            **{body_key: {"out_trade_no": "order"}},
                        )
                with pytest.raises(TypeError, match="PayV3Client"):
                    TransactionsAPI(client)
            async with PayV3Client(
                merchant=MerchantCredential("123", "A1", key),
                platforms=[PlatformCredential("B1", key.public_key())],
                async_http_client=http,
            ) as client:
                with pytest.raises(PayCryptoError, match="signature"):
                    await TransactionsAPI(client).get_order(out_trade_no="order")
            async with X402Client(
                credential=X402Credential("dev", "key", key), async_http_client=http
            ) as client:
                result = await PreorderAPI(client).prepay(payment_required={})
                assert result.payment_code == "once"
            assert not http.is_closed and not cert.is_closed

    asyncio.run(exercise())


def test_owned_pool_closes_on_cancellation():
    async def exercise():
        started = asyncio.Event()

        async def respond(request):
            started.set()
            await asyncio.Event().wait()

        async with WorkClient() as client:
            pool = client._async_client
            # Exercise cancellation with a native transport without contacting WeChat.
            pool.event_hooks["request"].append(respond)
            task = asyncio.create_task(client.arequest("GET", "/cancel"))
            await started.wait()
            task.cancel()
            with pytest.raises(asyncio.CancelledError):
                await task
            with pytest.raises(RuntimeError, match="aclose"):
                client.close()
        assert pool.is_closed

    asyncio.run(exercise())


def test_invalidation_during_async_refresh_leaves_cache_empty():
    async def exercise():
        started, resume = asyncio.Event(), asyncio.Event()

        async def respond(request):
            started.set()
            await resume.wait()
            return httpx.Response(
                200, json={"access_token": "token", "expires_in": 7200}
            )

        async with httpx.AsyncClient(transport=httpx.MockTransport(respond)) as http:
            async with MiniAppClient(
                app_id="app", secret_id="secret", async_http_client=http
            ) as client:
                pending = asyncio.create_task(client.aget_access_token())
                await started.wait()
                client.invalidate_access_token()
                resume.set()
                assert await pending == "token"
                assert client.token_store.get("stable_access_token:app") is None

    asyncio.run(exercise())
