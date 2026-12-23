# SDK 使用指南

## 选择客户端

| 微信业务 | 导入方式 |
| --- | --- |
| 小程序 | `from wechat_sdk_python.miniapp import MiniAppClient` |
| 公众号（订阅号、服务号） | `from wechat_sdk_python.official_account import OfficialAccountClient` |
| 微信小店 | `from wechat_sdk_python.store import StoreClient` |
| 视频号 | `from wechat_sdk_python.channels import ChannelsClient` |
| 企业微信 | `from wechat_sdk_python.work import WorkClient, WorkCustomizedClient, WorkThirdPartyClient, WorkProviderClient` |
| 微信支付 | `from wechat_sdk_python.pay import PayV2Client, PayV3Client` |
| x402 支付 | `from wechat_sdk_python.pay.aipay import X402Client` |

每个客户端对应一个调用账号。业务 API 从具体资源模块导入，构造时传入该账号的 Client。原来使用 `TransactionsAPI(client).jsapi.prepay(...)` 的调用方，需从 `wechat_sdk_python.pay.api.transactions.jsapi` 导入 `JsapiAPI`，调用 `JsapiAPI(client).prepay(...)`。异步资源从对应的 `aio_api` 模块导入。小程序、公众号、视频号和微信小店使用该账号的 `app_id` 和 `secret_id` 初始化。首次调用需要全局凭据的接口时，客户端自动获取并缓存 `access_token`，在临近到期时续取。需要读取当前凭据时，调用 `client.get_access_token()`。

调用 `client.invalidate_access_token()` 可立即清除该账号的全局凭据缓存。下一次需要凭据时，客户端按正常流程向微信获取 token。微信对 SDK 附加的 token 返回 `40001`、`40014` 或 `42001` 时，SDK 会作废与本次请求匹配的缓存，并将原始错误交给调用方，由业务决定是否重试。该操作只清理配置的 TokenStore，微信仍可能返回相同的有效 token。

通过 `token_store.set("access_token", token)` 注入外部凭据时，每个账号应使用独立的存储命名空间。仅依赖外部供证的应用需要在失效后写入新 token。跨进程共享自定义存储时，可实现 `discard_if_equal(key, value)` 原子比较并删除旧值，避免延迟到达的错误响应清除新凭据。仅实现 `get` 和 `set` 的存储也可使用，SDK 会比对当前值并写入空字符串表示失效。

旧版调用 `client.notify.template.send_template_message(...)` 的代码，需要从 `wechat_sdk_python.official_account.api.notify.template` 导入 `TemplateAPI`，再调用 `TemplateAPI(client).send_template_message(...)`。同一账号可以在多个 API 实例间复用连接池和凭据缓存。直接导入模型类的代码也需要使用新的大驼峰类名。接口文档首行保留微信官方英文名。企业微信应用消息使用 `to_user`、`msg_type` 等 Python 关键字，SDK 将它们序列化为 `touser`、`msgtype`。旧版关键字仍可使用。直接调用 `client.request()` 或传入嵌套字典时，使用微信协议字段名。

直接从 `api` 或 `models` 导入的代码也需要更新模块路径。例如，视频号直播看板使用 `from wechat_sdk_python.channels.api.live_dashboard import LiveDashboardAPI`，小店会员模型使用 `from wechat_sdk_python.store.models.shop.wxa_member.shop import V3GetWxaInfoResponse`。

## 企业微信

先按凭据来源选择 Client，再调用与请求地址对应的方法。比如 `/cgi-bin/user/get` 对应 `UserAPI(client).get(user_id=...)`，`/cgi-bin/kf/account/list` 对应 `AccountAPI(client).list(...)`。路径直接位于 `/cgi-bin/` 下时使用 `CgiBinAPI(client)`。路径末段是 Python 关键字时追加下划线，如 `AccountAPI(client).del_()`。普通临时素材使用 `MediaAPI(client).get(media_id=...)` 下载。高清语音素材从 `wechat_sdk_python.work.api.media.get` 导入 `GetAPI`，调用 `GetAPI(client).js_sdk(media_id=...)`。[接口和权限清单](work-api.md)

| 调用身份 | Client | 配置 |
| --- | --- | --- |
| 企业自建应用 | `WorkClient` | `app_id` 填企业 corpid，`secret_id` 填应用 secret |
| 服务商代开发的自建应用 | `WorkCustomizedClient` | `app_id` 填授权企业 corpid，`secret_id` 填模板授权取得的 permanent_code |
| 第三方应用或代开发模板 | `WorkThirdPartyClient` | `suite_id`、`suite_secret`，以及 `suite_ticket` 或 `ticket_store`。第三方应用代企业调用时另传 `auth_corp_id` 和 `permanent_code` |
| 服务商 | `WorkProviderClient` | 服务商 `corp_id` 和 `provider_secret`。调用收银台订单接口时另配 `pay_key` |
| 智能机器人 | `WorkBotClient` | `bot_id` 和 `secret_id` |
| 智能硬件 | `WorkHardwareClient` | `model_id`、`model_secret`，以及 `model_ticket` 或 `ticket_store`。调用设备接口时另传 `device_sn` 和 `device_secret` |

```python
from os import environ

from wechat_sdk_python.work import WorkClient, WorkProviderClient, WorkThirdPartyClient
from wechat_sdk_python.work.api.hr import HrAPI
from wechat_sdk_python.work.api.license import LicenseAPI
from wechat_sdk_python.work.api.user import UserAPI

with WorkClient(app_id=environ["CORPID"], secret_id=environ["APP_SECRET"]) as app:
    member = UserAPI(app).get(user_id="zhangsan")
    groups = HrAPI(app).get_fields().group_list

with WorkThirdPartyClient(
    suite_id=environ["SUITE_ID"],
    suite_secret=environ["SUITE_SECRET"],
    suite_ticket=lambda: environ["SUITE_TICKET"],
    auth_corp_id=environ["AUTH_CORPID"],
    permanent_code=environ["PERMANENT_CODE"],
) as suite:
    member = UserAPI(suite).get(user_id="zhangsan")

with WorkProviderClient(
    corp_id=environ["PROVIDER_CORPID"], provider_secret=environ["PROVIDER_SECRET"]
) as provider:
    order = LicenseAPI(provider).get_order(order_id=environ["ORDER_ID"])
```

已有票据来源时，`suite_ticket` 和 `model_ticket` 可以传字符串或读取最新值的无参函数。需要自动更新时，改传 `ticket_store`，并使用同一客户端创建套件或型号回调。详见[回调接入与票据存储](work-callback.md)。未绑定企业时可先用 `V2API(suite).get_permanent_code(auth_code=...)` 换取永久授权码。

各 Client 按身份、企业、应用和凭据种类缓存访问令牌。缓存键新增了应用身份，升级后首次访问可能重新取证。更新票据后，下次刷新令牌时读取新票据。自建应用也可用独立的 `token_store` 注入已有 `access_token`。请为各账号分别配置手动注入的令牌。

运行 [work_member.py](../examples/work_member.py) 前请设置 `CORPID`、`APP_SECRET` 和 `USER_ID`。默认同步读取成员，传入 `--async` 切换为异步调用。无需真实账号时，运行 `uv run python examples/work_offline.py`，可[模拟消息收发和自动取证](../examples/work_offline.py)。

请求体的顶层关键字采用蛇形命名，嵌套字典使用协议拼写。传入的扩展字段会原样保留。已声明字段的类型、消息内容与类型的对应关系、互斥字段和数量限制在请求发出前校验。

人事助手要求自建应用已加入“人事助手 → 可调用接口的应用”。第三方及代开发应用调用花名册接口时，SDK 会在发请求前报错。群机器人 Webhook 使用目标群的 `key`，无需配置企业凭据。注册推广产生的通讯录同步方法使用 `get_register_info` 返回的临时 `contact_sync.access_token`。

### 使用下游企业凭据

上游企业调用共享应用时，先用目标企业的 `corp_id` 和应用 `agent_id` 取得绑定该应用的 Client。`business_type=1` 表示上下游企业，默认值 0 表示企业互联或局校互联。派生 Client 按需获取并续取独立的下游凭据，可在上游 Client 的连接关闭前复用。

```python
from wechat_sdk_python.work.api.mini_program import MiniProgramAPI

with WorkClient(app_id=upstream_corp_id, secret_id=app_secret) as upstream:
    downstream = upstream.for_downstream(
        corp_id=target_corp_id, agent_id=target_agent_id, business_type=1
    )
    session = MiniProgramAPI(downstream).transfer_session(
        user_id=user_id, session_key=upstream_session_key
    )
```

已有下游凭据的应用也可创建独立的 `WorkClient(token_store=...)`，在该存储的 `access_token` 键注入并维护下游 token。服务商查询发票或标记开票状态时只需服务商凭据。调用收银台订单接口时，通过 `WorkProviderClient(..., pay_key=...)` 配置订单签名密钥。

### 分块下载临时素材

`media.get(media_id=...)` 默认返回文件字节。分块下载时可传 `with_metadata=True`，获得响应状态、响应头和本次内容。HTTP 206 的 `Content-Range` 包含本片末字节位置和文件总长度，末位置加一等于总长度时即为最后一片。

```python
from wechat_sdk_python.work.api.media.media import MediaAPI

part = MediaAPI(app).get(
    media_id=media_id, byte_range="bytes=0-65535", with_metadata=True
)
chunk = part.content
if part.status_code == 206:
    byte_range = part.headers["Content-Range"]
```

## 调用尚未封装的接口

调用尚未封装的 JSON 接口时，向对应客户端的 `client.request()` 传入 HTTP 方法和以 `/` 开头的相对路径，用 `params=` 传查询参数，用 `json=` 传请求体。微信支付 V3 会为请求签名，并在解析结果前验证微信的应答。

微信支付 V2 的标准 XML 接口使用 `v2.request("POST", "/pay/orderquery", data={"out_trade_no": order_no})`。只传业务字段，客户端补充账号信息、签名并生成 XML。已封装的证书路由自动使用商户证书。对新接入且官方要求双向 TLS 的路由传 `require_cert=True`。

下面以查询公众号用户的标签为例，演示如何自定义请求和响应模型。公众号客户端会自动附加当前账号的 `access_token`，并在检查微信错误码后调用 `response_parser` 生成的处理器。

```python
from os import environ

from pydantic import Field

from wechat_sdk_python.core.models import BaseRequest, BaseResponse
from wechat_sdk_python.core.responses import response_parser
from wechat_sdk_python.official_account import OfficialAccountClient


class UserTagsRequest(BaseRequest):
    open_id: str = Field(alias="openid")


class UserTagsResponse(BaseResponse):
    tag_id_list: list[int] = Field(alias="tagid_list")


with OfficialAccountClient(
    app_id=environ["WECHAT_APP_ID"], secret_id=environ["WECHAT_APP_SECRET"]
) as client:
    request = UserTagsRequest(open_id=environ["WECHAT_OPENID"])
    result = client.request(
        "POST",
        "/cgi-bin/tags/getidlist",
        json=request.to_payload(),
        result_processor=response_parser(UserTagsResponse),
    )
    print(result.tag_id_list)
```

## 小程序

### 登录

小程序前端调用 `wx.login()` 并将取得的临时登录凭证发给服务端。下面用环境变量 `WECHAT_LOGIN_CODE` 传入这次请求的凭证。

```python
from os import environ

from wechat_sdk_python.miniapp import MiniAppClient
from wechat_sdk_python.miniapp.api.user_login import UserLoginAPI

with MiniAppClient(
    app_id=environ["WECHAT_APP_ID"], secret_id=environ["WECHAT_APP_SECRET"]
) as client:
    session = UserLoginAPI(client).code_to_session(environ["WECHAT_LOGIN_CODE"])
    open_id = session.open_id
    session_key = session.session_key
```

`openid` 标识该用户在当前小程序下的身份，`session_key` 供服务端校验用户会话。登录凭证只能使用一次。如果请求超时，请让前端重新调用 `wx.login()` 获取凭证。

### 虚拟支付与账务签名

虚拟支付使用客户端的 `app_key`，B2B 账务使用 `b2b_app_key`。接口需要用户态签名时，传入该用户的 `session_key`。

### 即时配送

调用即时配送接口时，在客户端用 `delivery_secrets` 按 `shopid` 配置对应的配送密钥。

### 小程序事件回调

小程序与公众号的回调在验签后检查 URL 中的 `timestamp`。默认允许比服务器当前时间早或晚 300 秒，包含两端边界。可在 `MiniAppClient` 或 `OfficialAccountClient` 构造时传入 `callback_max_skew_seconds=60` 等非负整数，单位为秒。窗口内的重复投递交由调用业务方按消息 ID 或事件的业务标识去重。

接收小程序事件时，在客户端配置消息推送的 `callback_token`。将原始请求体以及 URL 中的时间戳、随机串和签名交给 `client.callback.receive`，处理后用 `client.callback.reply` 应答。安全模式还需配置 `encoding_aes_key`。[小程序调用与回调示例](../examples/miniapp.py)

## 公众号

订阅号和服务号均使用 `OfficialAccountClient`。可通过方法文档查看适用的账号类型和认证条件，例如 `help(CustomMenuAPI(client).create_custom_menu)`。

### 接收用户消息与被动回复

首次接入时，可跟随完整示例配置后台、挂载 HTTP 路由，再用手机验证文本回声。[公众号消息回调接入与联调](official-account-callback.md)

在微信开发者平台为公众号或服务号配置消息推送 URL 和 Token。将 Web 框架的 GET 和 POST 路由绑定到同一 URL。客户端可随应用进程复用。仅处理回调时，明文模式只需要 Token，兼容和安全模式还需要该账号的 AppID 与 EncodingAESKey。[微信接入指南](https://developers.weixin.qq.com/doc/service/guide/dev/push/)

```python
from os import environ

from wechat_sdk_python.official_account import OfficialAccountClient
from wechat_sdk_python.official_account.messages import TextMessage
from wechat_sdk_python.official_account.replies import TextReply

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
        echo_str=query["echostr"],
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
            incoming, TextReply(content="收到：" + incoming.message.content)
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

`incoming.message` 通过蛇形属性访问微信推送的字段。普通消息通过 `official_account.messages` 下的文本、图片、语音、视频、小视频、地理位置和链接类型分派。事件类型位于 `official_account.events`。扫码关注属于 `ScanSubscribeEvent`（也是 `SubscribeEvent`），通过 `.scene` 取得去掉 `qrscene_` 前缀的值。已关注用户扫码属于 `ScanEvent`，场景值在 `event_key`。菜单图片通过 `send_pics_info.pic_list.item` 读取，一张图也返回列表。未知事件可读取 `EventMessage.event`，通过 `model_dump(exclude_unset=True)` 取得推送字段。[普通消息](https://developers.weixin.qq.com/doc/service/guide/product/message/Receiving_standard_messages.html) · [事件推送](https://developers.weixin.qq.com/doc/service/guide/product/message/Receiving_event_pushes.html) · [菜单事件](https://developers.weixin.qq.com/doc/service/guide/product/menu/Custom_Menu_Push_Events.html)

从 `wechat_sdk_python.official_account.replies` 导入回复类型，构造后传给 `callback.reply(incoming, reply)`。

| 回复内容 | 构造示例 |
| --- | --- |
| 文本 | `TextReply(content="你好")` |
| 图片、语音 | `ImageReply(media_id="素材ID")`、`VoiceReply(media_id="素材ID")` |
| 视频、音乐 | `VideoReply(media_id="素材ID", title="介绍")`、`MusicReply(thumb_media_id="封面ID", music_url="音乐链接")` |
| 图文 | `NewsReply(articles=[Article(title="标题", description="摘要", pic_url="封面链接", url="文章链接")])` |
| 人工客服 | `CustomerServiceReply()` 自动分配，或通过 `kf_account` 指定客服。 |
| 平台 AI | `AIReply()`。账号须按平台要求开通 AI 回复并完成文章学习。 |

图文数量由 SDK 按来信场景校验并填写。客服和 AI 转接适用于用户发来的消息。订阅号与服务号能否使用某项平台能力，以当前账号权限为准。[被动回复](https://developers.weixin.qq.com/doc/service/guide/product/message/Passive_user_reply_message.html) · [转发客服](https://developers.weixin.qq.com/doc/service/guide/product/kf/forwarding.html)

微信在 5 秒内未收到响应会重试。文本回声及欢迎语可以在每次投递时重新构造。涉及业务写入或耗时任务时，先以账号和 `MsgId` 作为去重键持久化，再返回 `success`。缺少 `MsgId` 的事件可组合发送者、创建时间、事件类型及事件键，有业务单号时优先加入业务单号。多个实例应使用共享存储的唯一约束。

运行 `python examples/official_account_callback.py` 可离线验证接入、文本回声、关注欢迎语和重复取消关注只入队一次。示例为离线回放使用内存 SQLite，实际部署应使用持久化数据库并为请求分配连接。[可运行的回调示例](../examples/official_account_callback.py)

### 发送模板消息

已认证的服务号选用模板后，将接收用户的 OpenID、模板 ID 和模板数据传给 `send_template_message`。请将 `thing1` 换成所选模板的字段名。

```python
from os import environ

from wechat_sdk_python.official_account import OfficialAccountClient
from wechat_sdk_python.official_account.api.notify.template import TemplateAPI

with OfficialAccountClient(
    app_id=environ["WECHAT_APP_ID"], secret_id=environ["WECHAT_APP_SECRET"]
) as client:
    result = TemplateAPI(client).send_template_message(
        to_user=environ["WECHAT_OPENID"],
        template_id=environ["WECHAT_TEMPLATE_ID"],
        data={"thing1": {"value": "取件通知"}},
    )
    print(result.msg_id)
```

### 素材与网页授权

使用 `MessageAPI(client).upload_image(media)` 上传图文正文图片，可传入图片的文件路径或二进制流，图片须为小于 1 MiB 的 JPEG 或 PNG。从成功上传的响应中读取 `url`，即可在正文中引用图片。

通过 `AccessAPI(client)` 换取或刷新网页授权凭据后，客户端按 AppID 和 OpenID 保存用户凭据及其到期时间。`AccessAPI(client).sns_user_info(open_id)` 使用该用户仍有效的凭据。接入方保存换证结果中的 `refresh_token`，到期后调用 `sns_refresh_token(refresh_token)` 或重新发起网页授权。默认内存存储会淘汰过期条目，自定义存储可实现 `set_with_expiry(key, value, expires_at)` 以启用存储层 TTL，`expires_at` 为 Unix 时间戳（秒）。[草稿发布、用户分页和数据查询示例](../examples/official_account.py)

## 微信小店接口

`StoreClient` 提供商家 `shop`、达人 `talent`、带货机构 `league_head_supplier` 和供货商 `supplier` 四个入口。每个客户端绑定一个调用账号，角色入口共用该账号的凭据。[接口清单和官方详情页](store-api-inventory.md)

下面用达人账号查询一笔佣金单。列表里的 `order_id`、`sku_id` 和可选的 `special_id` 都按微信返回的原值传入详情接口。

```python
from os import environ

from wechat_sdk_python.store import StoreClient
from wechat_sdk_python.store.api.talent.order import OrderAPI

with StoreClient(
    app_id=environ["WECHAT_TALENT_APP_ID"],
    secret_id=environ["WECHAT_TALENT_APP_SECRET"],
) as client:
    orders = OrderAPI(client)
    page = orders.get_order_list(order_id=environ["WECHAT_ORDER_ID"], page_size=1)
    if page.order_list:
        item = page.order_list[0]
        if item.order_id and item.sku_id:
            detail = orders.get_order_detail(
                order_id=item.order_id, sku_id=item.sku_id, special_id=item.special_id
            )
```

## 微信支付

调用微信支付 API v2 时使用 `PayV2Client`，调用 API v3 时使用 `PayV3Client`。

普通商户可通过 V3 客户端创建 Native 订单，取得供用户扫码的 `code_url`。订单金额以分为单位。

```python
from os import environ

from wechat_sdk_python.pay import PayV3Client
from wechat_sdk_python.pay.api.transactions import TransactionsAPI
from wechat_sdk_python.pay.sign import MerchantCredential, PlatformCredential

merchant = MerchantCredential.from_pem_files(
    "1230000109", "apiclient_cert.pem", "apiclient_key.pem"
)
platform = PlatformCredential.from_public_key_file("PUB_KEY_ID_...", "pub_key.pem")
with PayV3Client(app_id="wx...", merchant=merchant, platforms=[platform]) as client:
    transactions = TransactionsAPI(client)
    order = transactions.native.prepay(
        description="商品",
        out_trade_no=environ["WECHAT_ORDER_NO"],
        notify_url="https://merchant.example/pay/notify",
        amount={"total": 125},
    )
    code_url = order.code_url
```

用 `code_url` 生成二维码，供用户扫码支付。用原商户订单号调用 `TransactionsAPI(client).get_order(out_trade_no=...)` 可查询支付状态。下单请求超时后也应先用原单号查单。

商户可同时配置多个可信的平台公钥或证书，客户端按响应头选择公钥验签。接口接收明文敏感字段，默认使用列表中的首个凭据加密，也可用 `wechat_pay_serial` 指定加密凭据。[合单、退款、账单下载和支付回调示例](pay.md)

## 返回值与异常

结构化响应可通过属性读取，也可用 `result.model_dump(exclude_unset=True)` 导出微信实际返回的字段。声明返回 `StatusResponse` 的操作接口在成功时返回该对象。下载小程序码、素材等文件时可直接读取返回的 `bytes`。

微信拒绝业务请求时，客户端直接抛出当前模块的异常，即使 HTTP 状态为 200。比如小程序登录失败可捕获 `wechat_sdk_python.miniapp.exceptions.MiniAppAPIError`，支付 V3 请求失败可捕获 `wechat_sdk_python.pay.exceptions.PayAPIError`。两者都提供 `err_code`、`err_msg` 和原始 HTTP 响应 `response`。可从 `wechat_sdk_python` 导入以下异常类型，或用 `ClientException` 统一捕获客户端异常。

| 异常 | 调用方可用的信息和处理方式 |
| --- | --- |
| `WeChatBusinessError` | 读取 `exc.err_code` 和 `exc.err_msg`，判断凭据无效、参数错误等业务原因。 |
| `WeChatNetworkError` | 连接中断或超时时，请求结果可能未知。涉及支付时，先查询交易状态。 |
| `WeChatSystemError` | 微信系统繁忙、响应格式异常或验签失败时，可读取 `exc.status_code` 和 `exc.message`。 |

入参不符合接口约束，或成功响应缺少模型必填字段时，会抛出 `pydantic.ValidationError`。支持 `max_retries` 的客户端默认不自动重试。启用后，仅允许重复发送的 GET、HEAD 请求会在遇到网络故障时自动重试。

## 凭据与通信加密

小程序、公众号、视频号和微信小店默认在客户端实例内缓存凭据。同一进程中，使用相同 AppID 和同一 `token_store` 对象的客户端共享稳定凭据并合并并发刷新。多进程部署如需合并取证，可由统一取证服务协调刷新并提供外部 token。共享 `httpx.Client` 只用于复用连接，调用业务方法时请把账号凭据放在 SDK 客户端或凭据存储中。服务商代调用时，将授权方的凭据放入对应账号的凭据存储。

小程序、视频号和微信小店在创建业务 Client 时可通过 `encryption` 配置服务通信加密。下例中的 `aes_key` 为 Base64 解码后的 32 字节密钥，`app_private_key` 和 `platform_public_key` 为 RSA 密钥对象。

```python
from wechat_sdk_python.miniapp.api.user_info.phone_number import PhoneNumberAPI

with MiniAppClient(
    app_id=app_id,
    secret_id=app_secret,
    encryption={
        "key_serial": key_serial,
        "key": aes_key,
        "private_key": app_private_key,
        "platform_keys": {platform_serial: platform_public_key},
    },
) as client:
    phone = PhoneNumberAPI(client).get_phone_number(code)
```

支持服务通信加密的接口会自动加密请求并签名，收到响应后验签并解密。
