# 微信公众号服务端 SDK 开发计划

在 `wechat_sdk.official_account` 中实现公众号服务端 HTTPS 接口。以官方 `index.md` 建立接口清单，用 HTML 导航核对目录归属，逐个以 `api_*.md` 核对请求方式、参数、响应、错误码和适用账号。以 2026 年 11 月 25 日的索引为基线，共 28 个目录、135 个接口文档入口。覆盖量按文档入口计算，同一 HTTP 路径出现在不同目录时分别保留调用入口。 [官方 Markdown 索引](https://developers.weixin.qq.com/doc/subscription/api/index.md) · [官方 HTML 导航](https://developers.weixin.qq.com/doc/subscription/api/)

## 目录与对象

取文档地址在 `/doc/subscription/api/` 之后的相对路径。最后一级目录映射为 Python 模块，其上各级映射为包。方法名取文件名去掉 `api_` 和扩展名后的部分，保留原有拼写和下划线。每个模块定义一个继承 `BaseWeChatAPI` 的接口类，由 `OfficialAccountClient` 按相同的层级挂载对象。各组共用同一个客户端实例。

| 官方 Markdown 相对路径 | SDK 模块 | 对象方法 |
| --- | --- | --- |
| `notify/message/api_uploadimage.md` | `api/notify/message.py` | `client.notify.message.uploadimage(...)` |
| `material/permanent/api_uploadimage.md` | `api/material/permanent.py` | `client.material.permanent.uploadimage(...)` |
| `draftbox/draftmanage/api_draft_add.md` | `api/draftbox/draftmanage.py` | `client.draftbox.draftmanage.draft_add(...)` |
| `base/api_getstableaccesstoken.md` | `api/base.py` | `client.base.getstableaccesstoken(...)` |

模块路径相对于 `src/wechat_sdk/official_account/`。中间目录提供 `__init__.py`，例如 `api/wedata/api.py` 对应 `client.wedata.api`。统一客户端的入口为 `from wechat_sdk.official_account import OfficialAccountClient`。

## 接口分组

| 能力 | 模块 | 文档入口数 |
| --- | --- | ---: |
| 基础接口 | `api/base.py` | 5 |
| OpenAPI 管理 | `api/apimanage.py` | 5 |
| 自定义菜单 | `api/custommenu.py` | 7 |
| 基础消息 | `api/notify/message.py` | 8 |
| 一次性订阅消息 | `api/notify/subscribe.py` | 1 |
| 自动回复 | `api/notify/autoreplies.py` | 1 |
| 永久素材 | `api/material/permanent.py` | 6 |
| 临时素材 | `api/material/temporary.py` | 3 |
| 草稿管理 | `api/draftbox/draftmanage.py` | 7 |
| 商品卡片 | `api/draftbox/shop.py` | 1 |
| 留言管理 | `api/leaving.py` | 8 |
| 发布能力 | `api/public.py` | 5 |
| 用户标签 | `api/usermanage/tag.py` | 8 |
| 用户信息 | `api/usermanage/userinfo.py` | 7 |
| OpenID 转换 | `api/usermanage/changeopenid.py` | 1 |
| 客服账号 | `api/customer/servicermanage.py` | 7 |
| 客服会话 | `api/customer/messctrl.py` | 5 |
| 客服消息 | `api/customer/message.py` | 3 |
| 用户数据 | `api/wedata/user.py` | 2 |
| 图文数据 | `api/wedata/news.py` | 10 |
| 消息数据 | `api/wedata/mess.py` | 7 |
| 接口数据 | `api/wedata/api.py` | 2 |
| JS-SDK 票据 | `api/webdev/js.py` | 1 |
| 翻译与语音识别 | `api/openpoc/ai.py` | 3 |
| OCR | `api/openpoc/ocr.py` | 7 |
| 图像处理 | `api/openpoc/image.py` | 2 |
| 微信门店 | `api/stores/miniapp.py` | 12 |
| 微信就医助手 | `api/medicalassistant.py` | 1 |
| **合计** | **28 个模块** | **135** |

[模块分组与接口清单](https://developers.weixin.qq.com/doc/subscription/api/index.md)

### 旧接口与替代入口

以下入口计入 135 个文档入口。各阶段在方法文档中标注官方状态，新接入示例使用表中的替代方案。

| SDK 入口 | 官方状态 | 新接入方式 |
| --- | --- | --- |
| `draftbox.draftmanage.draft_switch` | 已废弃 | 直接使用草稿和发布接口，跳过设置或查询开关的步骤。[草稿箱开关说明](https://developers.weixin.qq.com/doc/subscription/api/draftbox/draftmanage/api_draft_switch.md) |
| `notify.message.uploadnewsmsg` | 官方说明已升级为草稿箱 | 使用 `draftbox.draftmanage.draft_add` 创建草稿。[旧图文上传](https://developers.weixin.qq.com/doc/subscription/api/notify/message/api_uploadnewsmsg.md) · [新增草稿](https://developers.weixin.qq.com/doc/subscription/api/draftbox/draftmanage/api_draft_add.md) |
| `wedata.news` 下的 `getarticlesummary`、`getarticletotal`、`getuserread`、`getuserreadhour`、`getusershare`、`getusersharehour` | 这 6 个入口已停止维护 | 按所需指标选择同组的 `getarticleread`（每日阅读）、`getarticleshare`（每日分享）、`getbizsummary`（账号概况）或 `getarticletotaldetail`（发表内容明细）。迁移时核对时间粒度和统计口径。[官方迁移说明](https://developers.weixin.qq.com/doc/subscription/api/wedata/news/api_getarticlesummary.md) |

## 首个接口

在 `api/notify/message.py` 的 `MessageAPI` 中实现 `uploadimage(media)`。调用 `POST /cgi-bin/media/uploadimg`，将凭据放在查询参数 `access_token`，将 JPG 或 PNG 文件放入 multipart 字段 `media`。图片须小于 1 MB，成功时返回包含 `url` 的响应模型。对文件路径由 SDK 打开并关闭文件，对调用方传入的二进制文件对象由调用方管理。自动生成 multipart boundary。 [基础消息上传图片契约](https://developers.weixin.qq.com/doc/subscription/api/notify/message/api_uploadimage.md)

官方 `index.md` 在群发消息和永久素材两组都链接到了永久素材目录。HTML 导航保留了群发消息目录的独立入口，与永久素材目录下的接口 Markdown 内容一致。SDK 保留两个 `uploadimage` 方法并共用上传实现。上传永久素材的 `addmaterial` 按其独立契约实现。 [官方 Markdown 索引](https://developers.weixin.qq.com/doc/subscription/api/index.md) · [群发消息目录的上传图片契约](https://developers.weixin.qq.com/doc/subscription/api/notify/message/api_uploadimage.md) · [永久素材目录的上传图片契约](https://developers.weixin.qq.com/doc/subscription/api/material/permanent/api_uploadimage.md)

计划中的调用方式如下。

```python
from os import environ
from pathlib import Path

from wechat_sdk.official_account import OfficialAccountClient

with OfficialAccountClient(
    app_id=environ["WECHAT_APP_ID"], secret_id=environ["WECHAT_APP_SECRET"]
) as client:
    result = client.notify.message.uploadimage(Path("article.jpg"))
    image_url = result["url"]
```

## 实施顺序

| 阶段 | 交付范围 | 验收点 |
| --- | --- | --- |
| 1. 基础与首个接口 | `base`、`apimanage` 和 `notify.message.uploadimage` | 验证查询参数、JSON 和 multipart。用已有 token 的客户端获取普通和稳定版凭据，验证跳过注入。按下文契约验收 AppSecret 重置额度和失败时的异常堆栈。 |
| 2. 内容与消息 | `material`、`draftbox`、`public`、`leaving` 和 `notify` 的其余方法 | 用 Mock 验证素材上传、草稿创建、发布任务提交及状态查询。覆盖二进制、下载地址和 JSON 错误响应。 |
| 3. 运营与用户 | `custommenu`、`usermanage`、`customer` | 覆盖菜单结构、分页与游标、用户标签、客服头像上传及客服发送。启用重试后，模拟菜单删除返回 503 或读取超时，分别断言仅发送一次。 |
| 4. 数据与行业接口 | `wedata`、`webdev`、`openpoc`、`stores`、`medicalassistant` | 回放语音上传和银行卡 OCR 的字符串成功码，验证返回原始字典。核对新旧统计方法、账号权限、配额及全部文档入口。 |

发布提交成功后，以 `client.public.freepublish_get(...)` 查询任务状态。消息回调的接收、验签、解密和路由属于独立的回调开发工作，当前计划覆盖官方索引列出的 HTTPS 调用。 [发布草稿](https://developers.weixin.qq.com/doc/subscription/api/public/api_freepublish_submit.md) · [发布状态查询](https://developers.weixin.qq.com/doc/subscription/api/public/api_freepublish_get.md)

## 传输与凭据

- 保持同步调用和 Python 3.9 兼容。复用 `BaseWeChatClient`、`httpx.Client` 注入及现有错误类型。JSON 接口按数值判断 `errcode`。整数 `0` 和字符串 `"0"` 均成功，返回响应模型并保留原始状态码。遇到非零整数或其字符串形式时抛出 `WeChatAPIError`，其 `code` 为整数。[语音上传成功示例](https://developers.weixin.qq.com/doc/subscription/api/openpoc/ai/api_addvoicetorecofortext.md) · [银行卡 OCR 成功示例](https://developers.weixin.qq.com/doc/subscription/api/openpoc/ocr/api_bankcardocr.md)
- HTTP 和响应协议错误抛出 `WeChatTransportError`。HTTP 失败保留状态码，网络失败保留异常类别。用占位凭据模拟 HTTP 503 和带完整 URL 的传输异常，检查格式化后的完整 traceback，确保其中没有 `secret`、`appsecret` 或 `access_token` 的值。
- 客户端在业务请求前从 `token_store` 读取凭据或自动获取稳定版凭据。多账号调用分别使用各自的存储。普通凭据、稳定版凭据以及 AppSecret 重置额度请求使用各自的认证参数，并跳过默认 token 注入。稳定版强制刷新由调用方显式触发。 [普通凭据](https://developers.weixin.qq.com/doc/subscription/api/base/api_getaccesstoken.md) · [稳定版凭据](https://developers.weixin.qq.com/doc/subscription/api/base/api_getstableaccesstoken.md) · [AppSecret 重置额度](https://developers.weixin.qq.com/doc/subscription/api/apimanage/api_clearquotabyappsecret.md)
- 为素材下载增加按接口启用的响应处理。文件响应返回 `bytes`，微信返回的下载地址或图文元数据保留为字典，JSON 错误仍用统一异常。接口方法的文档明确列出可能的返回类型。 [获取临时素材](https://developers.weixin.qq.com/doc/subscription/api/material/temporary/api_getmedia.md) · [获取永久素材](https://developers.weixin.qq.com/doc/subscription/api/material/permanent/api_getmaterial.md) · [获取高清语音素材](https://developers.weixin.qq.com/doc/subscription/api/material/temporary/api_gethdvoice.md)
- 对只读 GET/HEAD，沿用现有传输错误和 502、503、504 的重试规则。`GET /cgi-bin/menu/delete` 会删除默认菜单及全部个性化菜单，即使启用重试也只发送一次。发布、群发、上传和额度重置的 POST 请求同样只提交一次。[删除自定义菜单](https://developers.weixin.qq.com/doc/subscription/api/custommenu/api_deletemenu.md)

### 使用 AppSecret 重置额度

官方参数表将 `appid` 和 `appsecret` 列在请求体，示例却把两项放进 URL。本计划采用参数表。向 `POST /cgi-bin/clear_quota/v2` 发送 `application/json`，请求体为 `{"appid": "...", "appsecret": "..."}`，查询串为空。调用传输层时传入 `inject_access_token=False`，跳过 `token_store`。此选择已按文档和 Mock 核查，真实账号调用会消耗清零次数。[官方参数表与请求示例](https://developers.weixin.qq.com/doc/subscription/api/apimanage/api_clearquotabyappsecret.md)

阶段 1 从 `client.apimanage.clearquotabyappsecret(...)` 发起 Mock 请求。在存储中预置 token，断言请求方法、路径、空查询串、Content-Type 和 JSON 的两个字段。返回 503 时断言仅收到一次请求。

## 验收

- 每个索引入口都能追溯到官方 Markdown、模块和对象方法。对照 HTTPS 契约核实请求方法、请求路径、查询参数、请求体及返回类型。随各阶段交付记录权限、文档歧义、已废弃或停止维护的状态，以及官方给出的替代入口。
- 使用 `httpx.MockTransport` 验证正常请求、微信错误码、凭据覆盖与跳过注入、multipart 文件内容、下载响应和请求失败。群发、发布、删除及额度重置通过 Mock 验收。
- 每阶段更新调用示例。交付时运行 `uv run pytest`、`uv run ruff check .` 和 `uv build`，并从构建产物验证公众号客户端的导入路径和对象入口。

## 实施记录

四个阶段的 135 个方法均已接入 `OfficialAccountClient`。每个方法的 docstring 提供官方 HTML 与 Markdown 链接，标注对应的账号权限；历史接口的 docstring 列出替代入口。[分阶段调用示例](../examples/official_account.py) · [135 项离线请求样例](../tests/fixtures/subscription_routes.txt)

除上文记录的上传图片和 AppSecret 额度重置外，以下接口的官方参数表与示例也有差异。

| 方法 | SDK 采用的请求格式 |
| --- | --- |
| `customer.message.getmsglist`、`wedata.api.getinterfacesummaryhour` | 参数表写作无请求体，SDK 依照示例在 JSON 中传入消息时间、游标与条数，或统计起止日期。 |
| `stores.miniapp.getwxastoreauditinfo` | 官方列为 GET，示例省略审核单 ID。默认发送无请求体的 GET，显式传入的 `audit_id` 按参数表置于 JSON 请求体。 |
| `usermanage.changeopenid.changeopenid`、`stores.miniapp.addentityshop` | `openid_list` 和 `qualification_list` 的参数表标作数组，示例使用字符串。两种输入均可传入，SDK 保留调用方选择的 JSON 类型。 |
| `openpoc.ocr`、`openpoc.image` | 按说明支持 `img_url` 查询参数和 multipart 文件字段 `img`。使用图片地址时可省略文件。裁剪比例 `ratios` 使用 multipart 文本字段。 |
| `openpoc.ai.translatecontent` | 官方标注原文为 UTF-8、最大 600 字节，示例仅展示 URL。SDK 以 UTF-8 原文作为请求体，源语言和目标语言放在查询串。 |

验收通过 Mock 比对 HTTP 方法、路径、查询参数和请求体，并回放上传、下载、错误与重试。账号实际授权及实时可用额度由微信决定，可通过 `apimanage.getapiquota` 查询指定路径的额度。
