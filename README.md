# wechat-py

微信 API 的 Python SDK 基础框架，使用 uv 管理依赖，支持 Python 3.9 及以上版本。

## 安装

PyPI 上的 0.0.1 是此前发布的版本，不包含下文的新目录结构；当前代码可在仓库中通过 `uv sync` 安装。发布新版本后可使用：

```bash
uv add wechat-sdk-python
# 或 pip install wechat-sdk-python
```

## 开发

```bash
uv sync --group dev
uv run pytest
uv run ruff check .
uv build
```

## 异常处理

所有 Client 使用同一套异常分类。可以从 `wechat_sdk` 导入公共异常，也可以从对应模块的 `exceptions` 包导入具体异常。

| 捕获类型 | 典型情况 | 重试行为 |
| --- | --- | --- |
| `WeChatNetworkError` | 连接中断、超时，或网关返回 502、503、504 且没有可信的微信错误码 | `retryable=True`。支持 `max_retries` 的客户端仅自动重试允许重放的 GET、HEAD 请求，默认重试次数为 0 |
| `WeChatBusinessError` | 凭据无效、参数错误、订单不存在等微信业务拒绝 | `retryable=False`。使用 `code` 和 `message` 处理具体原因 |
| `WeChatSystemError` | 微信系统繁忙、响应格式损坏、验签失败 | `retryable=False`。每个 Client 提供一个统一的系统异常类型，如 `MiniAppSystemError`、`PaySystemError`、`PayV2SystemError` |

网络异常表示请求结果可能未知。一次性登录码、下单和扣款请求由 SDK 发送一次。支付超时后，可用原商户订单号查询结果。

```python
from wechat_sdk import WeChatBusinessError, WeChatNetworkError
from wechat_sdk.miniapp.exceptions import MiniAppSystemError

try:
    session = client.user_login.code2session(login_code)
except WeChatNetworkError as exc:
    print("登录请求未能确认", exc.status_code)
except WeChatBusinessError as exc:
    print("微信拒绝登录", exc.code, exc.message)
except MiniAppSystemError as exc:
    print("小程序服务异常", exc.status_code, exc.code, exc.message)
```

可以从 `wechat_sdk` 导入 `ClientException` 统一捕获客户端异常。解析微信错误响应时，`exc.errcode` 和 `exc.errmsg` 对应 `code` 和 `message`，`exc.client` 是发起调用的客户端，`exc.request` 和 `exc.response` 是原始 HTTPX 对象。连接超时等尚未收到响应的情况，`response` 为 `None`。

可继续用 `WeChatError` 捕获 SDK 抛出的各模块异常。`WeChatAPIError` 和 `WeChatTransportError` 保留为兼容基类。

## 响应处理

`BaseWeChatClient` 是抽象基类，仅保存 `timeout`、`http_client`、`token_store` 和 `max_retries`。调用微信接口时请实例化对应模块的 Client。自定义模块实现 `request(method, path, *, api=None, **options)`，其中 `path` 是相对路径，`api` 是声明请求域名的资源类。

每个内置 Client 都有本模块的 `response_decoder` 和 `result_processor`。接口通过 `result_processor=response_parser(响应模型)` 或专用结果处理器声明返回类型。请求辅助方法将处理器透传给 Client。解码器接收 `httpx.Response`。结果处理器接收通过协议校验的数据，默认的 `identity` 原样返回。调用 `client.request()` 时也可以传入单参数函数。

微信回包的顶层 `errcode` 非空且非零时，Client 会在调用 `result_processor` 前抛出所属模块的异常，即使 HTTP 状态为 200。可通过 `ClientException` 捕获，并读取 `exc.errcode` 和 `exc.errmsg`。字段缺失、`null`、空白字符串、`0` 和 `"0"` 均通过此项检查。

账号接口声明的 `AccountResponse[T]` 表示两种返回类型。回包仅含 `errcode`、`errmsg` 中的一个或两个字段时，返回 `StatusResponse`。其他回包按业务模型 `T` 校验。例如，带有 `errcode: 0` 和 `ip_list` 的回包返回 `ServerIPResponse`。

| 模块 | 内置响应解码器 | 结果处理 |
| --- | --- | --- |
| 公众号 | `json`、`media`、`csv`、`encrypted` | 检查 `errcode`。网页授权接口校验授权响应并保存凭据后返回完整模型 |
| 小程序 | `json`、`media`、`encrypted` | 检查 `errcode`，同城配送、城市服务和营销接口还会检查各自的错误字段 |
| 微信小店 | `json`、`media`、`encrypted` | 检查 `errcode`，下载链接由资源 API 校验域名 |
| 视频号 | `json`、`encrypted` | 检查 `errcode` |
| 开放平台、企业微信 | `json` | 检查 `errcode` |
| 支付 V2 | `xml`、`bill`、`json` | 检查 XML 的 `return_code`、`result_code` 或 JSON 的 `errcode` |
| 支付 V3 | `json`（含 204 空响应）、`image`、`download`（带摘要校验） | 检查 HTTP 状态和支付错误码 |
| x402 | `json` | 检查 HTTP 状态和支付错误码 |

例如，小店素材接口选择 `media` 后可以读取文件字节，同一接口返回的 JSON 错误仍由小店 Client 处理。

```python
return self._request(
    "GET",
    "/channels/ec/basics/media/get",
    params={"media_id": media_id},
    response_decoder=self.client.response_decoder.media,
    result_processor=media_response_parser(StatusResponse),
)
```

公开接口在发送前用 Pydantic v2 校验业务入参。普通支付下单还会校验以分为单位的金额及商品明细。参数错误抛出 `pydantic.ValidationError`。结构化响应在验签、解密和业务错误检查完成后解析为对应的 Pydantic 模型。使用属性读取字段，用 `result.model_dump(exclude_unset=True)` 导出实际下发的字段（包括新增字段）。文件下载继续返回 `bytes`。成功回包缺少必填字段也会抛出 `ValidationError`。

发送 JSON 的接口先实例化对应的 Pydantic 请求模型，再调用 `to_payload()` 将字典传给请求函数。该方法使用 `model_dump(mode="json", by_alias=True, exclude_none=True)` 导出微信字段名，保留 `0`、`False` 和空集合。查询参数单独校验。例如，医保退款通知将 `mix_trade_no` 放在 URL 中，退款金额、时间和退款单号放在请求体中。签名和加密均使用模型导出的数据。

调用模型的 `model_json_schema()` 可查看中文字段说明、必填项、枚举和单字段限制。例如，投诉查询的 `limit` 允许 1–50，协商记录查询的 `limit` 允许 1–300。投诉查询还会在运行时校验开始与结束日期的顺序和跨度。

各业务模块的 `models` 与 `api` 平级。将接口导入路径中的 `api` 换成 `models`，即可找到该文件内各接口的响应类型。例如，小程序登录模型从 `wechat_sdk.miniapp.models.user_login` 导入 `Code2SessionResponse`，公众号网页授权模型从 `wechat_sdk.official_account.models.webdev.access` 导入。原先从 `api.*.responses` 导入模型的代码请改用对应的新路径。

低层 `client.request()` 默认返回解码结果。传入 `account_response_parser(Model)` 可复用账号接口的状态判断和业务解析。

```python
from wechat_sdk.core import account_response_parser
from wechat_sdk.core.models import StatusResponse
from wechat_sdk.core.models.account import ServerIPResponse

reply = client.request("GET", "/cgi-bin/getcallbackip", result_processor=account_response_parser(ServerIPResponse))
if isinstance(reply, StatusResponse):
    print(reply.errcode, reply.errmsg)
else:
    print(reply.ip_list)
```

## 小程序接口

`MiniAppClient` 按微信服务端文档的目录提供 437 个主动调用入口。方法文档给出官方英文名、中文用途、账号范围和官方链接。登录凭证只能消费一次，`code2session` 在超时或 HTTP 503 后会直接抛出 `WeChatTransportError`。

```python
from os import environ
from wechat_sdk.miniapp import MiniAppClient

with MiniAppClient(
    app_id=environ["WECHAT_APP_ID"], secret_id=environ["WECHAT_APP_SECRET"]
) as client:
    login = client.user_login.code2session(environ["WECHAT_LOGIN_CODE"])
    openid = login.openid
    unionid = login.unionid
```

`code2session` 返回 `Code2SessionResponse`。类型检查器可推断 `openid` 和 `session_key` 为 `str`，微信未下发 `unionid` 时，该属性为 `None`。接口的 docstring 说明业务参数和返回字段，嵌套对象及列表元素的类型可在 IDE 中跳转查看。

配置 `app_id` 和 `secret_id` 后，首次调用需要全局凭据的接口时，客户端会自动获取稳定版 `access_token`，后续请求按 `expires_in` 复用并在临近到期时续取。需要直接读取当前凭据时，使用 `client.get_access_token()`。代调用时，将授权方凭据放入对应客户端的 `token_store`。

上传接口接受文件路径或二进制流，下载小程序码和客服素材可直接得到字节。可在 `MiniAppClient` 上配置虚拟支付的 `app_key` 生成支付签名，需要用户态签名时另传该用户的 `session_key`。SDK 用实际发送的 JSON 字节计算签名。余额查询、退款等接口保留微信返回的业务字段。

B2B 账务接口使用单独的 `b2b_app_key`，应配置当前商户及环境对应的密钥。即时配送使用 `delivery_secrets={shopid: 配送密钥}`。校验会话、重置会话及获取用户加密密钥时，通过 `session_key` 传入当前用户的密钥。以上入口也支持已有的预签名参数。[微信 B2B 签名示例](https://developers.weixin.qq.com/miniprogram/dev/platform-capabilities/industry/B2b_store_assistant.html)

对于返回临时下载链接的资源，SDK 会检查 HTTPS 地址和该资源允许的主机名。如果账号使用独立的云存储或 CDN 域名，可在对应资源实例上追加经过确认的完整主机名，例如 `client.cloudbase.storage.DOWNLOAD_HOSTS = (*client.cloudbase.storage.DOWNLOAD_HOSTS, "files.example.com")`。

小程序、视频号和微信小店在创建业务 Client 时可通过 `encryption` 配置服务通信加密。下例中的 `aes_key` 为 Base64 解码后的 32 字节密钥，`app_private_key` 和 `platform_public_key` 为 RSA 密钥对象。

```python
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
    phone = client.user_info.phone_number.getphonenumber(code)
```

支持服务通信加密的接口会自动加密请求、签名，并对响应先验签再解密。也可以直接调用 `client.encrypt_request(url, fields)` 获取密文和请求头，或将带有原始请求信息的 `httpx.Response` 传给 `client.decrypt_response(response)`。已有的 `APIEncryption` 配置对象仍可传给 `encryption`。[微信签名加密指南](https://developers.weixin.qq.com/miniprogram/dev/server/getting_started/api_signature.md)

在 `MiniAppClient` 上配置 `callback_token`，即可通过 `client.callback` 处理回调。它支持计划中的 32 个事件文档，包括 JSON 和 XML。HTTP 接收方把原始请求体及 URL 中的 `timestamp`、`nonce`、`signature` 或 `msg_signature` 交给 `receive`，处理后调用 `reply`。安全模式从客户端读取 `app_id` 和消息推送的 `encoding_aes_key`。物流下单按商户及订单号去重，应答会回填本次请求的 Token。

运行 `uv run python examples/miniapp.py` 可离线回放七个阶段的代表接口及重复下单事件。[可运行示例](examples/miniapp.py) · [开发计划](docs/miniapp-development-plan.md) · [主动调用契约样例](tests/fixtures/miniapp_routes.jsonl) · [事件回放样例](tests/fixtures/miniapp_events.jsonl)

## 公众号接口

订阅号和服务号统一使用 `wechat_sdk.official_account.OfficialAccountClient`。迁移时将原来的 `SubscriptionClient` 或 `ServiceClient` 导入和实例化改为下方写法，原有业务方法的调用路径均可继续使用。各接口所需的账号类型和认证条件见方法文档，例如 `help(client.custommenu.createcustommenu)`。

```python
from os import environ
from pathlib import Path

from wechat_sdk.official_account import OfficialAccountClient

with OfficialAccountClient(
    app_id=environ["WECHAT_APP_ID"], secret_id=environ["WECHAT_APP_SECRET"]
) as client:
    result = client.notify.message.uploadimage(Path("article.jpg"))
    image_url = result.url
```

上传正文图片支持小于 1 MiB 的 JPEG、PNG，可传文件路径或已打开的二进制流。SDK 管理自己打开的文件，调用方负责关闭传入的流。临时素材、永久素材和高清语音下载可以返回文件字节，微信返回的下载地址和图文信息解析为对应的响应模型。

配置 AppID 和 AppSecret 后，业务方法会自动获取和续取全局凭据。需要 token 字符串时调用 `client.get_access_token()`，需要包含有效期的响应模型时调用 `client.base.getstableaccesstoken()`。

[凭据获取、草稿发布、用户分页和数据查询示例](examples/official_account.py) · [接口分组与开发计划](docs/subscription-development-plan.md)

可通过 `http_client` 注入已配置的 `httpx.Client`，由调用方管理其生命周期。

### 发送模板消息

已认证的服务号选用模板后，可这样发送模板消息。将 `thing1` 换成所选模板的实际字段。

```python
from os import environ

from wechat_sdk.official_account import OfficialAccountClient

with OfficialAccountClient(
    app_id=environ["WECHAT_APP_ID"], secret_id=environ["WECHAT_APP_SECRET"]
) as client:
    result = client.notify.template.sendtemplatemessage(
        touser=environ["WECHAT_OPENID"],
        template_id=environ["WECHAT_TEMPLATE_ID"],
        data={"thing1": {"value": "取件通知"}},
    )
    msgid = result.msgid
```

通过 `client.webdev.access` 换取或刷新网页授权凭据后，客户端会按 AppID 和 OpenID 保存用户凭据。调用 `client.webdev.access.snsuserinfo(openid)` 即可读取该用户的资料。发票 PDF 上传支持文件路径和二进制流，非税对账单以原始 CSV 字节返回。

运行 `uv run python examples/official_account.py` 可离线验证从获取凭据到取得消息 ID 的过程。接口测试均使用 MockTransport，实号调用权限以微信为准。[服务号示例](examples/official_account.py) · [分组清单与验收范围](docs/service-development-plan.md) · [209 个接口的请求和响应样例](tests/fixtures/service_routes.txt)

## 微信小店接口

`StoreClient` 提供商家 `shop`、达人 `talent`、带货机构 `leagueheadsupplier` 和供货商 `supplier` 四个入口，共 459 个方法。每个客户端绑定一个调用账号，角色入口共用该账号的凭据。[接口清单和官方详情页](docs/store-api-inventory.md)

下面用达人账号查询一笔佣金单。列表里的 `order_id`、`sku_id` 和可选的 `special_id` 都按微信返回的原值传入详情接口。

```python
from os import environ

from wechat_sdk.store import StoreClient

with StoreClient(
    app_id=environ["WECHAT_TALENT_APP_ID"],
    secret_id=environ["WECHAT_TALENT_APP_SECRET"],
) as client:
    orders = client.talent.order
    page = orders.get_order_list(order_id=environ["WECHAT_ORDER_ID"], page_size=1)
    if page.order_list:
        item = page.order_list[0]
        detail = orders.get_order_detail(
            order_id=item.order_id, sku_id=item.sku_id,
            special_id=item.special_id,
        )
```

默认凭据存储按客户端实例隔离。传入共享的 `token_store` 可跨实例复用自动获取的凭据，客户端按 AppID 保存凭据和续取时间。服务商代调用时，将对应授权方的 token 放入该账号存储的 `access_token` 项。支持服务通信二次加密的配额和 RID 接口可通过客户端的 `encryption` 参数配置。

上传文件可传路径、二进制流或字节，也可传 `(文件名, 内容, MIME 类型)` 指定格式。素材下载直接返回字节，获取文件下载链接时会校验 HTTPS 域名。运行 `uv run pytest tests/test_store.py` 可离线验证全部接口。[开发计划](docs/store-development-plan.md)

## 发布到 PyPI

构建并发布当前版本：

```bash
uv build
uv publish dist/wechat_sdk_python-0.0.1.tar.gz dist/wechat_sdk_python-0.0.1-py3-none-any.whl
```

发布前需具备 PyPI 项目发布权限，并按 uv 提示提供 PyPI API token。请勿将 token 写入项目文件或提交到仓库。

## 代码结构与扩展

每个 Client 实例对应一个调用账号，持有 AppID、AppSecret、商户号及其密钥和证书，统一处理签名、验签、加密和解密。API 类用 `BASE_URL` 声明请求域名，接口方法只提供相对路径和业务参数。子商户号、目标小程序 AppID 等业务对象由调用方逐次指定。

- `wechat_sdk.core`：同步 HTTP 传输、统一异常、API 基类和可插拔凭证存储。小程序、公众号、视频号和微信小店默认使用实例内的 `MemoryTokenStore`。业务请求发送前，客户端从 `token_store` 读取账号凭据，或使用 AppID 和 AppSecret 自动获取稳定版凭据。手动存入的凭据由调用方维护有效期。
- `wechat_sdk.open_platform` 提供微信开放平台客户端 `OpenPlatformClient`。
- `wechat_sdk.work` 提供企业微信客户端。
- `wechat_sdk.pay` 提供微信支付 V2 和 V3 客户端。
- `wechat_sdk.pay.aipay` 提供独立的 `X402Client`，使用开发者平台凭据调用 x402 预下单接口。
- `wechat_sdk.miniapp`：微信小程序客户端及事件回调。
- `wechat_sdk.official_account`：微信公众号客户端 `OfficialAccountClient`，提供消息、素材、用户管理、网页授权和行业接口。
- `wechat_sdk.store`：微信小店四个角色的同步接口与账号凭据管理。
- `wechat_sdk.channels` 提供视频号基础、视频号助手和本地生活共 49 个接口。例如，`client.livedashboard.getlivelist(ds=20240520)` 按日期查询直播，返回的 `live_items[].export_id` 可传给 `getlivedata` 获取大屏数据。[完整接口清单](docs/channels-development-plan.md)

`max_retries` 默认为 0。启用后，GET/HEAD 遇到传输错误或 502、503、504 响应时可重试，删除公众号菜单的 `GET /cgi-bin/menu/delete` 和一次性网页授权码兑换 `GET /sns/oauth2/access_token` 始终只发送一次。使用 AppSecret 的请求可传 `inject_access_token=False` 跳过凭证存储的自动注入。传入的 `httpx.Client` 由调用方负责配置超时、传输层并关闭。

## 微信支付

V2 接口绑定 `PayV2Client`，V3 接口绑定 `PayV3Client`。资源类在构造时检查客户端类型，版本不匹配会抛出 `TypeError`。`PayClient` 是 `PayV3Client` 的兼容名称。

普通商户可通过 V3 客户端创建 Native 订单，取得供用户扫码的 `code_url`。订单金额以分为单位。

```python
from wechat_sdk.pay import PayV3Client
from wechat_sdk.pay.sign import MerchantCredential, PlatformCredential

merchant = MerchantCredential.from_pem_files(
    "1230000109", "apiclient_cert.pem", "apiclient_key.pem"
)
platform = PlatformCredential.from_public_key_file("PUB_KEY_ID_...", "pub_key.pem")
with PayV3Client(app_id="wx...", merchant=merchant, platforms=[platform]) as client:
    transactions = client.transactions
    order = transactions.native.prepay(
        description="商品", out_trade_no="ORDER-0001",
        notify_url="https://merchant.example/pay/notify", amount={"total": 125},
    )
    code_url = order.code_url
    result = transactions.get_order(out_trade_no="ORDER-0001")
```

`get_order` 也可传 `transaction_id`。下单或扣款超时后，用原业务单号查询状态。验签通过的空响应返回 `{}`，业务异常 `PayAPIError` 提供 `status_code`、`code` 和 `message`。

商户维护可信的平台公钥或证书。轮换期间可同时配置多个凭据，SDK 按响应头选择验签公钥。资源方法接收明文敏感字段，默认用列表中的首个凭据加密并发送匹配的 `Wechatpay-Serial`。也可在构造 `PayClient` 时用 `wechatpay_serial` 指定加密凭据。直接调用 `client.request()` 时，由调用方准备密文和对应请求头。

合单、退款、账单下载、回调和前端调起见[支付接入示例](examples/pay.md)。全部资源入口和对应的官方详情页见[支付接口清单](docs/pay-development-plan.md)。
