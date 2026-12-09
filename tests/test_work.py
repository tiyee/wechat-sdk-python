import hashlib
import json
import re
from concurrent.futures import ThreadPoolExecutor
from inspect import Parameter, signature
from pathlib import Path
from typing import get_args, get_origin, get_type_hints

import httpx
import pytest
from account_contracts import bind_route
from pydantic import ValidationError
from typing_extensions import Required

from wechat_sdk_python.core import MemoryTokenStore
from wechat_sdk_python.work import (
    WorkBotClient,
    WorkClient,
    WorkCustomizedClient,
    WorkHardwareClient,
    WorkProviderClient,
    WorkThirdPartyClient,
)
from wechat_sdk_python.work.api.agent import AgentAPI
from wechat_sdk_python.work.api.ai_bot.topic import TopicAPI
from wechat_sdk_python.work.api.batch import BatchAPI
from wechat_sdk_python.work.api.exmail.account import AccountAPI
from wechat_sdk_python.work.api.external_contact.external_contact import (
    ExternalContactAPI,
)
from wechat_sdk_python.work.api.hr import HrAPI
from wechat_sdk_python.work.api.license import LicenseAPI
from wechat_sdk_python.work.api.media.get import GetAPI
from wechat_sdk_python.work.api.media.media import MediaAPI
from wechat_sdk_python.work.api.meeting.meeting import MeetingAPI
from wechat_sdk_python.work.api.meeting.rooms import RoomsAPI
from wechat_sdk_python.work.api.message import MessageAPI
from wechat_sdk_python.work.api.oa.oa import OaAPI
from wechat_sdk_python.work.api.pay_tool import PayToolAPI
from wechat_sdk_python.work.api.user import UserAPI
from wechat_sdk_python.work.api.we_doc.we_doc import WeDocAPI
from wechat_sdk_python.work.api.we_drive.we_drive import WeDriveAPI
from wechat_sdk_python.work.exceptions import WorkAPIError, WorkSystemError

ROUTES = re.findall(
    r"^\| `([\w.]+)` \| `(GET|POST) (/cgi-bin/[^ ]+)` \| ([^|]+?) \| ([^|]+?) \|",
    (Path(__file__).parents[1] / "docs/work-api.md").read_text(),
    re.M,
)
TOKEN_RESPONSES = {
    "/cgi-bin/gettoken": {"access_token": "corp", "expires_in": 7200},
    "/cgi-bin/service/get_provider_token": {
        "provider_access_token": "provider",
        "expires_in": 7200,
    },
    "/cgi-bin/service/get_suite_token": {
        "suite_access_token": "suite",
        "expires_in": 7200,
    },
    "/cgi-bin/service/get_corp_token": {
        "access_token": "authorized",
        "expires_in": 7200,
    },
    "/cgi-bin/corpgroup/corp/gettoken": {
        "access_token": "downstream",
        "expires_in": 7200,
    },
    "/cgi-bin/aibot/get_token": {"access_token": "bot"},
    "/cgi-bin/openhw/get_model_token": {
        "model_access_token": "model",
        "expires_in": 7200,
    },
    "/cgi-bin/openhw/get_device_token": {
        "device_access_token": "device",
        "expires_in": 7200,
    },
}
SUITE = dict(
    suite_id="suite-id",
    suite_secret="suite-key",
    suite_ticket="ticket",
    auth_corpid="enterprise",
    permanent_code="permanent",
)
CREDENTIALS = {
    "企业": ("access_token", "corp"),
    "下游企业": ("access_token", "downstream"),
    "套件": ("suite_access_token", "suite"),
    "服务商": ("provider_access_token", "provider"),
    "机器人": ("access_token", "bot"),
    "型号": ("model_access_token", "model"),
    "设备": ("device_access_token", "device"),
    "注册同步": ("access_token", "registration"),
    "Webhook key": ("key", "value"),
    "response_code": ("response_code", "value"),
}


def required_body_fields(params):
    if "fields" in params:
        unpacked = get_args(params["fields"].annotation)
        if unpacked and hasattr(unpacked[0], "__required_keys__"):
            body = unpacked[0]
            types = get_type_hints(body)
            return {name: types[name] for name in body.__required_keys__}
    return {}


def route_arguments(entry, method):
    params = signature(method).parameters
    annotations = {
        name: param.annotation
        for name, param in params.items()
        if param.kind == Parameter.KEYWORD_ONLY and param.default is Parameter.empty
    }
    annotations.update(required_body_fields(params))

    def example(typ):
        origin = get_origin(typ)
        if origin is Required:
            return example(get_args(typ)[0])
        if origin is list:
            return [example(get_args(typ)[0])]
        return {int: 1, bool: True, dict: {"key": "value"}}.get(origin or typ, "value")

    args = {name: example(typ) for name, typ in annotations.items()}
    if "access_token" in args:
        args["access_token"] = "registration"
    if "media" in args:
        args["media"] = ("proof.png", b"\x89PNG\r\n\x1a\nexample", "image/png")
    branches = {
        "agent.replace_group": {"reset": True},
        "exmail.account.act_email": {"user_id": "member"},
        "hr.get_staff_info": {"get_all": True},
        "hr.update_staff_info": {"remove_items": [{"group_type": 1, "sub_idx": 0}]},
        "mini_app_pay.create_order": {
            "amount": {"total": 100, "currency": "CNY"},
            "payer": {"openid": "payer"},
        },
        "mini_app_pay.get_bill": {"bill_date": "2026-12-01"},
        "mini_app_pay.refund": {
            "amount": {"refund": 1, "total": 100, "currency": "CNY"}
        },
        "meeting.get_info": {"meeting_id": "meeting"},
        "meeting.webinar.get": {"meeting_code": "123"},
        "meeting.webinar.list_guest": {"meeting_code": "123"},
        "external_contact.del_pending_subsciber": {
            "pending_info": [{"student_name": "学生", "mobile": "13800000000"}]
        },
        "we_doc.smart_sheet.webhook": {"add_records": [{"values": {}}]},
        "external_contact.del_corp_tag": {"tag_id": ["tag"]},
        "external_contact.del_strategy_tag": {"tag_id": ["tag"]},
        "external_contact.add_moment_task": {"text": {"content": "moment"}},
        "external_contact.add_msg_template": {"text": {"content": "message"}},
        "open_hw.device.report_printer_job_status": {"status": 2},
        "message.send": {
            "to_user": "member",
            "msg_type": "text",
            "text": {"content": "Hello"},
        },
        "message.update_template_card": {"button": {"replace_name": "Updated"}},
        "kf.send_msg_on_event": {"msg_type": "text", "text": {"content": "Hello"}},
        "oa.apply_event": {"use_template_approver": 1},
        "pay_tool.mark_invoice_status": {"invoice_status": 1, "invoice_note": "posted"},
        "we_doc.rename_doc": {"doc_id": "doc"},
        "we_doc.del_doc": {"doc_id": "doc"},
        "we_doc.doc_share": {"doc_id": "doc"},
        "we_drive.file_download": {"file_id": "file"},
        "we_drive.file_upload": {"selected_ticket": "ticket"},
    }
    args.update(branches.get(entry, {}))
    return args


def test_every_documented_route_dispatches_with_its_identity():
    sent = []

    def handle(request):
        sent.append(request)
        path = request.url.path
        if path in ("/cgi-bin/media/get", "/cgi-bin/media/get/jssdk"):
            return httpx.Response(200, content=b"audio")
        data = (
            {"group_list": []} if path == "/cgi-bin/hr/get_fields" else {"errcode": 0}
        )
        if path.endswith(
            ("/media/upload", "/media/upload_attachment", "/upload_media")
        ):
            data = {"media_id": "m"}
        if path.endswith("/hr/get_staff_info"):
            data = {"field_info": []}
        return httpx.Response(200, json=TOKEN_RESPONSES.get(path, data))

    with httpx.Client(transport=httpx.MockTransport(handle)) as http:
        app = WorkClient(app_id="corp", secret_id="appsecret", http_client=http)
        delegated = WorkCustomizedClient(
            app_id="corp", secret_id="secret", http_client=http
        )
        suite = WorkThirdPartyClient(**SUITE, http_client=http)
        provider = WorkProviderClient(
            corpid="sp", provider_secret="secret", pay_key="pay-key", http_client=http
        )
        bot = WorkBotClient(bot_id="bot", secret_id="secret", http_client=http)
        hardware = WorkHardwareClient(
            model_id="model",
            model_secret="secret",
            model_ticket="ticket",
            device_sn="sn",
            device_secret="secret",
            http_client=http,
        )
        clients = {
            "下游企业": app.for_downstream(corpid="target", agentid=1),
            "套件": suite,
            "服务商": provider,
            "型号": hardware,
            "设备": hardware,
            "机器人": bot,
            "企业 secret": app,
            "套件 ticket": suite,
            "服务商 secret": provider,
            "型号 ticket": hardware,
            "机器人签名": bot,
            "注册同步": provider,
        }
        assert len({row[2] for row in ROUTES}) == len(ROUTES) == 832
        for entry, verb, path, kind, denied in ROUTES:
            client = clients.get(kind, app)
            expected = CREDENTIALS.get(kind)
            if kind == "企业" and "自建" in denied:
                client = suite if "代开发" in denied else delegated
                if client is suite:
                    expected = ("access_token", "authorized")
            if entry == "service.get_login_info":
                expected = ("access_token", "provider")
            method = bind_route(client, entry)
            args = route_arguments(entry, method)
            method(**args)
            req = sent[-1]
            assert (req.method, req.url.host, req.url.path) == (
                verb,
                "qyapi.weixin.qq.com",
                path,
            ), entry
            if expected:
                assert req.url.params[expected[0]] == expected[1], entry
            credentials = {k for k in req.url.params if k.endswith("access_token")}
            assert credentials == (
                {expected[0]}
                if expected and expected[0].endswith("access_token")
                else set()
            ), entry
            sent_count = len(sent)
            for key in required_body_fields(signature(method).parameters):
                without_key = args.copy()
                del without_key[key]
                for invalid, kind in [
                    (without_key, "missing"),
                    ({**args, key: None}, "null_field"),
                ]:
                    with pytest.raises(ValidationError) as error:
                        method(**invalid)
                    assert any(
                        e["loc"] == (key,) and e["type"] == kind
                        for e in error.value.errors()
                    ), (entry, key)
            assert len(sent) == sent_count, entry


def test_third_party_exchanges_and_cache_are_scoped_to_suite_and_tenant(monkeypatch):
    calls = []
    now = [1000]
    monkeypatch.setattr("wechat_sdk_python.work._session.time", lambda: now[0])
    current_ticket = ["ticket-a"]

    def handler(req):
        calls.append(req)
        path = req.url.path
        body = json.loads(req.content) if req.content else {}
        if path.endswith("/get_suite_token"):
            assert body == {
                "suite_id": "suite-id",
                "suite_secret": "suite-key",
                "suite_ticket": current_ticket[0],
            }
            assert not req.url.params
            return httpx.Response(
                200, json={"suite_access_token": "suite", "expires_in": 30}
            )
        if path.endswith("/get_corp_token"):
            assert dict(req.url.params) == {"suite_access_token": "suite"}
            assert set(body) == {"auth_corpid", "permanent_code"}
            return httpx.Response(
                200, json={"access_token": body["auth_corpid"], "expires_in": 20}
            )
        assert req.url.params["userid"] == "member"
        return httpx.Response(
            200, json={"userid": "member", "tenant": req.url.params["access_token"]}
        )

    with httpx.Client(transport=httpx.MockTransport(handler)) as http:
        shared = MemoryTokenStore()

        def client(tenant):
            return WorkThirdPartyClient(
                **{
                    **SUITE,
                    "auth_corpid": tenant,
                    "suite_ticket": lambda: current_ticket[0],
                },
                http_client=http,
                token_store=shared,
            )

        a, b = client("a"), client("b")
        assert [UserAPI(c).get(userid="member").tenant for c in (a, b, a, b)] == [
            "a",
            "b",
            "a",
            "b",
        ]
        assert sum(r.url.path.endswith("/get_suite_token") for r in calls) == 1
        assert sum(r.url.path.endswith("/get_corp_token") for r in calls) == 2
        current_ticket[0] = "ticket-b"
        now[0] += 60
        assert UserAPI(a).get(userid="member").tenant == "a"
        assert sum(r.url.path.endswith("/get_suite_token") for r in calls) == 2


def test_per_app_cache_and_rejected_token_are_isolated():
    token_requests = []
    stale = [False]

    def handle(req):
        if req.url.path.endswith("/gettoken"):
            opts = dict(req.url.params)
            assert opts["corpid"] == "enterprise"
            token_requests.append(opts["corpsecret"])
            return httpx.Response(
                200, json={"access_token": opts["corpsecret"], "expires_in": 7200}
            )
        if stale[0]:
            return httpx.Response(200, json={"errcode": 42001, "errmsg": "expired"})
        return httpx.Response(200, json={"group_list": []})

    with httpx.Client(transport=httpx.MockTransport(handle)) as http:
        store = MemoryTokenStore()
        a, b = [
            WorkClient(
                app_id="enterprise", secret_id=s, token_store=store, http_client=http
            )
            for s in ("A", "B")
        ]
        with ThreadPoolExecutor(max_workers=6) as executor:
            assert (
                list(executor.map(lambda _: a.get_access_token(), range(12)))
                == ["A"] * 12
            )
        assert b.get_access_token() == "B"
        stale[0] = True
        with pytest.raises(WorkAPIError):
            HrAPI(a).get_fields()
        assert (b.get_access_token(), a.get_access_token()) == ("B", "A")
        assert token_requests == ["A", "B", "A"]


def test_role_exclusions_fail_before_network():
    with httpx.Client(
        transport=httpx.MockTransport(lambda _: pytest.fail("unexpected network call"))
    ) as http:
        suite = WorkThirdPartyClient(**SUITE, http_client=http)
        custom = WorkCustomizedClient(http_client=http)
        provider = WorkProviderClient(
            corpid="corp", provider_secret="secret", http_client=http
        )
        for client in (suite, custom):
            with pytest.raises(ValueError, match="does not support"):
                HrAPI(client).get_fields()
        with pytest.raises(ValueError, match="corp credential"):
            UserAPI(provider).get(userid="member")
        with pytest.raises(ValueError, match="provider credential"):
            LicenseAPI(suite).get_order(order_id="order")


def test_multipart_downloads_json_and_unsafe_url():
    responses = iter(
        [
            httpx.Response(200, json={"media_id": "m"}),
            httpx.Response(
                206, content=b"hello world", headers={"Content-Type": "text/plain"}
            ),
            httpx.Response(
                200,
                content=b'{"errcode":40007,"errmsg":"bad id"}',
                headers={"Content-Type": "application/octet-stream"},
            ),
            httpx.Response(
                200, json={"download_url": "https://untrusted.example/file"}
            ),
            httpx.Response(
                200, json={"download_url": "https://wedrive.weixin.qq.com/file"}
            ),
        ]
    )
    seen = []

    def handle(req):
        seen.append(req)
        return next(responses)

    with httpx.Client(transport=httpx.MockTransport(handle)) as http:
        c = WorkClient(http_client=http)
        c.token_store.set("access_token", "external")
        assert (
            MediaAPI(c)
            .upload(type="file", media=("x.txt", b"file content", "text/plain"))
            .media_id
            == "m"
        )
        assert (
            'name="media"; filename="x.txt"; filelength=12' in seen[-1].content.decode()
        )
        assert dict(seen[-1].url.params) == {"type": "file", "access_token": "external"}
        assert MediaAPI(c).get(media_id="m", byte_range="bytes=0-10") == b"hello world"
        assert seen[-1].headers["range"] == "bytes=0-10"
        with pytest.raises(WorkAPIError, match="bad id"):
            GetAPI(c).jssdk(media_id="m")
        with pytest.raises(WorkSystemError, match="download URL"):
            WeDriveAPI(c).file_download(fileid="f")
        assert (
            WeDriveAPI(c)
            .file_download(fileid="f")
            .download_url.startswith("https://wedrive.")
        )


def test_provider_checkout_and_bot_signatures():
    cases = []

    def handle(req):
        path = req.url.path
        fields = json.loads(req.content)
        if path.endswith("/get_token"):
            text = f"bot-secret{fields['bot_id']}{fields['time']}{fields['nonce']}"
            assert fields["signature"] == hashlib.sha256(text.encode()).hexdigest()
        cases.append((path, fields))
        return httpx.Response(200, json=TOKEN_RESPONSES.get(path, {"errcode": 0}))

    with httpx.Client(transport=httpx.MockTransport(handle)) as http:
        provider = WorkProviderClient(
            corpid="sp",
            provider_secret="provider-key",
            pay_key="pay-key",
            http_client=http,
        )
        PayToolAPI(provider).open_order(
            ts=123, nonce_str="abc", product_list={"items": [{"num": 2}, {"num": 1}]}
        )
        import base64
        import hmac

        expected = hmac.digest(
            b"pay-key", b"nonce_str=abc&num=1&num=2&ts=123", "sha256"
        )
        assert cases[0][1] == {"corpid": "sp", "provider_secret": "provider-key"}
        assert cases[-1][1]["sig"] == base64.b64encode(expected).decode()
        bot = WorkBotClient(bot_id="bot-id", secret_id="bot-secret", http_client=http)
        TopicAPI(bot).search(keyword_list=["topic"])


def test_hr_response_and_json_business_fields():
    seen = []

    def handle(req):
        seen.append(req)
        data = {
            "group_list": [
                {
                    "group_id": 1001,
                    "group_name": "基本信息",
                    "field_list": [
                        {
                            "fieldid": 1,
                            "field_name": "姓名",
                            "field_type": 1,
                            "value_type": 1,
                            "is_must": True,
                        }
                    ],
                }
            ]
        }
        return httpx.Response(
            200, json=data if req.method == "GET" else {"msgid": "42"}
        )

    with httpx.Client(transport=httpx.MockTransport(handle)) as http:
        c = WorkClient(http_client=http)
        c.token_store.set("access_token", "token")
        assert HrAPI(c).get_fields().group_list[0].field_list[0].field_name == "姓名"
        payload = dict(
            agentid=1, touser="member", msgtype="text", text={"content": "测试"}
        )
        assert MessageAPI(c).send(debug=1, **payload).msgid == "42"
        assert json.loads(seen[-1].content) == payload
        assert dict(seen[-1].url.params) == {"debug": "1", "access_token": "token"}


def test_missing_or_null_required_body_fields_fail_before_credentials():
    def unexpected(request):
        pytest.fail(f"Unexpected HTTP request to {request.url.path}")

    with httpx.Client(transport=httpx.MockTransport(unexpected)) as http:
        client = WorkClient(app_id="corp", secret_id="secret", http_client=http)
        for payload, key, kind in [
            ({"meeting_id": "private"}, "meeting_room_id_list", "missing"),
            ({"meeting_room_id_list": ["room"]}, "meeting_id", "missing"),
            (
                {"meeting_id": None, "meeting_room_id_list": ["room"]},
                "meeting_id",
                "null_field",
            ),
        ]:
            with pytest.raises(ValidationError) as error:
                RoomsAPI(client).book(**payload)
            assert [(e["loc"], e["type"]) for e in error.value.errors()] == [
                ((key,), kind)
            ]
            assert "private" not in str(error.value)


def test_conditional_and_alternative_fields_follow_the_selected_request():
    sent = []

    def reply(request):
        sent.append(json.loads(request.content))
        return httpx.Response(200, json={"errcode": 0})

    store = MemoryTokenStore()
    store.set("access_token", "test")
    with httpx.Client(transport=httpx.MockTransport(reply)) as http:
        api = WorkClient(token_store=store, http_client=http)
        good = [
            (
                ExternalContactAPI(api).update_product_album,
                {"product_id": "product", "product_sn": "new"},
            ),
            (MeetingAPI(api).get_info, {"meeting_code": "123"}),
            (MeetingAPI(api).create, {"admin_userid": "u", "title": "Meeting"}),
            (AccountAPI(api).act_email, {"publicemail_id": "public", "type": 1}),
            (AgentAPI(api).replace_group, {"reset": True, "extra": [None, False, 0]}),
            (AgentAPI(api).replace_group, {"reset": False, "grouplist": []}),
            (BatchAPI(api).openuserid_to_userid, {"open_userid_list": ["robot-user"]}),
            (WeDriveAPI(api).file_download, {"selected_ticket": "ticket"}),
            (
                WeDriveAPI(api).file_upload,
                {
                    "spaceid": "s",
                    "fatherid": "f",
                    "file_name": "a",
                    "file_base64_content": "YQ==",
                },
            ),
            (WeDocAPI(api).get_form_statistic, {"req_type": 1, "repeated_id": "r"}),
            (
                MessageAPI(api).update_template_card,
                {
                    "response_code": "r",
                    "agentid": 1,
                    "template_card": {"card_type": "text_notice"},
                },
            ),
            (
                OaAPI(api).applyevent,
                {
                    "creator_userid": "u",
                    "template_id": "t",
                    "apply_data": {},
                    "summary_list": [],
                    "use_template_approver": 1,
                },
            ),
        ]
        for method, payload in good:
            method(**payload)
            assert sent[-1] == payload
        bad = [
            (MeetingAPI(api).get_info, {}),
            (AccountAPI(api).act_email, {"type": 1, "publicemail_id": None}),
            (AgentAPI(api).replace_group, {"reset": False}),
            (
                WeDriveAPI(api).file_upload,
                {"spaceid": "s", "file_name": "a", "file_base64_content": "YQ=="},
            ),
            (
                WeDocAPI(api).get_form_statistic,
                {"req_type": 2, "repeated_id": "r", "end_time": 30},
            ),
            (
                MessageAPI(api).update_template_card,
                {"agentid": 1, "response_code": "r"},
            ),
            (
                OaAPI(api).applyevent,
                {
                    "creator_userid": "u",
                    "template_id": "t",
                    "apply_data": {},
                    "summary_list": [],
                    "use_template_approver": 0,
                },
            ),
        ]
        for method, payload in bad:
            with pytest.raises(ValidationError):
                method(**payload)
        assert len(sent) == len(good)
