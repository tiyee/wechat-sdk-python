# 公众号消息回调接入与联调

订阅号和服务号共用 `OfficialAccountClient.callback`。用户给账号发送“你好”时，微信会向配置的 URL 投递 XML。下面的路由会在这次 POST 的响应中回复“收到：你好”。同一个 URL 的 GET 路由负责首次接入验证。处理这两个请求只用回调凭据，无需获取 `access_token`。

## 配置微信后台与应用

在微信开发者平台打开「我的业务」，选择目标公众号或服务号，进入「消息与事件推送」。部署下文的路由后再提交配置。URL 填公网可达的完整地址，例如 `https://wx.example.com/wechat/callback`。微信支持 HTTP 80 或 HTTPS 443。保存时平台会立即向该地址发送 GET 请求。[公众号配置说明](https://developers.weixin.qq.com/doc/subscription/guide/dev/push/) · [服务号配置说明](https://developers.weixin.qq.com/doc/service/guide/dev/push/)

下表的环境变量供本文示例读取。其他应用可以直接向客户端传入对应的关键字参数。

| 平台值 | 示例环境变量 | SDK 参数与填写方式 |
| --- | --- | --- |
| Token | `WECHAT_CALLBACK_TOKEN` | `callback_token`。三种模式都要填写，与该账号后台的 Token 完全一致。 |
| 消息加解密方式 | `WECHAT_CALLBACK_MODE` | `callback_mode`。明文填 `plain`，兼容填 `compatible`，安全填 `secure`。 |
| AppID | `WECHAT_APP_ID` | `app_id`。兼容和安全模式用它校验密文的接收账号。 |
| EncodingAESKey | `WECHAT_ENCODING_AES_KEY` | `encoding_aes_key`。兼容和安全模式传入后台的 43 字符原值。明文模式省略此参数。 |

省略 `callback_mode` 时，只提供 Token 会启用明文模式，同时提供 AppID 和 EncodingAESKey 会启用安全模式。已有明文服务需要切换时，可以先在新路径部署加密路由，再在后台一起提交新 URL、密钥和兼容模式。用手机发送文本验证回复后，即可用同一套密钥切换到安全模式。两种加密模式下 SDK 都验签并读取密文，业务回复也会加密。[微信消息加解密说明](https://developers.weixin.qq.com/doc/service/guide/dev/push/encryption.html)

GET 接入验证和 POST 消息推送都检查签名中的 `timestamp`。默认接受服务器当前时间前后各 300 秒（含边界），可在构造 `OfficialAccountClient` 时用 `callback_max_skew_seconds` 指定允许偏差的秒数。重复投递由调用业务方按消息或事件标识去重。

## 用 Flask 挂载回调地址

在仓库根目录的 Python 虚拟环境中运行 `python -m pip install -e . Flask`，把下面的代码保存为 `app.py`。Flask 是这个示例的 Web 框架。使用其他框架时，同样传入解析一次的查询参数和原始请求体，并直接将 SDK 返回的字节写入响应。[Flask 路由说明](https://flask.palletsprojects.com/en/stable/quickstart/#http-methods)

```python
import atexit
from os import environ

from flask import Flask, Response, request

from wechat_sdk_python.official_account import OfficialAccountClient
from wechat_sdk_python.official_account.events import SubscribeEvent
from wechat_sdk_python.official_account.messages import TextMessage
from wechat_sdk_python.official_account.replies import TextReply

app = Flask(__name__)
client = OfficialAccountClient(
    callback_token=environ["WECHAT_CALLBACK_TOKEN"],
    app_id=environ.get("WECHAT_APP_ID"),
    encoding_aes_key=environ.get("WECHAT_ENCODING_AES_KEY"),
    callback_mode=environ.get("WECHAT_CALLBACK_MODE"),
)
atexit.register(client.close)
callback = client.callback


@app.get("/wechat/callback")
def verify():
    query = request.args
    try:
        body = callback.verify_url(
            timestamp=query["timestamp"],
            nonce=query["nonce"],
            signature=query["signature"],
            echo_str=query["echostr"],
        )
    except (KeyError, ValueError):
        return Response(status=400)
    return Response(body, mimetype="text/plain")


@app.post("/wechat/callback")
def receive():
    query = request.args
    try:
        incoming = callback.receive(
            request.get_data(),
            timestamp=query["timestamp"],
            nonce=query["nonce"],
            signature=query.get("signature", ""),
            msg_signature=query.get("msg_signature", ""),
            encrypt_type=query.get("encrypt_type"),
        )
    except (KeyError, ValueError):
        return Response(status=400)

    message = incoming.message
    if isinstance(message, TextMessage):
        reply = TextReply(content=f"收到：{message.content}")
    elif isinstance(message, SubscribeEvent):
        reply = TextReply(content="欢迎关注！")
    else:
        return Response(callback.ack(), mimetype="text/plain")
    return Response(callback.reply(incoming, reply), mimetype="application/xml")
```

应用进程可复用一个客户端。每次回复都把本次 `receive` 返回的 `incoming` 交给同一客户端的 `reply`，SDK 会填好收发方、时间戳和加密上下文。多账号应用可按路由选择对应账号的客户端。只需确认收悉时，三种模式都可以把 `ack()` 返回的 `b"success"` 作为纯文本响应。

## 验证路由

**本地验证。** 将下面代码保存为与 `app.py` 同目录的 `check_callback.py`。在明文配置下运行 `WECHAT_CALLBACK_TOKEN=demo WECHAT_CALLBACK_MODE=plain python check_callback.py`，并确保当前环境省略了 `WECHAT_ENCODING_AES_KEY`。测试通过 Flask 的测试客户端同时验证 URL 回显和文本回复，无需监听端口。

```python
import hashlib
import time
from os import environ
from xml.etree import ElementTree as ET

from app import app

timestamp, nonce = str(int(time.time())), "demo123"
token = environ["WECHAT_CALLBACK_TOKEN"]
signature = hashlib.sha1(
    "".join(sorted((token, timestamp, nonce))).encode()
).hexdigest()
query = {"timestamp": timestamp, "nonce": nonce, "signature": signature}
xml = (
    "<xml><ToUserName>gh_demo</ToUserName><FromUserName>alice</FromUserName>"
    f"<CreateTime>{timestamp}</CreateTime><MsgType>text</MsgType>"
    "<MsgId>123</MsgId><Content>你好</Content></xml>"
)

with app.test_client() as http:
    path = "/wechat/callback"
    echo = http.get(path, query_string={**query, "echostr": "001"})
    assert echo.status_code == 200 and echo.data == b"001"
    result = http.post(
        path, query_string=query, data=xml.encode(), content_type="application/xml"
    )
    assert result.status_code == 200 and result.mimetype == "application/xml"
    reply = ET.fromstring(result.data)
    assert reply.findtext("ToUserName") == "alice"
    assert reply.findtext("Content") == "收到：你好"
    print(reply.findtext("Content"))
```

**微信端联调。** 将应用部署到后台填写的 URL 并提交配置。保存成功说明 GET 验证通过。用手机向该账号发送“你好”，收到“收到：你好”即可确认 POST 投递和被动回复均已接通。兼容或安全模式下还可检查响应 XML 的顶层字段 `Encrypt`、`MsgSignature`、`TimeStamp` 和 `Nonce`。微信开发者工具也提供 URL 验证和请求构造。[微信推送调试工具](https://developers.weixin.qq.com/apiExplorer?type=messagePush)

## 按消息类型处理业务

从 `incoming.message` 读取消息模型的属性。下列常见场景需要根据消息或事件类型选择字段。

| 场景 | 分派条件 | 业务字段 |
| --- | --- | --- |
| 用户发文字或图片 | `TextMessage`、`ImageMessage` | 文本读 `content`，图片读 `media_id`、`pic_url`。普通消息的 `msg_id` 是 Python 整数。 |
| 扫码关注、已关注后扫码 | `ScanSubscribeEvent`、`ScanEvent` | 前者的 `scene` 已去掉 `qrscene_`，后者的场景值在 `event_key`。单独处理扫码欢迎语时，将 `ScanSubscribeEvent` 分支放在其父类 `SubscribeEvent` 前面。 |
| 用户发送位置、平台上报位置 | `LocationMessage`、`LocationEvent` | 前者读 `location_x`、`location_y`、`label`，后者读 `latitude`、`longitude`、`precision`。 |
| 菜单点击或菜单发图 | `MenuEvent`、`MenuPictureEvent` | 用 `event` 区分 `CLICK`、`VIEW` 等操作。菜单发图的 `send_pics_info.pic_list.item` 是列表，每项含 `pic_md5_sum`。 |
| 收到 SDK 尚未建模的事件 | `EventMessage` | 从 `event` 取得平台原始事件名，用 `model_dump(exclude_unset=True)` 读取附加字段。 |

普通消息类从 `wechat_sdk_python.official_account.messages` 导入，事件类从 `wechat_sdk_python.official_account.events` 导入。图片、语音、视频和音乐回复可以引用已上传的素材。图文回复的数量取决于来信场景，文本消息最多回复一篇图文。人工客服和平台 AI 可接收用户消息转接，AI 回复需要账号已开通并完成文章学习。[各类回复构造示例](usage.md#接收用户消息与被动回复) · [微信被动回复说明](https://developers.weixin.qq.com/doc/service/guide/product/message/Passive_user_reply_message.html)

## 常见问题

| 现象 | 核对方法 |
| --- | --- |
| 后台保存 URL 失败 | 从公网检查域名、端口和路径。检查 GET 是否得到 200，响应正文是否逐字节等于 `echostr`，包括前导零。代理应保留查询串，避免将回显包装成 JSON、登录页或跳转响应。 |
| 保存成功，发送消息却返回 400 | 检查代理是否转发 POST 的原始 XML 和查询串。GET 使用 `signature`，明文 POST 使用 `signature`，加密 POST 使用 `msg_signature`。加密时再核对 Token、AppID、43 字符 EncodingAESKey 和后台模式是否属于同一个账号。 |
| HTTP 200，手机没有显示回复 | 检查业务是否走到了 `ack()` 分支。要展示文本，需在该次 POST 内写回 `reply()` 的完整 XML 字节。可以用上面的本地回声用例先验证响应正文。 |
| 同一条推送触发了多次任务 | 微信等待响应的时间为 5 秒。耗时操作先持久化入队，提交成功后返回 `success`。普通消息以账号和 `MsgId` 去重。缺少 `MsgId` 的事件可组合发送者、创建时间、事件类型与事件键，有业务单号时一并使用。多个工作进程应共用存储的唯一约束。 |

在仓库根目录运行 `python examples/official_account_callback.py` 可回放关注、取消关注和重复入队场景。运行 `python -m pytest -q tests/test_official_account_callback.py` 可验证三种模式、无效签名和加密回复的解密结果。[可运行的回放示例](../examples/official_account_callback.py) · [回调协议测试](../tests/test_official_account_callback.py)
