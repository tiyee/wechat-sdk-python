import inspect
import json
import traceback
from functools import partial
from pathlib import Path

import httpx
import pytest
from account_contracts import bind_resource, bind_route, check_route, mock_account

from wechat_sdk_python import WeChatAPIError, WeChatTransportError
from wechat_sdk_python.official_account import OfficialAccountClient
from wechat_sdk_python.official_account.api.base import BaseAPI
from wechat_sdk_python.official_account.api.non_tax_pay import NonTaxPayAPI
from wechat_sdk_python.official_account.api.notify.message import MessageAPI
from wechat_sdk_python.official_account.api.notify.template import TemplateAPI
from wechat_sdk_python.official_account.api.one_code import OneCodeAPI
from wechat_sdk_python.official_account.api.qr_code.qr_codes import QRCodesAPI
from wechat_sdk_python.official_account.api.user_manage.user_info import UserInfoAPI
from wechat_sdk_python.official_account.api.web_dev.access import AccessAPI

mock_client = partial(mock_account, OfficialAccountClient)
ROUTES = [
    line.split("\t")
    for line in (Path(__file__).parent / "fixtures/service_routes.txt")
    .read_text()
    .splitlines()
    if line and not line.startswith("#")
]


def test_public_index():
    entries = {row[0] for row in ROUTES}
    groups = {name.rsplit(".", 1)[0] for name in entries}
    assert len(ROUTES) == len(entries) == 209
    assert len(groups) == 42
    assert len({g.split(".")[0] for g in groups}) == 19
    assert len({row[2] for row in ROUTES}) == 196
    with OfficialAccountClient() as client:
        methods = {
            f"{group}.{name}"
            for group in groups
            for name, method in inspect.getmembers(
                bind_resource(client, group), inspect.ismethod
            )
            if not name.startswith("_") and name == method.__name__
        }
    assert methods == entries


@pytest.mark.parametrize(
    "entry,verb,path,query,payload,response,document",
    ROUTES,
    ids=[row[0] for row in ROUTES],
)
def test_documented_route(entry, verb, path, query, payload, response, document):
    check_route(
        OfficialAccountClient,
        "service",
        entry,
        verb,
        path,
        query,
        payload,
        json.loads(response),
        document,
    )


def test_stable_token_and_template_message():
    calls = []
    data = {"thing1": {"value": "取件通知"}}

    def handler(request):
        calls.append(
            (
                request.method,
                request.url.path,
                dict(request.url.params),
                json.loads(request.content),
            )
        )
        if len(calls) == 1:
            return httpx.Response(
                200, json={"access_token": "issued", "expires_in": 7200}
            )
        return httpx.Response(200, json={"errcode": 0, "msgid": 12345})

    with mock_client(handler, stored_token=None) as client:
        result = TemplateAPI(client).send_template_message("user", "template", data)
        assert result.msgid == 12345
    assert calls == [
        (
            "POST",
            "/cgi-bin/stable_token",
            {},
            {
                "appid": "app",
                "secret": "secret",
                "grant_type": "client_credential",
                "force_refresh": False,
            },
        ),
        (
            "POST",
            "/cgi-bin/message/template/send",
            {"access_token": "issued"},
            {"touser": "user", "template_id": "template", "data": data},
        ),
    ]


def test_template_error():
    with mock_client(
        lambda _: httpx.Response(
            200, json={"errcode": 40037, "errmsg": "invalid template"}
        )
    ) as client:
        with pytest.raises(WeChatAPIError) as error:
            TemplateAPI(client).send_template_message("user", "template", {})
    assert error.value.code == 40037


@pytest.mark.parametrize(
    "entry,body",
    [
        (
            "notify.template.send_template_message",
            {"touser": "user", "template_id": "template", "data": {}},
        ),
        (
            "notify.message.mass_send",
            {
                "touser": ["user1", "user2"],
                "msgtype": "text",
                "text": {"content": "通知"},
            },
        ),
        (
            "non_tax_pay.non_tax_refund",
            {"order_id": "order", "reason": "重复缴费"},
        ),
        ("custom_menu.delete_menu", {}),
    ],
)
def test_mutations_submit_once(entry, body):
    requests = []

    def handler(request):
        requests.append(request)
        if entry == "custom_menu.delete_menu":
            raise httpx.ReadTimeout("response lost", request=request)
        return httpx.Response(503)

    with mock_client(handler, max_retries=2) as client:
        with pytest.raises(WeChatTransportError):
            bind_route(client, entry)(**body)
    assert len(requests) == 1


def test_oauth_flow_with_global_token():
    queries = []

    def handler(request):
        queries.append(dict(request.url.params))
        responses = {
            "/sns/oauth2/access_token": {
                "access_token": "user-token",
                "expires_in": 7200,
                "openid": "user",
                "refresh_token": "refresh",
            },
            "/sns/oauth2/refresh_token": {
                "access_token": "renewed",
                "openid": "user",
                "refresh_token": "refresh",
                "expires_in": 7200,
                "scope": "snsapi_userinfo",
            },
            "/sns/auth": {"errcode": 0},
            "/sns/userinfo": {"nickname": "测试"},
        }
        return httpx.Response(200, json=responses[request.url.path])

    with mock_client(handler) as client:
        oauth = AccessAPI(client)
        token = oauth.sns_access_token("code")
        oauth.sns_refresh_token(token.refresh_token)
        oauth.sns_auth(token.openid)
        assert oauth.sns_user_info(token.openid).nickname == "测试"
    assert queries == [
        {
            "appid": "app",
            "secret": "secret",
            "code": "code",
            "grant_type": "authorization_code",
        },
        {"appid": "app", "refresh_token": "refresh", "grant_type": "refresh_token"},
        {
            "access_token": "renewed",
            "openid": "user",
        },
        {
            "access_token": "renewed",
            "openid": "user",
        },
    ]


def test_oauth_exchange_timeout_is_redacted_and_never_retried():
    calls = []
    credentials = {"secret": "private-secret", "code": "private-code"}

    def handler(request):
        calls.append(request)
        raise httpx.ReadTimeout(str(request.url), request=request)

    with mock_client(handler, max_retries=2, secret_id=credentials["secret"]) as client:
        with pytest.raises(WeChatTransportError) as error:
            AccessAPI(client).sns_access_token(credentials["code"])
    trace = "".join(
        traceback.format_exception(
            type(error.value), error.value, error.value.__traceback__
        )
    )
    assert len(calls) == 1
    assert not any(value in trace for value in credentials.values())
    assert error.value.__context__ is None


@pytest.mark.parametrize("mime", ["text/plain", "text/csv", "application/octet-stream"])
def test_bill_preserves_bytes_and_reports_json_errors(mime):
    bill = "交易日期,金额\r\n".encode("gbk")
    bodies = iter([bill, b'\xef\xbb\xbf{"errcode":"40001","errmsg":"invalid token"}'])

    def handler(request):
        return httpx.Response(200, content=next(bodies), headers={"Content-Type": mime})

    with mock_client(handler, mch_id="merchant") as client:
        download = NonTaxPayAPI(client).non_tax_download_bill
        assert download("20261120") == bill
        with pytest.raises(WeChatAPIError) as error:
            download("20261120")
        assert error.value.code == 40001


def test_onecode_download_after_finished():
    calls = []

    def handler(request):
        calls.append(json.loads(request.content))
        results = [
            {"application_id": 7},
            {
                "status": "FINISH",
                "code_generate_list": [{"code_start": 0, "code_end": 9999}],
            },
            {"buffer": "b2ZmbGluZQ=="},
        ]
        return httpx.Response(200, json=results[len(calls) - 1])

    with mock_client(handler) as client:
        api = OneCodeAPI(client)
        application = api.intp_market_code_apply_code(10000, "batch").application_id
        status = api.intp_market_code_apply_code_query(application_id=application)
        assert status.status == "FINISH"
        result = api.intp_market_code_apply_code_download(
            application, **status.code_generate_list[0].model_dump(exclude_unset=True)
        )
        assert result.buffer == "b2ZmbGluZQ=="
    assert calls == [
        {"code_count": 10000, "isv_application_id": "batch"},
        {"application_id": 7},
        {"application_id": 7, "code_start": 0, "code_end": 9999},
    ]


def test_mass_send_and_check_status():
    calls = []

    def handler(request):
        calls.append((request.url.path, json.loads(request.content)))
        return httpx.Response(
            200,
            json={"msg_id": 123} if len(calls) == 1 else {"msg_status": "SEND_SUCCESS"},
        )

    with mock_client(handler) as client:
        msg = MessageAPI(client).mass_send(
            ["u1", "u2"], "text", text={"content": "公告"}
        )
        status = MessageAPI(client).mass_msg_get(str(msg.msg_id))
        assert status.msg_status == "SEND_SUCCESS"
    assert calls == [
        (
            "/cgi-bin/message/mass/send",
            {
                "touser": ["u1", "u2"],
                "msgtype": "text",
                "text": {"content": "公告"},
                "send_ignore_reprint": 0,
            },
        ),
        ("/cgi-bin/message/mass/get", {"msg_id": "123"}),
    ]


def test_permanent_qr_omits_expiry():
    def handler(request):
        assert json.loads(request.content) == {
            "action_name": "QR_LIMIT_STR_SCENE",
            "action_info": {"scene": {"scene_str": "store"}},
        }
        return httpx.Response(200, json={"ticket": "permanent"})

    with mock_client(handler) as client:
        assert (
            QRCodesAPI(client)
            .create_qr_code("QR_LIMIT_STR_SCENE", {"scene": {"scene_str": "store"}})
            .ticket
            == "permanent"
        )


def test_followers_next_openid():
    queries = []

    def handler(request):
        queries.append(dict(request.url.params))
        openid, cursor = ("u1", "cursor") if len(queries) == 1 else ("u2", "")
        return httpx.Response(
            200, json={"data": {"openid": [openid]}, "next_openid": cursor}
        )

    with mock_client(handler) as client:
        first = UserInfoAPI(client).get_fans()
        last = UserInfoAPI(client).get_fans(next_openid=first.next_openid)
    assert first.data.openid + last.data.openid == ["u1", "u2"]
    assert last.next_openid == ""
    assert queries == [
        {"access_token": "stored"},
        {"access_token": "stored", "next_openid": "cursor"},
    ]


def test_oauth_user_token_is_scoped_to_app_and_openid():
    from wechat_sdk_python.core import MemoryTokenStore

    store = MemoryTokenStore()
    store.set("access_token", "account-token")
    seen = []

    def handler(request):
        params = request.url.params
        if request.url.path == "/sns/oauth2/access_token":
            return httpx.Response(
                200,
                json={
                    "openid": params["code"],
                    "refresh_token": "refresh",
                    "expires_in": 7200,
                    "access_token": params["appid"] + "-" + params["code"],
                },
            )
        seen.append((params["openid"], params["access_token"]))
        return httpx.Response(200, json={})

    with httpx.Client(transport=httpx.MockTransport(handler)) as http:
        for app in ("a", "b"):
            oauth = AccessAPI(
                OfficialAccountClient(
                    app_id=app, secret_id="s", http_client=http, token_store=store
                )
            )
            with pytest.raises(ValueError, match="OpenID"):
                oauth.sns_user_info("first")
            for user in ("first", "second"):
                oauth.sns_access_token(user)
        for app in ("a", "b"):
            oauth = AccessAPI(
                OfficialAccountClient(app_id=app, http_client=http, token_store=store)
            )
            for user in ("first", "second"):
                oauth.sns_user_info(user)
    assert seen == [
        ("first", "a-first"),
        ("second", "a-second"),
        ("first", "b-first"),
        ("second", "b-second"),
    ]


def test_ordinary_access_token_read_timeout_is_not_retried():
    calls = []

    def handler(request):
        calls.append(request.url.path)
        raise httpx.ReadTimeout("lost reply", request=request)

    with mock_client(handler, max_retries=2) as client:
        with pytest.raises(WeChatTransportError):
            BaseAPI(client).get_access_token()
    assert calls == ["/cgi-bin/token"]


@pytest.mark.parametrize("use_ttl_store", [False, True])
def test_oauth_expiry_and_refresh_across_instances(monkeypatch, use_ttl_store):
    from wechat_sdk_python.core import MemoryTokenStore

    class SimpleStore(dict):
        set = dict.__setitem__

    store = MemoryTokenStore() if use_ttl_store else SimpleStore()
    clock = [10000]
    monkeypatch.setattr(
        "wechat_sdk_python.official_account.client.time", lambda: clock[0]
    )
    monkeypatch.setattr("wechat_sdk_python.core.session.time", lambda: clock[0])
    used_tokens = []

    def handle(request):
        path = request.url.path
        if path == "/sns/userinfo":
            used_tokens.append(request.url.params["access_token"])
            return httpx.Response(200, json={"openid": "user"})
        token = "fresh" if path == "/sns/oauth2/refresh_token" else "first"
        return httpx.Response(
            200,
            json={
                "expires_in": 10,
                "openid": "user",
                "refresh_token": "refresh",
                "scope": "snsapi_userinfo",
                "access_token": token,
            },
        )

    with httpx.Client(transport=httpx.MockTransport(handle)) as http:
        issuer = OfficialAccountClient(
            app_id="app", secret_id="secret", http_client=http, token_store=store
        )
        reader = OfficialAccountClient(
            app_id="app", http_client=http, token_store=store
        )
        AccessAPI(issuer).sns_access_token("code")
        clock[0] += 9
        AccessAPI(reader).sns_user_info("user")
        clock[0] += 1
        with pytest.raises(ValueError, match="OpenID"):
            AccessAPI(reader).sns_user_info("user")
        AccessAPI(issuer).sns_refresh_token("refresh")
        AccessAPI(reader).sns_user_info("user")
        store.set("oauth_access_token:app:old", "legacy")
        AccessAPI(reader).sns_user_info("old")
    assert used_tokens == ["first", "fresh", "legacy"]


def test_expired_oauth_read_cannot_overwrite_a_concurrent_refresh(monkeypatch):
    key = "oauth_access_token:app:user"
    monkeypatch.setattr("wechat_sdk_python.official_account.client.time", lambda: 1000)

    class ReplicatedStore(dict):
        # A reader may still see the previous value while the write store is current.
        snapshot = None
        set = dict.__setitem__

        def get(self, name):
            if name == key and self.snapshot is not None:
                return self.snapshot
            return super().get(name)

    store = ReplicatedStore()
    store[key] = store.snapshot = "oauth-v1:999:expired"

    def handle(request):
        if request.url.path == "/sns/oauth2/refresh_token":
            return httpx.Response(
                200,
                json={
                    "openid": "user",
                    "refresh_token": "refresh",
                    "access_token": "new",
                    "expires_in": 7200,
                    "scope": "snsapi_userinfo",
                },
            )
        assert request.url.params["access_token"] == "new"
        return httpx.Response(200, json={"openid": "user"})

    with httpx.Client(transport=httpx.MockTransport(handle)) as http:
        writer = OfficialAccountClient(
            app_id="app", http_client=http, token_store=store
        )
        reader = OfficialAccountClient(
            app_id="app", http_client=http, token_store=store
        )
        AccessAPI(writer).sns_refresh_token("refresh")
        with pytest.raises(ValueError, match="OpenID"):
            AccessAPI(reader).sns_user_info("user")
        store.snapshot = None
        assert AccessAPI(reader).sns_user_info("user").open_id == "user"
