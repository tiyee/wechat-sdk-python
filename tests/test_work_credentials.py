import json
from collections import Counter

import httpx
import pytest
from pydantic import ValidationError

from wechat_sdk_python.work import (
    WorkClient,
    WorkCustomizedClient,
    WorkHardwareClient,
    WorkProviderClient,
    WorkThirdPartyClient,
)
from wechat_sdk_python.work.api.agent import AgentAPI
from wechat_sdk_python.work.api.auth import AuthAPI
from wechat_sdk_python.work.api.corp_group.corp_group import CorpGroupAPI
from wechat_sdk_python.work.api.id_convert.id_convert import IdConvertAPI
from wechat_sdk_python.work.api.meeting.meeting import MeetingAPI
from wechat_sdk_python.work.api.mini_program import MiniProgramAPI
from wechat_sdk_python.work.api.open_hw.open_hw import OpenHwAPI
from wechat_sdk_python.work.api.pay_tool import PayToolAPI
from wechat_sdk_python.work.api.service.service import ServiceAPI
from wechat_sdk_python.work.exceptions import WorkAPIError, WorkNetworkError


@pytest.mark.parametrize(
    ("kind", "errcode", "expected_fetches"),
    [
        ("model", 710400, (2, 0)),
        ("model", 710401, (2, 0)),
        ("device", 40106, (1, 2)),
        ("device", 42021, (1, 2)),
        ("model", 40106, (1, 0)),  # Keep a valid model credential.
    ],
)
def test_rejected_hardware_credentials_refresh_only_the_matching_kind(
    kind, errcode, expected_fetches
):
    fetched = Counter()
    used = []

    def handle(req):
        path = req.url.path
        for source in ("model", "device"):
            if path.endswith(f"/get_{source}_token"):
                fetched[source] += 1
                return httpx.Response(
                    200,
                    json={
                        f"{source}_access_token": f"{source}-{fetched[source]}",
                        "expires_in": 7200,
                    },
                )
        used.append(req.url.params[f"{kind}_access_token"])
        return httpx.Response(200, json={"errcode": errcode if len(used) == 1 else 0})

    with httpx.Client(transport=httpx.MockTransport(handle)) as http:
        hw = WorkHardwareClient(
            model_id="m",
            model_secret="s",
            model_ticket="t",
            device_sn="sn",
            device_secret="d",
            http_client=http,
        )

        def call():
            if kind == "model":
                return OpenHwAPI(hw).device.get_device_detail(device_sn="sn")
            return OpenHwAPI(hw).device.gen_login_qrcode(type=1)

        with pytest.raises(WorkAPIError) as failed:
            call()
        assert failed.value.code == errcode
        call()
        assert (fetched["model"], fetched["device"]) == expected_fetches
        assert used == [f"{kind}-1", f"{kind}-{fetched[kind]}"]


@pytest.mark.parametrize("third_party", [False, True])
@pytest.mark.parametrize("use_resource", [True, False])
def test_work_login_code_is_not_replayed_after_a_read_timeout(
    third_party, use_resource
):
    seen = []

    def handle(req):
        if req.url.path.endswith("/get_suite_token"):
            return httpx.Response(
                200, json={"suite_access_token": "suite", "expires_in": 7200}
            )
        seen.append((req.url.path, req.url.params["js_code"]))
        raise httpx.ReadTimeout("lost response", request=req)

    with httpx.Client(transport=httpx.MockTransport(handle)) as http:
        if third_party:
            app = WorkThirdPartyClient(
                suite_id="s",
                suite_secret="secret",
                suite_ticket="t",
                http_client=http,
                max_retries=2,
            )
            api = ServiceAPI(app).miniprogram
        else:
            app = WorkClient(http_client=http, max_retries=2)
            app.token_store.set("access_token", "corp")
            api = MiniProgramAPI(app)
        prefix = "/cgi-bin/service" if third_party else "/cgi-bin"
        with pytest.raises(WorkNetworkError):
            if use_resource:
                api.jscode2session(js_code="use-once")
            else:
                app.request(
                    "GET",
                    prefix + "/miniprogram/jscode2session",
                    params={"js_code": "use-once"},
                )
    assert seen == [(prefix + "/miniprogram/jscode2session", "use-once")]


def test_invoices_only_use_the_provider_credential():
    requests = []

    def handle(req):
        if req.url.path.endswith("/get_provider_token"):
            return httpx.Response(
                200, json={"provider_access_token": "p", "expires_in": 7200}
            )
        requests.append(req)
        return httpx.Response(200, json={"errcode": 0})

    with httpx.Client(transport=httpx.MockTransport(handle)) as http:
        client = WorkProviderClient(corpid="c", provider_secret="s", http_client=http)
        update = dict(
            order_id="o", oper_userid="op", invoice_status=2, invoice_note="sent"
        )
        PayToolAPI(client).get_invoice_list(start_time=0, end_time=60)
        PayToolAPI(client).mark_invoice_status(**update)
        assert [json.loads(req.content) for req in requests] == [
            {"start_time": 0, "end_time": 60},
            update,
        ]
        assert all(
            dict(req.url.params) == {"provider_access_token": "p"} for req in requests
        )


def test_downstream_exchange_keeps_application_tokens_separate(monkeypatch):
    now = [1000]
    monkeypatch.setattr("wechat_sdk_python.work._session.time", lambda: now[0])
    exchanges = Counter()

    def handle(req):
        body = json.loads(req.content)
        if req.url.path == "/cgi-bin/corpgroup/corp/gettoken":
            assert req.url.params["access_token"] == "upstream"
            assert body["business_type"] == 1
            key = (body["corpid"], body["agentid"])
            exchanges[key] += 1
            return httpx.Response(
                200,
                json={
                    "access_token": f"{key[0]}-{key[1]}-{exchanges[key]}",
                    "expires_in": 30,
                },
            )
        if req.url.path == "/cgi-bin/miniprogram/transfer_session":
            assert body == {"userid": "u", "session_key": "s"}
            return httpx.Response(200, json={"userid": req.url.params["access_token"]})
        pytest.fail(f"unexpected request to {req.url.path}")

    with httpx.Client(transport=httpx.MockTransport(handle)) as http:
        parent = WorkCustomizedClient(
            app_id="parent", secret_id="app", http_client=http
        )
        parent.token_store.set("access_token", "upstream")
        first = parent.for_downstream(corpid="a", agentid=1, business_type=1)
        second = parent.for_downstream(corpid="b", agentid=2, business_type=1)

        def transfer(client):
            return (
                MiniProgramAPI(client)
                .transfer_session(userid="u", session_key="s")
                .userid
            )

        with pytest.raises(ValueError, match="downstream"):
            transfer(parent)
        assert [transfer(c) for c in (first, second, first)] == [
            "a-1-1",
            "b-2-1",
            "a-1-1",
        ]
        assert first.get_access_token() == "a-1-1"
        now[0] += 31
        assert transfer(first) == "a-1-2"
        assert exchanges == {("a", 1): 2, ("b", 2): 1}
        assert parent.get_access_token() == "upstream"
        external = WorkClient(http_client=http)
        external.token_store.set("access_token", "already-bound")
        assert transfer(external) == "already-bound"


def test_downstream_exchange_rejects_a_success_response_missing_the_token():
    with httpx.Client(
        transport=httpx.MockTransport(
            lambda _: httpx.Response(200, json={"errcode": 0})
        )
    ) as http:
        parent = WorkClient(http_client=http)
        parent.token_store.set("access_token", "parent")
        with pytest.raises(ValidationError):
            CorpGroupAPI(parent).corp.gettoken(corpid="child", agentid=7)


def test_roles_are_checked_before_contacting_wecom():
    with httpx.Client(
        transport=httpx.MockTransport(lambda _: pytest.fail("unexpected network call"))
    ) as http:
        suite = WorkThirdPartyClient(
            suite_id="s", suite_secret="secret", suite_ticket="ticket", http_client=http
        )
        custom = WorkCustomizedClient(http_client=http)
        app = WorkClient(http_client=http)
        for client in (suite, custom):
            with pytest.raises(ValueError, match="does not support"):
                MeetingAPI(client).rooms.list(limit=10)
            with pytest.raises(ValueError, match="does not support"):
                AuthAPI(client).get_tfa_info(code="code")
            with pytest.raises(ValueError, match="does not support"):
                AgentAPI(client).set(agentid=1)
        with pytest.raises(ValueError, match="does not support"):
            IdConvertAPI(app).open_kfid(open_kfid_list=["kf"])
