import base64
import hashlib
import time
from concurrent.futures import ThreadPoolExecutor
from xml.etree import ElementTree as ET

import pytest
from account_contracts import mock_account
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
from pydantic import ValidationError

from wechat_sdk_python.official_account import (
    OfficialAccountClient,
    events,
    messages,
    replies,
)

TS = "1714112445"
NONCE = "123"
KEY = bytes(range(32))
AES_KEY = base64.b64encode(KEY).decode().rstrip("=")
# Independent OpenSSL AES-256-CBC vector, wx-demo, random prefix bytes 0..15.
ENCRYPTED = (
    "8pAAtipJn9Cp85pq3S53gI1JHbblZuzdB+vmoc6npewLR23X3Wfq672d+JXu8iARJ"
    "X3xVhEB2iuba1TUDBf8oIsqX0OLpRCyBO6Ogc3e8ql+9G//qxtfD69+dj0RunbAO"
    "1QETjFmtE/ZJ1PnfqhikmanDnxExNPAokLsquSiIXVtUV4sGg04rmcj2prav4qG5mi"
    "3bIbxITxjjc95Oeczcm+4hRIzd42niiHnYs8/cW8YKeShnoR60eeWXY4HXHlFTiy3"
    "FWTSsLq4ynv7nc0g1kDaG7SIjVp6Kt9kpYLSM+s="
)
MSG_SIGNATURE = "a6060ca39bc24d5c4a1ffd2c6851c5626a78c1c5"


def sign(*fields):
    return hashlib.sha1("".join(sorted(("token", *fields))).encode()).hexdigest()


def client(*, app_id=None, **config):
    def unexpected_http(request):
        pytest.fail(
            f"Callback sent an HTTP request: {request.method} {request.url.path}"
        )

    return mock_account(
        OfficialAccountClient,
        unexpected_http,
        stored_token=None,
        app_id=app_id,
        secret_id=None,
        mch_id=None,
        callback_token="token",
        **config,
    )


@pytest.fixture(autouse=True)
def callback_clock(monkeypatch):
    # The independently signed encrypted fixture uses this fixed timestamp.
    monkeypatch.setattr(time, "time", lambda: int(TS))


@pytest.fixture(scope="module", name="callback")
def callback_fixture():
    with client() as account:
        yield account.callback


def packet(kind, fields, sender="alice", *, msg_id="9223372036854775807"):
    ident = "" if kind == "event" else f"<MsgId>{msg_id}</MsgId>"
    return (
        f"<xml><ToUserName>gh_demo</ToUserName><FromUserName>{sender}</FromUserName>"
        f"<CreateTime>{TS}</CreateTime><MsgType>{kind}</MsgType>{ident}{fields}</xml>"
    ).encode()


def receive(callback, kind="text", fields="<Content>你好</Content>", sender="alice"):
    return callback.receive(
        packet(kind, fields, sender),
        timestamp=TS,
        nonce=NONCE,
        signature=sign(TS, NONCE),
    )


@pytest.mark.parametrize("offset", [-300, 300])
def test_callback_timestamp_boundaries(callback, offset):
    timestamp = str(int(TS) + offset)
    query = dict(timestamp=timestamp, nonce=NONCE, signature=sign(timestamp, NONCE))
    assert callback.verify_url(**query, echostr="ok") == b"ok"


@pytest.mark.parametrize("timestamp", [str(int(TS) - 301), str(int(TS) + 301), "1.5"])
def test_plain_callback_rejects_invalid_timestamp(callback, timestamp):
    with pytest.raises(ValueError, match="timestamp"):
        callback.receive(
            packet("text", "<Content>hi</Content>"),
            timestamp=timestamp,
            nonce=NONCE,
            signature=sign(timestamp, NONCE),
        )


def test_encrypted_callback_uses_configured_window(monkeypatch):
    with client(
        app_id="wx-demo", encoding_aes_key=AES_KEY, callback_max_skew_seconds=5
    ) as account:
        monkeypatch.setattr(time, "time", lambda: int(TS) + 5)
        assert encrypted_request(account.callback).message.content == "你好"
        monkeypatch.setattr(time, "time", lambda: int(TS) + 6)
        with pytest.raises(ValueError, match="timestamp"):
            encrypted_request(account.callback)


def test_url_echo_and_passive_text(callback):
    query = dict(timestamp=TS, nonce=NONCE, signature=sign(TS, NONCE))
    assert callback.verify_url(**query, echo_str="001+&中文") == "001+&中文".encode()
    with pytest.raises(ValueError, match="signature"):
        callback.verify_url(**{**query, "signature": "bad"}, echo_str="123")
    incoming = receive(
        callback,
        fields="<Content><![CDATA[你好<&>]]></Content><MsgDataId>0008</MsgDataId><Idx>2</Idx>",
    )
    msg = incoming.message
    assert isinstance(msg, messages.TextMessage)
    assert (msg.content, msg.msg_id, msg.msg_data_id, msg.idx) == (
        "你好<&>",
        9223372036854775807,
        "0008",
        2,
    )
    content = f"收到：{msg.content}\r\n]]>"
    before = int(time.time())
    xml = ET.fromstring(callback.reply(incoming, replies.TextReply(content=content)))
    assert xml.findtext("ToUserName") == "alice"
    assert xml.findtext("FromUserName") == "gh_demo"
    assert before <= int(xml.findtext("CreateTime")) <= int(time.time())
    assert xml.findtext("Content") == content and xml.findtext("MsgType") == "text"
    assert callback.ack() == b"success"


@pytest.mark.parametrize(
    ("kind", "fields", "model"),
    [
        ("image", "<PicUrl>pic</PicUrl><MediaId>i</MediaId>", messages.ImageMessage),
        (
            "voice",
            "<MediaId>m</MediaId><Format>amr</Format><MediaId16K>h</MediaId16K><Recognition>你好</Recognition>",
            messages.VoiceMessage,
        ),
        (
            "video",
            "<MediaId>m</MediaId><ThumbMediaId>t</ThumbMediaId>",
            messages.VideoMessage,
        ),
        (
            "shortvideo",
            "<MediaId>m</MediaId><ThumbMediaId>t</ThumbMediaId>",
            messages.ShortVideoMessage,
        ),
        (
            "location",
            "<Location_X>22.5</Location_X><Location_Y>113.2</Location_Y><Scale>15</Scale><Label>广州</Label>",
            messages.LocationMessage,
        ),
        (
            "link",
            "<Title>t</Title><Description>d</Description><Url>https://example.org/</Url>",
            messages.LinkMessage,
        ),
        (
            "future",
            "<Repeated>one</Repeated><Repeated>two</Repeated>",
            messages.Message,
        ),
    ],
)
def test_messages(callback, kind, fields, model):
    msg = receive(callback, kind, fields).message
    assert type(msg) is model
    assert msg.msg_type == msg.MsgType == kind
    if kind == "future":
        assert msg.Repeated == ["one", "two"]


MENU_KEY = "<EventKey>menu</EventKey>"
SCAN = (
    MENU_KEY
    + "<ScanCodeInfo><ScanType>qrcode</ScanType><ScanResult>result</ScanResult></ScanCodeInfo>"
)
PIC = "<item><PicMd5Sum>abc</PicMd5Sum></item>"


def pictures(count):
    return (
        MENU_KEY
        + f"<SendPicsInfo><Count>{count}</Count><PicList>{PIC * count}</PicList></SendPicsInfo>"
    )


@pytest.mark.parametrize(
    ("event", "fields", "model"),
    [
        ("subscribe", "", events.SubscribeEvent),
        ("unsubscribe", "", events.UnsubscribeEvent),
        (
            "subscribe",
            "<EventKey>qrscene_001</EventKey><Ticket>t</Ticket>",
            events.ScanSubscribeEvent,
        ),
        ("SCAN", "<EventKey>001</EventKey><Ticket>t</Ticket>", events.ScanEvent),
        (
            "LOCATION",
            "<Latitude>1</Latitude><Longitude>2</Longitude><Precision>0.1</Precision>",
            events.LocationEvent,
        ),
        ("CLICK", MENU_KEY, events.MenuEvent),
        ("VIEW", MENU_KEY, events.MenuEvent),
        ("view_miniprogram", MENU_KEY + "<MenuId>001</MenuId>", events.MenuEvent),
        ("scancode_push", SCAN, events.MenuScanEvent),
        ("scancode_waitmsg", SCAN, events.MenuScanEvent),
        ("pic_sysphoto", pictures(1), events.MenuPictureEvent),
        ("pic_photo_or_album", pictures(2), events.MenuPictureEvent),
        ("pic_weixin", pictures(2), events.MenuPictureEvent),
        (
            "location_select",
            MENU_KEY
            + "<SendLocationInfo><Location_X>23.1</Location_X><Location_Y>113</Location_Y><Scale>16</Scale><Label>广州</Label><Poiname/></SendLocationInfo>",
            events.MenuLocationEvent,
        ),
        ("future_event", "<Nested><x>123</x></Nested>", events.EventMessage),
    ],
)
def test_events(callback, event, fields, model):
    msg = receive(callback, "event", f"<Event>{event}</Event>" + fields).message
    assert type(msg) is model
    assert msg.event == event and msg.msg_type == "event"
    if isinstance(msg, events.MenuPictureEvent):
        pics = msg.send_pics_info
        assert [item.pic_md5_sum for item in pics.pic_list.item] == ["abc"] * pics.count
    elif isinstance(msg, events.ScanSubscribeEvent):
        assert msg.scene == "001" and msg.event_key == "qrscene_001"
    elif isinstance(msg, events.MenuLocationEvent):
        assert msg.send_location_info.location_x == 23.1
    elif isinstance(msg, events.MenuScanEvent):
        assert msg.scan_code_info.scan_result == "result"
    elif event == "future_event":
        assert msg.Nested == {"x": "123"}


@pytest.mark.parametrize(
    ("reply", "msg_type", "fields"),
    [
        (replies.ImageReply(media_id="image"), "image", {"Image/MediaId": "image"}),
        (replies.VoiceReply(MediaId="voice"), "voice", {"Voice/MediaId": "voice"}),
        (
            replies.VideoReply(media_id="v", title="t"),
            "video",
            {"Video/MediaId": "v", "Video/Title": "t", "Video/Description": None},
        ),
        (
            replies.MusicReply(thumb_media_id="m", music_url="a", hq_music_url="b"),
            "music",
            {"Music/ThumbMediaId": "m", "Music/MusicUrl": "a", "Music/HQMusicUrl": "b"},
        ),
        (
            replies.CustomerServiceReply(),
            "transfer_customer_service",
            {"TransInfo": None},
        ),
        (
            replies.CustomerServiceReply(kf_account="test@demo"),
            "transfer_customer_service",
            {"TransInfo/KfAccount": "test@demo"},
        ),
        (replies.AIReply(), "transfer_biz_ai_ivr", {}),
    ],
)
def test_reply_shapes(callback, reply, msg_type, fields):
    root = ET.fromstring(callback.reply(receive(callback), reply))
    assert root.findtext("MsgType") == msg_type
    assert {name: root.findtext(name) for name in fields} == fields


def test_news_limits_and_transfers(callback):
    article = replies.Article(
        title="标题", description="说明", pic_url="pic", url="url"
    )
    incoming = receive(callback)
    event = receive(callback, "event", "<Event>subscribe</Event>")
    for count, request in [(1, incoming), (8, event)]:
        root = ET.fromstring(
            callback.reply(request, replies.NewsReply(articles=[article] * count))
        )
        assert root.findtext("MsgType") == "news"
        assert root.findtext("ArticleCount") == str(count)
        assert [item.findtext("Title") for item in root.findall("Articles/item")] == [
            "标题"
        ] * count
    for count in (0, 9):
        with pytest.raises(ValidationError):
            replies.NewsReply(articles=[article] * count)
    with pytest.raises(ValueError, match="one news article"):
        callback.reply(incoming, replies.NewsReply(articles=[article, article]))
    for transfer in (replies.CustomerServiceReply(), replies.AIReply()):
        with pytest.raises(ValueError, match="user messages"):
            callback.reply(event, transfer)
    with pytest.raises(ValueError, match="XML text"):
        callback.reply(incoming, replies.TextReply(content="a\x00b"))


@pytest.mark.parametrize(
    "body",
    [
        b"<xml>",
        b"{}",
        b"<other/>",
        b"<!DOCTYPE xml><xml/>",
        b"<xml><MsgType>text</MsgType><Content>hello</Content></xml>",
        packet("event", ""),
        packet("text", "<Content>a</Content><Content>b</Content>"),
        packet("text", "<Content>x</Content>").replace(
            b"<FromUserName>alice</FromUserName>", b""
        ),
        packet("text", "<Content>x</Content><Encrypt>unexpected</Encrypt>"),
        packet("text", "<Content>x</Content>", msg_id="abc"),
    ],
)
def test_malformed_incoming(callback, body):
    with pytest.raises(ValueError):
        callback.receive(body, timestamp=TS, nonce=NONCE, signature=sign(TS, NONCE))


@pytest.mark.parametrize(
    "options",
    [
        {"callback_mode": "plain", "encoding_aes_key": AES_KEY},
        {"callback_mode": "other"},
        {"callback_max_skew_seconds": -1},
        {"callback_mode": "secure", "app_id": "wx-demo"},
        {"callback_mode": "compatible", "encoding_aes_key": AES_KEY},
        {"encoding_aes_key": "!", "app_id": "wx-demo"},
        {"encoding_aes_key": "!" * 43, "app_id": "wx-demo"},
    ],
)
def test_invalid_config(options):
    with pytest.raises(ValueError), client(**options):
        pass


def test_callback_is_opt_in():
    with OfficialAccountClient() as account:
        assert account.callback is None
    with pytest.raises(ValueError, match="callback_token"):
        OfficialAccountClient(encoding_aes_key=AES_KEY)


def test_plain_rejects_invalid_signature_and_ciphertext(callback):
    with pytest.raises(ValueError, match="signature"):
        callback.receive(b"<xml/>", timestamp=TS, nonce=NONCE, signature="wrong")
    with pytest.raises(ValueError, match="plaintext"):
        callback.receive(
            b"<xml/>",
            timestamp=TS,
            nonce=NONCE,
            signature=sign(TS, NONCE),
            encrypt_type="aes",
        )


def encrypted_request(
    callback, *, encrypted=ENCRYPTED, signature=MSG_SIGNATURE, clear=b"", nonce=NONCE
):
    envelope = (
        b"<xml>" + clear + b"<Encrypt>" + encrypted.encode() + b"</Encrypt></xml>"
    )
    return callback.receive(
        envelope, timestamp=TS, nonce=nonce, msg_signature=signature, encrypt_type="aes"
    )


def open_reply(body, nonce):
    root = ET.fromstring(body)
    assert {node.tag for node in root} == {
        "TimeStamp",
        "Nonce",
        "Encrypt",
        "MsgSignature",
    }
    assert root.findtext("Nonce") == nonce
    encrypted = root.findtext("Encrypt")
    assert root.findtext("MsgSignature") == sign(
        root.findtext("TimeStamp"), nonce, encrypted
    )
    decryptor = Cipher(algorithms.AES(KEY), modes.CBC(KEY[:16])).decryptor()
    padded = decryptor.update(base64.b64decode(encrypted)) + decryptor.finalize()
    pad = padded[-1]
    assert 1 <= pad <= 32 and padded[-pad:] == bytes([pad]) * pad
    plain = padded[:-pad]
    end = 20 + int.from_bytes(plain[16:20], "big")
    assert plain[end:] == b"wx-demo"
    return ET.fromstring(plain[20:end])


@pytest.mark.parametrize("mode", ["compatible", "secure", None])
def test_independent_encrypted_roundtrip(mode):
    with client(
        callback_mode=mode, app_id="wx-demo", encoding_aes_key=AES_KEY
    ) as account:
        cb = account.callback
        assert (
            cb.verify_url(
                signature=sign(TS, NONCE), timestamp=TS, nonce=NONCE, echo_str="007"
            )
            == b"007"
        )
        clear = (
            b"<FromUserName>wrong</FromUserName><Content>ignore</Content>"
            if mode == "compatible"
            else b""
        )
        incoming = encrypted_request(cb, clear=clear)
        assert incoming.message.content == "你好"
        body = cb.reply(incoming, replies.TextReply(content="收到：你好"))
        result = open_reply(body, NONCE)
        assert (
            result.findtext("ToUserName"),
            result.findtext("FromUserName"),
            result.findtext("Content"),
        ) == ("alice", "gh_demo", "收到：你好")
        assert cb.reply(incoming, replies.TextReply(content="收到：你好")) != body
        assert cb.ack() == b"success"
        with pytest.raises(ValueError, match="signature"):
            encrypted_request(cb, signature=sign(TS, NONCE), clear=clear)
        damaged = ENCRYPTED[:-12] + "AA=="
        with pytest.raises(ValueError):
            encrypted_request(cb, encrypted=damaged, signature=sign(TS, NONCE, damaged))
        with pytest.raises(ValueError, match="Encrypt"):
            receive(cb)
    with client(app_id="wrong", encoding_aes_key=AES_KEY) as other:
        with pytest.raises(ValueError, match="recipient"):
            encrypted_request(other.callback)
        with pytest.raises(ValueError, match="client"):
            other.callback.reply(incoming, replies.TextReply(content="hi"))


def test_concurrent_requests_keep_sender_and_nonce(callback):
    with ThreadPoolExecutor(max_workers=2) as pool:
        pending = list(
            pool.map(lambda user: receive(callback, sender=user), ["alice", "bob"])
        )
        targets = pool.map(
            lambda inc: ET.fromstring(
                callback.reply(inc, replies.TextReply(content="你好"))
            ).findtext("ToUserName"),
            reversed(pending),
        )
        assert list(targets) == ["bob", "alice"]
    with client(app_id="wx-demo", encoding_aes_key=AES_KEY) as account:
        cb = account.callback
        requests = [
            encrypted_request(cb, nonce=nonce, signature=sign(TS, nonce, ENCRYPTED))
            for nonce in ("first", "second")
        ]
        for inc, nonce in zip(requests, ("first", "second")):
            assert (
                open_reply(
                    cb.reply(inc, replies.TextReply(content=nonce)), nonce
                ).findtext("Content")
                == nonce
            )
