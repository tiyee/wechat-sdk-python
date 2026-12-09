from io import BytesIO

import httpx
import pytest
from account_contracts import mock_account

from wechat_sdk_python.work import WorkBotClient, WorkClient
from wechat_sdk_python.work.api.ai_bot.topic import TopicAPI
from wechat_sdk_python.work.api.media.get import GetAPI
from wechat_sdk_python.work.api.media.media import MediaAPI
from wechat_sdk_python.work.api.mini_app_pay import MiniAppPayAPI
from wechat_sdk_python.work.exceptions import WorkAPIError, WorkSystemError
from wechat_sdk_python.work.models.media.media import MediaDownload


@pytest.mark.parametrize(
    ("kind", "container"),
    [
        ("image", "mixed"),
        ("image", "merged_msg"),
        ("file", "merged_msg"),
        ("video", "merged_msg"),
    ],
)
def test_chat_record_checks_nested_attachment_urls_and_preserves_message_text(
    kind, container
):
    trusted = "https://wework.qpic.cn/wwpic/file"
    external = "https://example.org/article"

    def reply(url):
        messages = [
            {"msgtype": "text", "text": {"content": external}},
            {"msgtype": kind, kind: {"url": url}},
        ]
        return {
            "errcode": 0,
            "msgtype": "merged_msg",
            "merged_msg": {
                "msg_item": [{"msgtype": container, container: {"msg_item": messages}}]
            },
        }

    replies = iter((reply(external), reply(trusted)))

    def handler(req):
        if req.url.path.endswith("/get_token"):
            return httpx.Response(200, json={"access_token": "bot"})
        return httpx.Response(200, json=next(replies))

    with httpx.Client(transport=httpx.MockTransport(handler)) as http:
        bot = WorkBotClient(bot_id="bot", secret_id="secret", http_client=http)
        fields = {"topic_id": "t", "post_id": "p", "chat_record_id": "r"}
        topic = TopicAPI(bot)
        with pytest.raises(WorkSystemError, match="download URL"):
            topic.get_chat_record(**fields)
        result = topic.get_chat_record(**fields)
        assert result.merged_msg == reply(trusted)["merged_msg"]


@pytest.mark.parametrize("entry", ["temporary", "jssdk"])
def test_media_preserves_json_attachments_but_checks_wecom_error_responses(entry):
    content = b'{"errcode":40007,"errmsg":"business data"}'
    replies = iter(
        [
            httpx.Response(
                200,
                headers={"Content-Disposition": 'attachment; filename="log.json"'},
                content=content,
            ),
            httpx.Response(
                200,
                headers={"Content-Type": "application/octet-stream"},
                content=content,
            ),
            httpx.Response(
                403, headers={"Content-Disposition": "attachment"}, content=content
            ),
        ]
    )
    with mock_account(WorkClient, lambda _: next(replies)) as c:
        method = GetAPI(c).jssdk if entry == "jssdk" else MediaAPI(c).get
        assert method(media_id="m") == content
        for _ in range(2):
            with pytest.raises(WorkAPIError) as error:
                method(media_id="m")
            assert error.value.code == 40007


def test_download_range_exposes_status_and_headers_on_request():
    content = b'{"errcode":1234}'

    def handler(req):
        assert req.headers["range"] == "bytes=16-31"
        return httpx.Response(
            206, headers={"Content-Range": "bytes 16-31/32"}, content=content
        )

    with mock_account(WorkClient, handler) as c:
        assert MediaAPI(c).get(media_id="m", byte_range="bytes=16-31") == content
        part = MediaAPI(c).get(
            media_id="m", byte_range="bytes=16-31", with_metadata=True
        )
        assert isinstance(part, MediaDownload)
        assert (part.status_code, part.headers["content-range"], part.content) == (
            206,
            "bytes 16-31/32",
            content,
        )


class NonSeekableImage(BytesIO):
    def seekable(self):
        return False

    def seek(self, *args):
        raise OSError("cannot seek")


@pytest.mark.parametrize(
    ("media", "filename", "mime", "content"),
    [
        (
            b"\x89PNG\r\n\x1a\nimage",
            "upload.png",
            "image/png",
            b"\x89PNG\r\n\x1a\nimage",
        ),
        (
            BytesIO(b"\xff\xd8\xffimage"),
            "upload.jpg",
            "image/jpeg",
            b"\xff\xd8\xffimage",
        ),
        (NonSeekableImage(b"BMimage"), "upload.bmp", "image/bmp", b"BMimage"),
        (
            ("proof.JPEG", b"\xff\xd8\xffimage", "image/jpeg"),
            "proof.JPEG",
            "image/jpeg",
            b"\xff\xd8\xffimage",
        ),
    ],
)
def test_payment_image_sets_supported_filename_without_losing_file_bytes(
    media, filename, mime, content
):
    def handler(req):
        assert (
            f'filename="{filename}"; filelength={len(content)}'.encode() in req.content
        )
        assert f"Content-Type: {mime}\r\n\r\n".encode() + content in req.content
        return httpx.Response(200, json={"open_wx_pay_media_id": "image"})

    with mock_account(WorkClient, handler) as c:
        assert (
            MiniAppPayAPI(c).upload_image(media=media).open_wx_pay_media_id == "image"
        )


@pytest.mark.parametrize("media", [b"GIF89a", ("invalid.gif", b"GIF89a")])
def test_payment_image_rejects_unsupported_formats_before_upload(media):
    with mock_account(
        WorkClient, lambda _: pytest.fail("unexpected HTTP request")
    ) as c:
        with pytest.raises(ValueError, match="BMP"):
            MiniAppPayAPI(c).upload_image(media=media)
