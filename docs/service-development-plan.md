# 微信服务号 SDK 开发计划

目标是在 `wechat_sdk.official_account.OfficialAccountClient` 中接入微信服务号的服务端 HTTPS API。首个可交付场景是用服务号凭据发送模板消息并取得消息 ID。随后补齐内容运营、用户管理、数据统计和行业接口。覆盖范围以 2026 年 11 月 25 日核对的官方索引为准，共 **19 类能力、42 个末级分组、209 个文档入口**，对应 **196 条不同的 HTTP 请求路径**。[官方 Markdown 索引](https://developers.weixin.qq.com/doc/service/api/index.md) · [官方 HTML 导航](https://developers.weixin.qq.com/doc/service/api/)

## 实施结果

五个阶段均已接入 `OfficialAccountClient`。离线验收从公开入口回放全部 209 组请求与响应，同时检查每个方法的 HTML、Markdown 双链接。订阅号和服务号共用契约相同的请求实现。[公众号客户端](../src/wechat_sdk/official_account/client.py) · [离线路由清单](../tests/fixtures/service_routes.txt) · [验收测试](../tests/test_official_account.py)

模板消息示例通过 `httpx.MockTransport` 运行。实号联调尚未执行，认证、关联小程序、就医助手和行业专项权限仍需使用具备相应权限的服务号确认。[可运行的示例](../examples/official_account.py)

## 客户端入口

订阅号与服务号均使用 `from wechat_sdk.official_account import OfficialAccountClient`。各分组共用同一客户端、连接池和凭据存储，兼容 Python 3.9 及以上版本。

- 公开方法按服务号 HTML 导航挂载。去掉文件名的 `api_` 前缀和扩展名，例如 `notify/template/api_sendtemplatemessage.md` 对应 `client.notify.template.sendtemplatemessage(...)`。Python 模块使用小写命名，官方目录 `invoice/FiscalReceipt` 映射为 `client.invoice.fiscal_receipt`，文档链接保留原大小写。
- 对重叠接口逐项比对 HTTP 方法、参数位置、编码、返回值和权限。契约一致的部分复用已有实现，服务号方法附自己的文档和账号要求。例如服务号 JS-SDK 的入口是 `client.webdev.jssdk.getticket`。群发和素材的正文图片上传分别保留入口，发票报销与自助打印也分别可调用。[JS-SDK 票据](https://developers.weixin.qq.com/doc/service/api/webdev/jssdk/api_getticket.md) · [发票报销](https://developers.weixin.qq.com/doc/service/api/invoice/reimburser/api_invoicebxgetinvoice.md) · [电子发票自助打印](https://developers.weixin.qq.com/doc/service/api/invoice/reimbursement/api_invoicebxgetinvoice.md)

## 实施阶段与验收

| 阶段 | 交付范围 | 完成条件 |
| --- | --- | --- |
| 1 · 凭据与网页授权（15 项） | 基础接口、调用额度管理、网页 OAuth、JS-SDK 票据 | 通过 Mock 获取稳定版全局凭据，再用授权码换取用户凭据并读取用户资料。预置全局 token 时，检查四个 OAuth 请求的查询串，验证两种凭据各自的作用域。 |
| 2 · 消息与二维码（32 项） | 先实现模板消息的端到端示例，再接入群发、订阅通知、一次性订阅、自动回复和服务号二维码 | 单测分别比对三类通知的路径与载荷。用 OpenID 列表群发后按消息 ID 查询状态。二维码测试覆盖临时和永久场景，以及已关联小程序时的跳转规则。 |
| 3 · 内容、用户与客服（68 项） | 菜单、素材、草稿、发布、留言、用户、客服 | 贯通素材上传、创建草稿、提交发布、凭发布 ID 查询状态。验证用户列表翻页、客服会话、媒体下载及错误响应。模拟菜单删除超时，断言只发出一次请求。 |
| 4 · 统计、智能接口与门店（46 项） | 数据统计、翻译与语音识别、OCR、图像处理、门店小程序、就医助手 | 对照文档验证统计起止日期、图像上传和语音识别结果查询。为历史统计接口标注替代方法，为就医助手注明账号适用情况待实号确认。 |
| 5 · 发票、非税缴费与一物一码（48 项） | 六组发票接口、非税缴费、一物一码 | 用样例核对 PDF 上传、报销状态更新、缴费下单与退款。验证对账单的 CSV 成功响应及 JSON 错误响应，回放二维码申请完成后按区间下载码包的流程。 |

阶段 1 提供后续分组共用的调用和测试基础。模板消息可在阶段 2 内先行验收。阶段 3 和 4 可按分组复用订阅号实现，阶段 5 的实号联调取决于对应行业权限。SDK 本期交付以服务端主动调用为界，浏览器获取授权码、微信回调接收及业务侧状态处理由接入应用承接。

### 首个调用示例的契约

计划先交付 `client.base.getstableaccesstoken()` 和 `client.notify.template.sendtemplatemessage(touser, template_id, data, *, url=None, miniprogram=None, client_msg_id=None)`。前者通过 `POST /cgi-bin/stable_token` 获取全局凭据，默认使用普通刷新模式。后者面向已认证且已选用模板的服务号，通过 `POST /cgi-bin/message/template/send` 将全局凭据放入查询串，将接收人 OpenID、模板 ID 和模板字段值放入 JSON。保留成功响应中的 `msgid`，调用方可据此关联后续送达结果。[稳定版凭据](https://developers.weixin.qq.com/doc/service/api/base/api_getstableaccesstoken.md) · [发送模板消息](https://developers.weixin.qq.com/doc/service/api/notify/template/api_sendtemplatemessage.md)

首例验收使用注入的 `httpx.MockTransport`，断言两次请求的方法、路径、查询串、JSON 字段和返回值。发送接口另测客户端自动装填凭据、非零 `errcode` 抛出 `WeChatAPIError`、启用重试后遇到 503 仍只发送一次。订阅通知和一次性订阅消息使用各自的模板和发送路径，分别准备样例。[发送订阅通知](https://developers.weixin.qq.com/doc/service/api/notify/notify/api_sendnewsubscribemsg.md) · [发送一次性订阅消息](https://developers.weixin.qq.com/doc/service/api/notify/subscribe/api_templatesubscribe.md)

## 接口范围

每行列出 `client` 下的对象及其末级分组，括号内是该分组的文档入口数。Markdown 索引在多个栏目引用了同一页面，HTML 导航保留了各自的目录。按导航验收 209 个公开方法，按 HTTP 契约组织请求实现。[官方索引](https://developers.weixin.qq.com/doc/service/api/index.md) · [官方分组导航](https://developers.weixin.qq.com/doc/service/api/)

| 阶段 | 能力 | SDK 对象与分组 | 入口数 |
| --- | --- | --- | ---: |
| 1 | 基础接口 | `base` | 5 |
| 1 | OpenAPI 管理 | `apimanage` | 5 |
| 1 | 网页开发 | `webdev` 下的 `access`（4）、`jssdk`（1） | 5 |
| 2 | 基础消息与订阅通知 | `notify` 下的 `message`（9）、`template`（7）、`notify`（7）、`subscribe`（1）、`autoreplies`（1） | 25 |
| 2 | 服务号二维码 | `qrcode` 下的 `qrcodejump`（4）、`qrcodes`（1）、`shorten`（2） | 7 |
| 3 | 自定义菜单 | `custommenu` | 7 |
| 3 | 客服消息 | `customer` 下的 `servicermanage`（7）、`messctrl`（5）、`message`（3） | 15 |
| 3 | 素材管理 | `material` 下的 `permanent`（6）、`temporary`（3） | 9 |
| 3 | 草稿管理和商品卡片 | `draftbox` 下的 `draftmanage`（7）、`shop`（1） | 8 |
| 3 | 留言管理 | `leaving` | 8 |
| 3 | 发布能力 | `public` | 5 |
| 3 | 用户管理 | `usermanage` 下的 `tag`（8）、`userinfo`（7）、`changeopenid`（1） | 16 |
| 4 | 数据统计 | `wedata` 下的 `user`（2）、`news`（10）、`mess`（7）、`api`（2） | 21 |
| 4 | 智能接口 | `openpoc` 下的 `ai`（3）、`ocr`（7）、`image`（2） | 12 |
| 4 | 微信门店 | `stores.miniapp` | 12 |
| 4 | 微信就医助手 | `medicalassistant` | 1 |
| 5 | 微信发票 | `invoice` 下的 `auth`（5）、`platform`（6）、`reimburser`（4）、`name`（3）、`reimbursement`（4）、`fiscal_receipt`（10） | 32 |
| 5 | 微信非税缴费 | `nontaxpay` | 10 |
| 5 | 微信“一物一码” | `onecode` | 6 |
| | **合计** | **42 个末级分组** | **209** |

## 需要单独处理的契约

- **凭据与重试。** 客户端在业务请求前自动装填账号凭据，并按 `expires_in` 续取自动获取的凭据。网页授权换取或刷新成功后，客户端按 AppID 和 OpenID 保存用户凭据。校验凭据和读取用户资料时，调用方传入 OpenID。为消耗授权码的 GET 兑换请求关闭自动重试，验证网络异常的 traceback 中不会出现 AppSecret、授权码或 token。[换取网页授权凭证](https://developers.weixin.qq.com/doc/service/api/webdev/access/api_snsaccesstoken.md) · [刷新用户凭证](https://developers.weixin.qq.com/doc/service/api/webdev/access/api_snsrefreshtoken.md) · [获取授权用户信息](https://developers.weixin.qq.com/doc/service/api/webdev/access/api_snsuserinfo.md)
- **文件与响应。** 发票 PDF 使用 multipart 字段 `pdf`，成功后取 `s_media_id`。非税对账单成功时返回 CSV，计划按原始字节交给调用方，新增该接口专用的文本下载处理，覆盖 `text/plain`、`text/csv` 及 JSON 错误。二维码包下载则需保留 JSON 中的 `buffer`，由接入方按文档进行 Base64 解码和解密。[上传发票 PDF](https://developers.weixin.qq.com/doc/service/api/invoice/platform/api_invoiceplatformsetpdf.md) · [下载缴费对账单](https://developers.weixin.qq.com/doc/service/api/nontaxpay/api_nontaxdownloadbill.md) · [下载二维码包](https://developers.weixin.qq.com/doc/service/api/onecode/api_intp_marketcode_applycodedownload.md)
- **账号权限。** 每个方法记录详情页列出的认证、申请或业务条件。扫码跳转小程序需要先关联小程序，OpenID 转换只在账号迁移后的限定窗口可用，一物一码需要申请，就医助手的账号范围由微信按实际调用确定。专项权限在对应阶段单独联调并记录结果。[二维码规则](https://developers.weixin.qq.com/doc/service/api/qrcode/qrcodejump/api_qrcodejumpget.md) · [迁移后转换 OpenID](https://developers.weixin.qq.com/doc/service/api/usermanage/changeopenid/api_changeopenid.md) · [一物一码申请](https://developers.weixin.qq.com/doc/service/api/onecode/api_intp_marketcode_applycode.md) · [就医助手](https://developers.weixin.qq.com/doc/service/api/medicalassistant/api_cityservice_sendchannelmsg.md)
- **历史接口。** `draft_switch` 已废弃，`uploadnewsmsg` 已升级为草稿箱。保留对应目录入口并在方法文档标注状态，内容示例从新增草稿开始。对已停更的图文统计方法，按阅读、分享、概况或明细指标注明替代入口。[草稿箱开关](https://developers.weixin.qq.com/doc/service/api/draftbox/draftmanage/api_draft_switch.md) · [旧图文上传](https://developers.weixin.qq.com/doc/service/api/notify/message/api_uploadnewsmsg.md) · [图文统计迁移说明](https://developers.weixin.qq.com/doc/service/api/wedata/news/api_getarticlesummary.md)

## 交付检查

1. 每阶段补充服务号接口清单和离线路由样例。每个入口能追溯到官方详情页、公开方法、HTTP 方法与路径、凭据、请求和响应样例。官方参数表与示例有出入时，在样例旁记录所选契约和依据。
2. 从 `OfficialAccountClient` 的公开方法执行契约测试，覆盖 JSON、文件上传下载、错误码和重试。发布、群发与退款用 Mock 验证提交次数。共享实现的变更同时运行订阅号现有测试。
3. 随阶段更新 README 和服务号调用示例。最终核对 42 个分组及 209 个方法，运行 `uv run pytest`、`uv run ruff check .` 和 `uv build`，从构建后的 wheel 导入 `OfficialAccountClient` 并执行首个 Mock 示例。实号联调记录注明验证过的账号权限和场景，方便使用者判断适用范围。
