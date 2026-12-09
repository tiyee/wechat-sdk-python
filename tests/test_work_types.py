import json
from inspect import signature
from typing import get_args, get_type_hints

import httpx
import pytest
from account_contracts import bind_route
from pydantic import ValidationError

from wechat_sdk_python.work import WorkClient
from wechat_sdk_python.work.api.auth import AuthAPI
from wechat_sdk_python.work.api.check_in import CheckInAPI
from wechat_sdk_python.work.api.exmail.group import GroupAPI
from wechat_sdk_python.work.api.exmail.public_mail import PublicMailAPI
from wechat_sdk_python.work.api.external_contact.message import (
    MessageAPI as ExternalContactMessageAPI,
)
from wechat_sdk_python.work.api.meeting.rooms import RoomsAPI
from wechat_sdk_python.work.api.message import MessageAPI
from wechat_sdk_python.work.api.user import UserAPI
from wechat_sdk_python.work.models.check_in import (
    GetCheckInOptionResponse,
    GetcheckinoptionResponse,
)


@pytest.mark.parametrize(
    ("method", "fields"),
    [
        ("message.update_template_card", {"template_card", "enable_id_trans"}),
        ("kf.send_msg_on_event", {"text", "msg_menu"}),
        ("kf.customer.upgrade_service", {"group_chat"}),
        ("exmail.app.compose_send", {"content_type"}),
        ("wedoc.get_form_statistic", {"start_time", "end_time", "limit", "cursor"}),
        ("wedoc.smartsheet.get_fields", {"view_id", "field_ids", "field_titles"}),
        ("wedoc.smartsheet.add_view", {"property_gantt", "property_calendar"}),
        ("meeting.get_realtime_attendee_list", {"cursor"}),
        ("wedoc.document.batch_update", {"version"}),
    ],
)
def test_documented_branch_keywords_are_in_the_public_request_type(method, fields):
    with WorkClient() as client:
        (body_type,) = get_args(get_type_hints(bind_route(client, method))["fields"])
        assert fields <= set(get_type_hints(body_type))


@pytest.mark.parametrize(
    ("method", "response"),
    [
        ("auth.getuserinfo", {"openid": "open", "external_userid": "external"}),
        ("service.auth.getuserinfo3rd", {"openid": "open"}),
        ("school.getuserinfo", {"student_userid": "student"}),
        (
            "service.school.getuserinfo3rd",
            {"students": [{"corpid": "corp", "student_userid": "student"}]},
        ),
        ("openhw.device.gen_login_qrcode", {"expires_in": 300}),
        (
            "meeting.create",
            {"meeting_code": "123", "meeting_link": "https://meeting.example"},
        ),
        ("agent.get_workbench_data", {"data": {"type": "keydata"}}),
        ("corp.apply_mass_call_ticket", {"mass_call_ticket": "ticket"}),
        ("oa.schedule.update", {"schedule_id": "new-id"}),
        ("tag.addtagusers", {"invalidlist": "a|b", "invalidparty": [2, 4]}),
        ("tag.deltagusers", {"invalidlist": "a|b", "invalidparty": [2, 4]}),
        (
            "wedoc.get_form_statistic",
            {"submit_users": [], "unfill_users": [], "cursor": 0, "has_more": False},
        ),
        ("wedoc.smartsheet.webhook", {"update_records": [{"record_id": "record"}]}),
    ],
)
def test_success_variants_are_declared_in_the_public_response_model(method, response):
    with WorkClient() as client:
        model = get_type_hints(bind_route(client, method))["return"]
        parsed = model.model_validate(response)
        wire_names = {field.alias or name for name, field in model.model_fields.items()}
        assert response.keys() <= wire_names
        assert parsed.model_dump(exclude_unset=True) == response


def test_mail_search_fuzzy_takes_a_numeric_flag():
    with WorkClient() as client:
        for method in (
            GroupAPI(client).search,
            PublicMailAPI(client).search,
        ):
            assert signature(method).parameters["fuzzy"].annotation is int


@pytest.mark.parametrize(
    ("method", "required", "old", "new", "value", "other"),
    [
        (
            "meeting.get_realtime_attendee_list",
            {"meetingid": "m"},
            "cursort",
            "cursor",
            "next",
            "different",
        ),
        (
            "wedoc.document.batch_update",
            {"docid": "d", "requests": []},
            "verison",
            "version",
            0,
            1,
        ),
    ],
)
def test_legacy_keywords_only_send_the_canonical_wire_field(
    method, required, old, new, value, other
):
    requests = []

    def respond(request):
        if request.url.path == "/cgi-bin/gettoken":
            return httpx.Response(200, json={"access_token": "app", "expires_in": 7200})
        requests.append(json.loads(request.content))
        return httpx.Response(200, json={"errcode": 0})

    with httpx.Client(transport=httpx.MockTransport(respond)) as http:
        app = WorkClient(app_id="corp", secret_id="secret", http_client=http)
        call = bind_route(app, method)
        for keys in ({old: value}, {new: value}, {old: value, new: value}):
            call(**required, **keys)
        with pytest.raises(ValueError, match="must match"):
            call(**required, **{old: value, new: other})

    assert requests == [dict(required, **{new: value})] * 3


def test_message_keywords_and_response_attributes_use_python_names():
    requests = []
    payload = {"msgid": "42", "invaliduser": "unknown", "extension": 1}

    def respond(request):
        requests.append(json.loads(request.content))
        return httpx.Response(200, json=payload)

    with httpx.Client(transport=httpx.MockTransport(respond)) as http:
        app = WorkClient(http_client=http)
        app.token_store.set("access_token", "test")
        content = {"content": "hello", "to_user": "nested key"}
        result = MessageAPI(app).send(
            to_user="member", to_party="1", msg_type="text", agent_id=7, text=content
        )
        assert result.msg_id == result.msgid == "42"
        assert result.invalid_user == "unknown"
        assert result.model_dump(exclude_unset=True) == payload
        MessageAPI(app).recall(msg_id=result.msg_id)
        ExternalContactMessageAPI(app).send(to_party=[1], msg_type="text", text=content)
        with pytest.raises(ValueError, match="touser"):
            MessageAPI(app).send(to_user="member", touser="other")

    assert requests == [
        {
            "touser": "member",
            "toparty": "1",
            "msgtype": "text",
            "agentid": 7,
            "text": content,
        },
        {"msgid": "42"},
        {"to_party": [1], "msgtype": "text", "text": content},
    ]


def test_user_info_method_and_user_id_keyword_keep_the_official_routes():
    requests = []

    def respond(request):
        requests.append((request.url.path, dict(request.url.params)))
        return httpx.Response(200, json={"userid": "member"})

    with httpx.Client(transport=httpx.MockTransport(respond)) as http:
        app = WorkClient(http_client=http)
        app.token_store.set("access_token", "token")
        auth = AuthAPI(app)
        assert auth.get_user_info(code="code").user_id == "member"
        assert auth.getuserinfo == auth.get_user_info
        users = UserAPI(app)
        assert "user_id" in signature(users.get).parameters
        users.get(user_id="member")
        users.get(userid="member")
        with pytest.raises(TypeError):
            users.get(user_id="member", userid="other")

    assert requests == [
        ("/cgi-bin/auth/getuserinfo", {"code": "code", "access_token": "token"}),
        ("/cgi-bin/user/get", {"userid": "member", "access_token": "token"}),
        ("/cgi-bin/user/get", {"userid": "member", "access_token": "token"}),
    ]


def test_check_in_imports_match_the_client_resource_and_response_type():
    def respond(request):
        assert request.url.path == "/cgi-bin/checkin/getcheckinoption"
        assert json.loads(request.content) == {
            "datetime": 1700000000,
            "useridlist": ["a"],
        }
        return httpx.Response(200, json={"info": []})

    with httpx.Client(transport=httpx.MockTransport(respond)) as http:
        app = WorkClient(http_client=http)
        app.token_store.set("access_token", "token")
        assert isinstance(CheckInAPI(app), CheckInAPI)
        result = CheckInAPI(app).get_check_in_option(
            datetime=1700000000, user_id_list=["a"]
        )
        assert isinstance(result, GetCheckInOptionResponse)
        assert GetcheckinoptionResponse is GetCheckInOptionResponse


def test_message_and_room_fields_validate_before_sending_and_keep_extensions():
    captured = []

    def respond(request):
        captured.append(json.loads(request.content))
        return httpx.Response(200, json={"errcode": 0})

    with httpx.Client(transport=httpx.MockTransport(respond)) as http:
        app = WorkClient(http_client=http)
        app.token_store.set("access_token", "test")
        for body in (
            {},
            {"agentid": 7, "msgtype": "text", "text": {}},
            {"agentid": 7, "msgtype": "text", "touser": ""},
            {"agentid": 7, "msgtype": "text", "touser": "a"},
            {"agentid": "7", "msgtype": "text", "touser": "a", "text": {}},
        ):
            with pytest.raises(ValidationError):
                MessageAPI(app).send(**body)
        for rooms, flag in (("room", False), (["room"], "false"), ([1], False)):
            with pytest.raises(ValidationError):
                RoomsAPI(app).book(
                    meeting_id="m", meeting_room_id_list=rooms, subject_visible=flag
                )
        details = {"futureName": [None, 0, False]}
        RoomsAPI(app).book(
            meetingid="m",
            meeting_room_id_list=["room"],
            subject_visible=False,
            extension=details,
        )
    assert captured == [
        {
            "meetingid": "m",
            "meeting_room_id_list": ["room"],
            "subject_visible": False,
            "extension": details,
        }
    ]
