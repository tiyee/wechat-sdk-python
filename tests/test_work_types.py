import json
from inspect import signature
from operator import attrgetter
from typing import get_args, get_type_hints

import httpx
import pytest

from wechat_sdk.work import WorkClient


@pytest.mark.parametrize(
    ("method", "fields"),
    [
        ("message.update_template_card", {"template_card", "enable_id_trans"}),
        ("kf.send_msg_on_event", {"text", "msgmenu"}),
        ("kf.customer.upgrade_service", {"groupchat"}),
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
        (body_type,) = get_args(get_type_hints(attrgetter(method)(client))["fields"])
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
        model = get_type_hints(attrgetter(method)(client))["return"]
        parsed = model.model_validate(response)
        assert response.keys() <= model.model_fields.keys()
        assert parsed.model_dump(exclude_unset=True) == response


def test_mail_search_fuzzy_takes_a_numeric_flag():
    with WorkClient() as client:
        for method in (client.exmail.group.search, client.exmail.publicmail.search):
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
        call = attrgetter(method)(app)
        for keys in ({old: value}, {new: value}, {old: value, new: value}):
            call(**required, **keys)
        with pytest.raises(ValueError, match="must match"):
            call(**required, **{old: value, new: other})

    assert requests == [dict(required, **{new: value})] * 3
