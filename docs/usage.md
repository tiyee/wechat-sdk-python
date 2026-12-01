# SDK 使用指南

## 小程序

### 虚拟支付与账务签名

虚拟支付使用客户端的 `app_key`，B2B 账务使用 `b2b_app_key`。接口需要用户态签名时，传入该用户的 `session_key`。

### 即时配送

调用即时配送接口时，在客户端用 `delivery_secrets` 按 `shopid` 配置对应的配送密钥。

### 小程序事件回调

接收小程序事件时，在客户端配置消息推送的 `callback_token`。将原始请求体以及 URL 中的时间戳、随机串和签名交给 `client.callback.receive`，处理后用 `client.callback.reply` 应答。安全模式还需配置 `encoding_aes_key`。[小程序调用与回调示例](../examples/miniapp.py)

## 公众号

### 接收用户消息与被动回复

首次接入时，可跟随完整示例配置后台、挂载 HTTP 路由，再用手机验证文本回声。[公众号消息回调接入与联调](official-account-callback.md)

在微信开发者平台为公众号或服务号配置消息推送 URL 和 Token。将 Web 框架的 GET 和 POST 路由绑定到同一 URL。客户端可随应用进程复用。仅处理回调时，明文模式只需要 Token，兼容和安全模式还需要该账号的 AppID 与 EncodingAESKey。[微信接入指南](https://developers.weixin.qq.com/doc/service/guide/dev/push/)

```python
from os import environ

from wechat_sdk.official_account import OfficialAccountClient
from wechat_sdk.official_account.messages import TextMessage
from wechat_sdk.official_account.replies import TextReply

client = OfficialAccountClient(
    callback_token=environ["WECHAT_CALLBACK_TOKEN"],
    app_id=environ["WECHAT_APP_ID"],
    encoding_aes_key=environ["WECHAT_ENCODING_AES_KEY"],
    callback_mode="secure",
)
callback = client.callback


def handle_get(query):
    return callback.verify_url(
        timestamp=query["timestamp"],
        nonce=query["nonce"],
        signature=query["signature"],
        echostr=query["echostr"],
    )


def handle_post(query, raw_body):
    incoming = callback.receive(
        raw_body,
        timestamp=query["timestamp"],
        nonce=query["nonce"],
        signature=query.get("signature", ""),
        msg_signature=query.get("msg_signature", ""),
        encrypt_type=query.get("encrypt_type"),
    )
    if isinstance(incoming.message, TextMessage):
        return callback.reply(
            incoming, TextReply(Content="收到：" + incoming.message.Content)
        )
    return callback.ack()
```

GET 成功时以 HTTP 200 原样写回返回的字节。POST 传入原始请求体，将 `reply` 产生的字节作为 `application/xml` 响应，将 `ack()` 产生的 `b"success"` 作为纯文本响应。Web 路由应将缺少必填查询参数（示例中的 `KeyError`）及验签、解密或格式错误（`ValueError`）映射为 4xx。客户端在应用关闭时调用 `close()`。这条链路只处理本次 HTTP 响应，无需 `secret_id` 或 `access_token`。

| 平台配置 | `callback_mode` | SDK 的收发行为 |
| --- | --- | --- |
| 明文 | `"plain"` | 校验 `signature`，收发明文 XML。仅配置 Token 时默认采用此模式。 |
| 兼容 | `"compatible"` | 校验 `Encrypt` 对应的 `msg_signature`，读取解密内容，返回加密回复。 |
| 安全 | `"secure"` | 校验签名、解密并核对 AppID，返回加密回复。配置 EncodingAESKey 时默认采用此模式。 |

三种模式均可直接返回 `callback.ack()`。兼容模式下，仅解密后的字段进入业务处理。密文无效时回调失败。[消息加解密](https://developers.weixin.qq.com/doc/service/guide/dev/push/encryption.html)

`incoming.message` 使用微信字段名。普通消息通过 `official_account.messages` 下的文本、图片、语音、视频、小视频、地理位置和链接类型分派。事件类型位于 `official_account.events`。扫码关注属于 `ScanSubscribeEvent`（也是 `SubscribeEvent`），通过 `.scene` 取得去掉 `qrscene_` 前缀的值。已关注用户扫码属于 `ScanEvent`，场景值在 `EventKey`。菜单图片通过 `SendPicsInfo.PicList.item` 读取，一张图也返回列表。未知事件可读取 `EventMessage.Event`，通过 `model_dump(exclude_unset=True)` 取得推送字段。[普通消息](https://developers.weixin.qq.com/doc/service/guide/product/message/Receiving_standard_messages.html) · [事件推送](https://developers.weixin.qq.com/doc/service/guide/product/message/Receiving_event_pushes.html) · [菜单事件](https://developers.weixin.qq.com/doc/service/guide/product/menu/Custom_Menu_Push_Events.html)

从 `wechat_sdk.official_account.replies` 导入回复类型，构造后传给 `callback.reply(incoming, reply)`。

| 回复内容 | 构造示例 |
| --- | --- |
| 文本 | `TextReply(Content="你好")` |
| 图片、语音 | `ImageReply(MediaId="素材ID")`、`VoiceReply(MediaId="素材ID")` |
| 视频、音乐 | `VideoReply(MediaId="素材ID", Title="介绍")`、`MusicReply(ThumbMediaId="封面ID", MusicUrl="音乐链接")` |
| 图文 | `NewsReply(Articles=[Article(Title="标题", Description="摘要", PicUrl="封面链接", Url="文章链接")])` |
| 人工客服 | `CustomerServiceReply()` 自动分配，或通过 `KfAccount` 指定客服。 |
| 平台 AI | `AIReply()`。账号须按平台要求开通 AI 回复并完成文章学习。 |

图文数量由 SDK 按来信场景校验并填写。客服和 AI 转接适用于用户发来的消息。订阅号与服务号能否使用某项平台能力，以当前账号权限为准。[被动回复](https://developers.weixin.qq.com/doc/service/guide/product/message/Passive_user_reply_message.html) · [转发客服](https://developers.weixin.qq.com/doc/service/guide/product/kf/forwarding.html)

微信在 5 秒内未收到响应会重试。文本回声及欢迎语可以在每次投递时重新构造。涉及业务写入或耗时任务时，先以账号和 `MsgId` 作为去重键持久化，再返回 `success`。缺少 `MsgId` 的事件可组合发送者、创建时间、事件类型及事件键，有业务单号时优先加入业务单号。多个实例应使用共享存储的唯一约束。

运行 `python examples/official_account_callback.py` 可离线验证接入、文本回声、关注欢迎语和重复取消关注只入队一次。示例为离线回放使用内存 SQLite，实际部署应使用持久化数据库并为请求分配连接。[可运行的回调示例](../examples/official_account_callback.py)
