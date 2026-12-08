"""Offline request checks shared by WeChat client tests."""

import json
from contextlib import contextmanager
from email.parser import BytesParser
from email.policy import default
from functools import lru_cache
from importlib import import_module
from inspect import getdoc, signature
from io import BytesIO
from operator import attrgetter
from pkgutil import iter_modules

import httpx

from wechat_sdk_python.core import MemoryTokenStore


@lru_cache(maxsize=None)
def _group_modules(package):
    return {
        info.name.replace("_", ""): info.name
        for info in iter_modules(import_module(package).__path__)
    }


def bind_route(client, route):
    """Bind a dotted route from an API inventory to its explicit resource class."""
    group, _, member = route.partition(".")
    package = type(client).__module__.rpartition(".")[0] + ".api"
    key = group.replace("_", "")
    module = import_module(package + "." + _group_modules(package)[key])
    resource_class = next(
        cls
        for name, cls in vars(module).items()
        if name.removesuffix("API").lower() == key and isinstance(cls, type)
    )
    resource = resource_class(client)
    return attrgetter(member)(resource) if member else resource


def response_data(result):
    """Compare the wire representation of a public API model or binary download."""
    return (
        result
        if isinstance(result, bytes)
        else result.model_dump(mode="json", exclude_unset=True)
    )


PNG = b"\x89PNG\r\n\x1a\n" + b"test-image"
PDF = b"%PDF-1.7\nexample"


@contextmanager
def mock_account(
    client_type,
    handler,
    *,
    max_retries=0,
    stored_token="stored",
    app_id="app",
    secret_id="secret",
    mch_id=None,
    **options,
):
    store = MemoryTokenStore()
    if stored_token is not None:
        store.set("access_token", stored_token)
    with httpx.Client(
        base_url="https://api.weixin.qq.com/", transport=httpx.MockTransport(handler)
    ) as http:
        with client_type(
            http_client=http,
            token_store=store,
            max_retries=max_retries,
            app_id=app_id,
            secret_id=secret_id,
            mch_id=mch_id,
            **options,
        ) as client:
            yield client


def account_credentials(entry, values):
    """Extract client configuration from the expected wire fields."""
    names = {
        "app_id": "app_id",
        "appid": "app_id",
        "secret": "secret_id",
        "appsecret": "secret_id",
        "mchid": "mch_id",
        "mch_id": "mch_id",
    }
    if entry.startswith(
        ("qr_code.qr_code_jump.", "invoice.", "plugin_management.", "order_shipping.")
    ):
        del names["appid"]
    if entry.startswith("city_service."):
        del names["app_id"]
    if entry in {
        "b2b.bill.create_profit_sharing_order",
        "b2b.bill.finish_profit_sharing_order",
        "b2b.bill.query_profit_sharing_remain_amt",
        "b2b.bill.query_refund_profit_sharing_order",
        "b2b.bill.refund_profit_sharing",
    }:
        del names["mchid"]
    return {
        attribute: values.pop(field)
        for field, attribute in names.items()
        if field in values
    }


def parts(request):
    header = request.headers["Content-Type"]
    assert header.startswith("multipart/form-data; boundary=")
    msg = BytesParser(policy=default).parsebytes(
        f"Content-Type: {header}\r\n\r\n".encode() + request.content
    )
    return {
        part.get_param("name", header="content-disposition"): part
        for part in msg.iter_parts()
    }


def check_route(
    client_type, account, entry, verb, path, query, payload, response, document
):
    query = json.loads(query)
    body = json.loads(payload)
    calls = []

    def handler(request):
        calls.append((request.method, request.url.path))
        assert dict(request.url.params) == {
            key: str(value) for key, value in query.items()
        }
        if body is None:
            assert request.content == b""
        elif isinstance(body, str):
            assert request.content == body.encode("utf-8")
        elif any(k in body for k in ("media", "ratios", "pdf")):
            form = parts(request)
            assert form.keys() == body.keys()
            if "pdf" in form:
                assert form["pdf"].get_content_type() == "application/pdf"
                assert form["pdf"].get_filename().endswith(".pdf")
            for key, expected in body.items():
                raw = form[key].get_payload(decode=True)
                if expected == "@file":
                    assert raw == (PDF if key == "pdf" else PNG)
                elif isinstance(expected, dict):
                    assert json.loads(raw) == expected
                else:
                    assert raw.decode() == expected
        else:
            assert request.headers["content-type"] == "application/json"
            assert json.loads(request.content) == body
        if isinstance(response, str):
            return httpx.Response(
                200, content=response.encode(), headers={"content-type": "text/csv"}
            )
        return httpx.Response(200, json=response)

    kwargs = dict(query)
    if isinstance(body, dict):
        kwargs.update(body)
    elif isinstance(body, str):
        kwargs["content"] = body
    config = account_credentials(entry, kwargs)
    with mock_account(client_type, handler, **config) as client:
        group, name = entry.rsplit(".", 1)
        api = bind_route(client, group)
        assert api.client is client
        method = getattr(api, name)
        doc_url = f"https://developers.weixin.qq.com/doc/{account}/api/{document}"
        doc = getdoc(method)
        header, description, details = doc.split("\n\n", 2)
        assert header.startswith("接口英文名：")
        assert (
            header.removeprefix("接口英文名：").lower()
            == document.rsplit("/api_", 1)[1]
        )
        assert description.startswith("该接口用于") and description.endswith("。")
        assert len(description) > len("该接口用于。")
        assert doc_url + ".html" in details and doc_url + ".md" in details

        assert "access_token" not in signature(method).parameters
        if entry in {"web_dev.access.sns_auth", "web_dev.access.sns_user_info"}:
            client._store_oauth_token(kwargs["openid"], kwargs.pop("access_token"))
        else:
            kwargs.pop("access_token", None)
        kwargs.pop("grant_type", None)  # Fixed by the token endpoints.
        if "media" in kwargs:
            kwargs["media"] = BytesIO(PNG)
        if "pdf" in kwargs:
            kwargs["pdf"] = BytesIO(PDF)
        if name == "no_tax_invoice_create_card":
            kwargs.update(kwargs.pop("invoice_info"))
        assert response_data(method(**kwargs)) == (
            response.encode() if isinstance(response, str) else response
        )
    assert calls == [(verb, path)]
