import json
from functools import partial
from io import BytesIO
from pathlib import Path

import httpx
import pytest
from account_contracts import PNG, bind_route, check_route, mock_account, parts

from wechat_sdk_python import WeChatAPIError, WeChatTransportError
from wechat_sdk_python.official_account import OfficialAccountClient
from wechat_sdk_python.official_account.api.base import BaseAPI
from wechat_sdk_python.official_account.api.customer.servicer_manage import (
    ServicerManageAPI,
)
from wechat_sdk_python.official_account.api.draft_box.draft_manage import DraftManageAPI
from wechat_sdk_python.official_account.api.material.permanent import PermanentAPI
from wechat_sdk_python.official_account.api.notify.message import MessageAPI
from wechat_sdk_python.official_account.api.open_poc.ai import AIAPI
from wechat_sdk_python.official_account.api.open_poc.image import ImageAPI
from wechat_sdk_python.official_account.api.open_poc.ocr import OCRAPI
from wechat_sdk_python.official_account.api.public import PublicAPI
from wechat_sdk_python.official_account.api.user_manage.user_info import UserInfoAPI

ROUTES = [
    line.split("\t")
    for line in (Path(__file__).parent / "fixtures/subscription_routes.txt")
    .read_text()
    .splitlines()
    if line and not line.startswith("#")
]


mock_client = partial(mock_account, OfficialAccountClient)


def test_index_coverage():
    assert len({row[0] for row in ROUTES}) == 135
    assert len({row[0].rsplit(".", 1)[0] for row in ROUTES}) == 28


@pytest.mark.parametrize(
    "entry,verb,path,query,payload,document", ROUTES, ids=[row[0] for row in ROUTES]
)
def test_documented_route(entry, verb, path, query, payload, document):
    check_route(
        OfficialAccountClient,
        "subscription",
        entry,
        verb,
        path,
        query,
        payload,
        {"access_token": "issued", "expires_in": 7200}
        if entry in {"base.get_access_token", "base.get_stable_access_token"}
        else {"ip_list": []}
        if entry in {"base.get_callback_ip", "base.get_api_domain_ip"}
        else {"errcode": "0"},
        document,
    )


def test_token_requests_and_account_injection():
    requests = []

    def handler(request):
        requests.append(request)
        return httpx.Response(200, json={"access_token": "new", "expires_in": 7200})

    with mock_client(handler) as client:
        BaseAPI(client).get_access_token()
        BaseAPI(client).get_stable_access_token(force_refresh=False)
        BaseAPI(client).get_stable_access_token(force_refresh=True)
        UserInfoAPI(client).get_fans(next_openid="cursor")
        UserInfoAPI(client).get_fans()
    credentials = {
        "appid": "app",
        "secret": "secret",
        "grant_type": "client_credential",
    }
    assert dict(requests[0].url.params) == credentials
    for request, force in zip(requests[1:3], [False, True]):
        assert not request.url.query
        assert json.loads(request.content) == {**credentials, "force_refresh": force}
    assert dict(requests[3].url.params) == {
        "next_openid": "cursor",
        "access_token": "stored",
    }
    assert dict(requests[4].url.params) == {"access_token": "stored"}


@pytest.mark.parametrize(
    "entry", ["notify.message.upload_image", "material.permanent.upload_image"]
)
def test_article_image(entry, tmp_path):
    file = tmp_path / "cover.png"
    file.write_bytes(PNG)

    def handler(request):
        assert request.url.params["access_token"] == "stored"
        media = parts(request)["media"]
        assert media.get_content_type() == "image/png"
        assert media.get_payload(decode=True) == PNG
        return httpx.Response(200, json={"url": "https://example.org/cover"})

    with mock_client(handler) as client:
        upload = bind_route(client, entry)
        with file.open("rb") as stream:
            for source in [file, stream]:
                assert upload(source).url.endswith("/cover")
            assert not stream.closed
        for data in [b"not an image", PNG.ljust(1024 * 1024, b"0")]:
            with pytest.raises(ValueError):
                upload(BytesIO(data))


def test_upload_cleanup_on_failure(tmp_path, monkeypatch):
    from wechat_sdk_python.core import request as request_module

    file = tmp_path / "cover.png"
    file.write_bytes(PNG)
    opened = []

    def tracked_open(*args):
        stream = open(*args)
        opened.append(stream)
        return stream

    monkeypatch.setattr(request_module, "open", tracked_open, raising=False)
    with mock_client(lambda request: httpx.Response(503), max_retries=1) as client:
        with pytest.raises(WeChatTransportError):
            MessageAPI(client).upload_image(file)
        assert len(opened) == 1 and opened[0].closed
        with file.open("rb") as stream:
            with pytest.raises(WeChatTransportError):
                MessageAPI(client).upload_image(stream)
            assert not stream.closed


def test_media_fields_and_string_success_code():
    requests = []

    def handler(request):
        requests.append(request)
        return httpx.Response(200, json={"errcode": "0", "errmsg": "ok"})

    with mock_client(handler) as client:
        desc = {"title": "标题", "introduction": "说明"}
        PermanentAPI(client).add_material("video", BytesIO(b"video"), description=desc)
        ServicerManageAPI(client).upload_kf_head_img("user@account", BytesIO(PNG))
        response = AIAPI(client).add_voice_to_reco_for_text(
            "mp3", "audio-id", BytesIO(b"audio")
        )
        assert response.model_dump(exclude_unset=True) == {
            "errcode": "0",
            "errmsg": "ok",
        }
        assert OCRAPI(client).bank_card_ocr(img=BytesIO(PNG)).model_dump(
            exclude_unset=True
        ) == response.model_dump(exclude_unset=True)
        ImageAPI(client).img_ai_crop(
            img_url="https://example.org/test.png", ratios="1,2.35"
        )
    video = parts(requests[0])
    assert requests[0].url.params["type"] == "video"
    assert video["media"].get_payload(decode=True) == b"video"
    assert json.loads(video["description"].get_payload(decode=True)) == desc
    assert requests[1].url.params["kf_account"] == "user@account"
    assert parts(requests[1])["media"].get_payload(decode=True) == PNG
    assert dict(requests[2].url.params) == {
        "format": "mp3",
        "voice_id": "audio-id",
        "lang": "zh_CN",
        "access_token": "stored",
    }
    assert parts(requests[2])["media"].get_payload(decode=True) == b"audio"
    assert parts(requests[3])["img"].get_payload(decode=True) == PNG
    assert requests[4].url.params["img_url"] == "https://example.org/test.png"
    assert parts(requests[4])["ratios"].get_payload(decode=True) == b"1,2.35"


@pytest.mark.parametrize(
    "entry",
    [
        "material.temporary.get_media",
        "material.temporary.get_hd_voice",
        "material.permanent.get_material",
    ],
)
def test_media_downloads(entry):
    binary = b"\xff\x00raw"
    metadata = (
        {"down_url": "https://mpvideo.qpic.cn/video"}
        if entry.endswith("get_material")
        else {"video_url": "https://mpvideo.qpic.cn/video"}
    )
    responses = iter(
        [
            httpx.Response(
                200,
                content=binary,
                headers={"content-type": "application/octet-stream"},
            ),
            httpx.Response(200, text=json.dumps(metadata)),
            httpx.Response(
                200,
                content=b'{"errcode":"40007"}',
                headers={"content-type": "application/octet-stream"},
            ),
            httpx.Response(
                200, content=b"invalid", headers={"content-type": "application/json"}
            ),
        ]
    )
    with mock_client(lambda request: next(responses)) as client:
        download = bind_route(client, entry)
        assert download("id") == binary
        assert download("id").model_dump(exclude_unset=True) == metadata
        with pytest.raises(WeChatAPIError) as err:
            download("id")
        assert err.value.code == 40007
        with pytest.raises(WeChatTransportError):
            download("id")


def test_create_draft_and_check_publication():
    articles = [
        {
            "article_type": "news",
            "title": "公告",
            "content": "<p>正文</p>",
            "thumb_media_id": "cover",
        }
    ]
    expected = iter(
        [
            ("/cgi-bin/material/add_material", None, {"media_id": "cover"}),
            (
                "/cgi-bin/draft/add",
                {
                    "articles": [
                        dict(articles[0], need_open_comment=0, only_fans_can_comment=0)
                    ]
                },
                {"media_id": "draft"},
            ),
            (
                "/cgi-bin/freepublish/submit",
                {"media_id": "draft"},
                {"publish_id": "job"},
            ),
            (
                "/cgi-bin/freepublish/get",
                {"publish_id": "job"},
                {"publish_status": 0, "article_id": "article"},
            ),
        ]
    )

    def handler(request):
        path, body, result = next(expected)
        assert request.url.path == path
        if path == "/cgi-bin/material/add_material":
            assert request.url.params["type"] == "image"
            assert parts(request)["media"].get_payload(decode=True) == PNG
        else:
            assert json.loads(request.content) == body
        return httpx.Response(200, json=result)

    with mock_client(handler) as client:
        cover = PermanentAPI(client).add_material("image", BytesIO(PNG))
        draft = DraftManageAPI(client).draft_add(
            [dict(articles[0], thumb_media_id=cover.media_id)]
        )
        job = PublicAPI(client).free_publish_submit(draft.media_id)
        assert (
            PublicAPI(client).free_publish_get(job.publish_id).article_id == "article"
        )


@pytest.mark.parametrize(
    "entry,body",
    [
        (
            "custom_menu.create_custom_menu",
            {"button": [{"type": "click", "name": "帮助", "key": "HELP"}]},
        ),
        ("user_manage.tag.batch_tagging", {"openid_list": ["user"], "tagid": 42}),
        (
            "customer.message.send_custom_message",
            {"touser": "user", "msgtype": "text", "text": {"content": "你好"}},
        ),
        (
            "customer.message.get_msg_list",
            {"starttime": 1, "endtime": 2, "msgid": 1, "number": 10},
        ),
        (
            "we_data.api.get_interface_summary_hour",
            {"begin_date": "2026-11-20", "end_date": "2026-11-20"},
        ),
        (
            "draft_box.draft_manage.draft_batch_get",
            {"offset": 0, "count": 5, "no_content": 0},
        ),
    ],
)
def test_json_contracts(entry, body):
    def handler(request):
        assert request.headers["Content-Type"] == "application/json"
        assert json.loads(request.content) == body
        return httpx.Response(200, json={})

    with mock_client(handler) as client:
        bind_route(client, entry)(**body)


@pytest.mark.parametrize(
    "entry,body",
    [
        (
            "notify.message.send_all",
            {
                "filter": {"is_to_all": True},
                "msgtype": "text",
                "text": {"content": "公告"},
            },
        ),
        ("public.free_publish_submit", {"media_id": "draft"}),
    ],
)
def test_message_and_publish_are_submitted_once(entry, body):
    calls = []

    def handler(request):
        calls.append(json.loads(request.content))
        return httpx.Response(503)

    with mock_client(handler, max_retries=2) as client:
        with pytest.raises(WeChatTransportError):
            bind_route(client, entry)(**body)
    assert calls == [body]


@pytest.mark.parametrize(
    "entry,field",
    [
        ("material.temporary.get_media", "video_url"),
        ("material.permanent.get_material", "down_url"),
    ],
)
def test_material_download_rejects_untrusted_video_host(entry, field):
    with mock_client(
        lambda _: httpx.Response(200, json={field: "https://example.invalid/file"})
    ) as client:
        with pytest.raises(WeChatTransportError, match="download URL"):
            bind_route(client, entry)("media-id")
