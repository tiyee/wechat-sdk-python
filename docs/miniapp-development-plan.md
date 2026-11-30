# 微信小程序服务端接口开发计划

计划新增同步客户端 `wechat_sdk.miniapp.MiniAppClient`。首批交付小程序登录与凭据管理，让开发者能用临时登录凭证换取 OpenID，也能取得调用其他接口所需的全局凭据。后续按业务分组接入主动调用和事件推送。[小程序服务端文档页面清单](./微信小程序服务端文档页面清单.md)

## 范围与统计口径

按清单中的官方 Markdown 相对路径去重，HTML 与 Markdown 计为同一页。共 **561 页**，其中 91 页为分类索引，470 页为普通文档。下表中的路径均相对于官方小程序服务端文档根目录。[微信官方文档](https://developers.weixin.qq.com/miniprogram/dev/server/)

| 清单范围 | 页数 | 开发交付 |
| --- | ---: | --- |
| `API/**/api_*.md` | 433 | 36 个一级业务目录、75 个含接口页的目录。每个文档入口对应可追溯的 SDK 方法和请求样例。 |
| `ad/*.md` | 4 | 广告数据回传、数据源查询、创建和报表查询，共 4 个主动调用入口。 |
| `event_push/**/*.md` | 32 | 微信发往开发者服务器的事件。按事件标识、接收角色和应答格式交付解析与回放样例。 |
| `getting_started/api_signature.md` | 1 | 作为请求加密签名、响应验签解密的实现依据，记录每个接口的适用情况。 |
| `API/**/index.md` | 91 | 用于核对目录层级和归属。 |

主动调用的验收目标为 **437 个文档入口**。同一路径可能出现在不同业务分组，例如微信物流的查询组件和消息组件都列有 `get_delivery_list`。两个入口各有自己的文档和测试，核对请求及响应契约后可共用实现。[查询组件](https://developers.weixin.qq.com/miniprogram/dev/server/API/weixin-express/express-search/api_get_delivery_list.md) · [消息组件](https://developers.weixin.qq.com/miniprogram/dev/server/API/weixin-express/express-msg/api_get_delivery_list.md)

## SDK 结构与命名

- 新建 `src/wechat_sdk/miniapp/` 并从包内导出 `MiniAppClient`。沿用 Python 3.9+、`BaseWeChatClient`、`BaseWeChatAPI` 和可注入的 `httpx.Client`。各分组共用同一连接池和凭据存储。[同步传输层](../src/wechat_sdk/core/client.py) · [公众号客户端](../src/wechat_sdk/official_account/client.py)
- `api/` 下的模块和客户端属性对应官方目录层级，连字符转下划线，混合大小写转小写蛇形命名。例如 `openApi-mgnt` 映射为 `open_api_mgnt`，`B2b` 映射为 `b2b`，`VirtualPayment` 映射为 `virtual_payment`。方法名沿用仓库约定，取文件名去掉 `api_` 和扩展名的部分。广告页按标题中的官方名映射，例如 `ad.addUserAction` 对应 `client.ad.add_user_action`。[广告数据回传](https://developers.weixin.qq.com/miniprogram/dev/server/ad/Return_advertising_data.md)
- 在 `events/` 提供与 Web 框架无关的事件解析和应答构造。应用负责提供回调 URL、持久化业务结果及去重，SDK 提供经验证的事件字段与应答样例。
- 每个公开微信接口方法的 docstring 首行写官方英文名，保留大小写、下划线及官方名称中的点号。空一行后以“该接口用于”说明操作及对象，再附对应 HTML、Markdown 链接。登录方法的开头如下。[仓库接口文档约定](../AGENTS.md) · [登录凭证校验](https://developers.weixin.qq.com/miniprogram/dev/server/API/user-login/api_code2session.md)

```text
接口英文名：code2Session

该接口用于校验小程序用户的临时登录凭证，获取用户 OpenID 和会话密钥。
```

## 实施顺序与验收场景

先建立“官方页 → SDK 入口 → 契约样例”的对应关系，再用登录接口走通从包导入到异常处理的完整路径。第 2 至 7 阶段均依赖第 1 阶段的传输与测试基础，可以按业务分组独立交付。平台事件先验证公共接收流程，行业事件随对应业务阶段验收。

| 阶段 | 主动调用 | 事件 | 该阶段可演示的完成条件 |
| --- | ---: | ---: | --- |
| 1 · 登录、凭据与用户 | 18 | 2 | 回放登录成功、无效 code 和超时，验证稳定版凭据的获取与使用；完成平台的授权用户信息变更、违规处罚通知回放。按签名指南为支持加密的接口建立往返测试。 |
| 2 · 触达、客服与内容安全 | 44 | 0 | 用凭据获取小程序码并验证图片字节，回放订阅消息发送与错误响应；验证客服临时素材上传、下载，分别检查文本和多媒体内容安全接口的响应。 |
| 3 · 云开发、运营与广告 | 74 | 0 | 回放云开发的数据导出及状态查询、访问趋势查询和设备激活；对照微信广告详情验证 4 个入口的参数位置与 HTTP 方法。 |
| 4 · 物流与配送 | 77 | 23 | 分商户与运力方验证下单、查询、取消和轨迹更新。回放物流助手 17 个事件（运力方 15、商户 2）和即时配送 6 个事件（运力方 5、商户 1），检查需即时应答的事件。 |
| 5 · 交易、门店与虚拟支付 | 102 | 3 | 按发货与保障、B2b、虚拟支付分批交付。回放发货状态查询、退款及退款查询、签名扣款请求与账单下载；覆盖付费管理的两个告警和交易保障的差评通知。 |
| 6 · 短剧、小说与直播 | 102 | 4 | 短剧覆盖分片上传、确认与审核回调，小说覆盖章节上传及作品提审，直播覆盖商品提审与直播间管理。回放短剧的上传完成、审核状态事件及直播的两种长期订阅事件。 |
| 7 · 城市服务与身份核验 | 20 | 0 | 回放城市服务消息、附近小程序地点管理、学生身份查询、SOTER 签名验证、人脸核身会话及结果查询；核对红包封面接口的授权条件。 |
| **合计** | **437** | **32** | 另核对 91 个索引页及 1 页签名指南。 |

### 首个可交付接口

计划入口为 `client.user_login.code2session(js_code)`。它向 `GET /sns/jscode2session` 发送查询参数 `appid`、`secret`、`js_code` 和固定的 `grant_type=authorization_code`。成功时保留 `openid`、`session_key` 及微信按条件返回的 `unionid`。此调用独立于全局凭据获取。[登录凭证校验](https://developers.weixin.qq.com/miniprogram/dev/server/API/user-login/api_code2session.md)

首批合并以以下离线测试为准。

1. 从公开入口导入客户端，注入 `httpx.MockTransport`，在 `token_store` 中预置 token。调用登录方法后，断言查询串只有上述四项且请求体为空。分别回放带和不带 `unionid` 的成功响应。
2. 回放无效 code（`errcode=40029`）并检查 `WeChatAPIError.code`。为消耗一次性 code 的 GET 补上按接口关闭重试的处理；即使配置了 `max_retries`，遇到读取超时或 503 也只发送一次，抛出 `WeChatTransportError`。
3. 另行回放 `client.mp_access_token.getstableaccesstoken(...)`。验证 `POST /cgi-bin/stable_token` 的 JSON、跳过默认 token 注入、默认普通刷新，以及返回的 `expires_in`。将取得的 token 用于该阶段的手机号接口，验证客户端在业务请求前自动装填 token。[稳定版凭据](https://developers.weixin.qq.com/miniprogram/dev/server/API/mp-access-token/api_getstableaccesstoken.md) · [获取手机号](https://developers.weixin.qq.com/miniprogram/dev/server/API/user-info/phone-number/api_getphonenumber.md)

## 各阶段的主动调用范围

目录按源清单保留大小写。每个目录涵盖其下全部子目录和接口页，数量按普通文档页计算。

| 阶段 | 能力 | 官方目录 | 入口数 |
| ---: | --- | --- | ---: |
| 1 | 接口调用凭证 | `API/mp-access-token` | 2 |
| 1 | OpenAPI 管理 | `API/openApi-mgnt` | 8 |
| 1 | 小程序登录 | `API/user-login` | 3 |
| 1 | 用户信息、网络与手机号 | `API/user-info` | 5 |
| 2 | 小程序码与小程序链接 | `API/qrcode-link` | 9 |
| 2 | 小程序客服 | `API/kf-mgnt` | 14 |
| 2 | 微信客服 | `API/kf-work` | 3 |
| 2 | 动态消息与订阅消息 | `API/mp-message-management` | 13 |
| 2 | 用工关系 | `API/laboruse` | 2 |
| 2 | 小程序安全 | `API/sec-center` | 3 |
| 3 | 数据分析 | `API/data-analysis` | 11 |
| 3 | 运维中心 | `API/operation` | 10 |
| 3 | 硬件设备 | `API/hardware-device` | 9 |
| 3 | 插件管理 | `API/plugin-management` | 2 |
| 3 | 云开发 | `API/cloudbase` | 26 |
| 3 | 图像处理与文字识别 | `API/img-ocr` | 9 |
| 3 | 微信服务市场 | `API/wx-service-market` | 2 |
| 3 | 微信搜一搜 | `API/wxsearch` | 1 |
| 3 | 广告数据与数据源 | `ad` | 4 |
| 4 | 物流助手 | `API/express` | 22 |
| 4 | 即时配送 | `API/immediate-delivery` | 15 |
| 4 | 微信物流服务（含 `freight` 的 11 项） | `API/weixin-express` | 40 |
| 5 | 付费管理 | `API/charge` | 2 |
| 5 | 小程序交易管理服务 | `API/order_shipping` | 12 |
| 5 | 交易保障 | `API/transaction-guarantee` | 16 |
| 5 | B2b 门店助手 | `API/B2b` | 34 |
| 5 | 虚拟支付 | `API/VirtualPayment` | 38 |
| 6 | 短剧媒资管理 | `API/minidrama` | 32 |
| 6 | 短剧播放器 | `API/dramaOthersAPI` | 9 |
| 6 | 小说作品管理 | `API/novel` | 23 |
| 6 | 小程序直播 | `API/livebroadcast` | 38 |
| 7 | 城市服务 | `API/cityservice` | 11 |
| 7 | 附近小程序 | `API/nearby-poi` | 4 |
| 7 | 微信学生身份快速验证 | `API/student` | 1 |
| 7 | 生物认证 | `API/soter` | 1 |
| 7 | 微信人脸核身 | `API/face` | 2 |
| 7 | 微信红包封面 | `API/red-packet-cover` | 1 |

## 贯穿各阶段的契约与交付要求

- **凭据与签名。** 按接口记录全局 token、用户会话密钥或业务密钥的适用范围。调用方按 AppID 隔离 token 存储，按 `expires_in` 管理有效期。对官方标记支持且账号启用加密的接口，验证先加密后签名、先验签后解密，并覆盖被篡改的响应。虚拟支付另按接口验证 `signature`、`pay_sig` 与实际发送的请求体。用占位密钥检查异常堆栈与样例输出。[签名加密指南](https://developers.weixin.qq.com/miniprogram/dev/server/getting_started/api_signature.md) · [虚拟支付余额查询](https://developers.weixin.qq.com/miniprogram/dev/server/API/VirtualPayment/api_query_user_balance.md)
- **HTTP 契约。** 每个入口记录官方双链接、英文名、对象方法、HTTP 方法与路径、凭据、参数位置、响应类型、适用账号及测试用例。以对应详情的 HTTPS 章节和请求示例为依据。广告页缺少完整参数表时追溯其链接的微信广告文档。对照现有公众号及服务号实现，只复用已核实相同的请求与响应处理。[广告数据源查询](https://developers.weixin.qq.com/miniprogram/dev/server/ad/Advertising_data_source_query.md)
- **响应与重试。** 从公开方法测试 JSON、multipart、文件字节，以及文件接口返回 JSON 错误的情形。区分微信业务错误、HTTP 失败和响应解析失败。对下单、退款、提现、额度重置等操作模拟超时，核对发送次数；需要恢复时按接口提供的业务单号或任务 ID 查询状态。
- **回调。** 每个事件记录接收角色、事件标识、载荷、验签或解密条件、应答字段。以物流下单 `add_waybill` 为例，用同一 `OrderID` 重放两次，示例处理器应返回同一运单号，并在应答中带回请求的 `Token`。另测未知事件与签名错误。[请求下单事件](https://developers.weixin.qq.com/miniprogram/dev/server/event_push/express/provider/Request_an_order_event.md)
- **发布验收。** 每阶段交付对应分组、离线契约样例与可运行示例。最终将清单路径集合与测试覆盖集合逐项比对，核对全部 437 个主动调用和 32 个事件，并检查 docstring 的官方英文名、空行、中文用途及双链接。运行 `uv run pytest`、`uv run ruff check .`、`uv build`，从 wheel 导入客户端并运行登录示例。实号联调另行记录账号权限、场景与结果。
