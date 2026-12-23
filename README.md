# wechat-sdk-python
[![PyPI version](https://badge.fury.io/py/wechat-sdk-python.svg)](https://badge.fury.io/py/wechat-sdk-python)
[![Download count](https://img.shields.io/pypi/dm/wechat-sdk-python)](https://img.shields.io/pypi/dm/wechat-sdk-python)

用于在 Python 服务端同步或异步调用微信 API 的 SDK，支持 Python 3.9 及以上版本。

## 安装

使用 pip 从 PyPI 安装：

```bash
python -m pip install wechat-sdk-python
```

## 快速开始

Client 管理账号凭据和 HTTP 连接。调用业务接口时，从对应模块导入 API 类，将该账号的 Client 传给构造函数，再通过 API 实例调用方法。同一账号的多个 API 实例可以共用一个 Client。

例如，旧版通过 `client.user_login` 调用小程序登录的代码，升级后从 `wechat_sdk_python.miniapp.api.user_login` 导入 `UserLoginAPI`，用 `UserLoginAPI(client)` 获取登录接口实例。

下面的示例从环境变量 `WECHAT_APP_ID` 和 `WECHAT_APP_SECRET` 读取小程序凭据，从 `WECHAT_LOGIN_CODE` 读取前端 `wx.login()` 返回的一次性凭证。

```python
from os import environ

from wechat_sdk_python.miniapp import MiniAppClient
from wechat_sdk_python.miniapp.api.user_login import UserLoginAPI

with MiniAppClient(
    app_id=environ["WECHAT_APP_ID"], secret_id=environ["WECHAT_APP_SECRET"]
) as client:
    login = UserLoginAPI(client)
    session = login.code_to_session(environ["WECHAT_LOGIN_CODE"])
    open_id = session.open_id
    session_key = session.session_key
```

## 异步调用

小程序、公众号、视频号、微信小店和企业微信共用同一套调用方式。沿用对应的 Client，将资源的导入路径从 `api` 改为 `aio_api`，再用 `await` 调用同名方法。参数、响应模型和微信异常与同步接口一致。下面的登录脚本使用与快速开始相同的环境变量。

```python
import asyncio
from os import environ

from wechat_sdk_python.miniapp import MiniAppClient
from wechat_sdk_python.miniapp.aio_api.user_login import UserLoginAPI


async def login(js_code: str):
    async with MiniAppClient(
        app_id=environ["WECHAT_APP_ID"], secret_id=environ["WECHAT_APP_SECRET"]
    ) as client:
        return await UserLoginAPI(client).code_to_session(js_code)


if __name__ == "__main__":
    session = asyncio.run(login(environ["WECHAT_LOGIN_CODE"]))
    print(session.open_id)
```

在 Web 服务中，同一账号的多个协程可以在同一事件循环内复用一个 Client。SDK 默认按需创建 `httpx.AsyncClient` 连接池。用 `async with` 管理 Client，或在服务关闭时调用 `await client.aclose()`。

需要自定义连接时，通过 `async_http_client` 传入已有的 `httpx.AsyncClient`，由创建方负责关闭。仅传入同步 `http_client` 时，异步方法会在线程池中使用它发送请求。

| 支付协议 | Client | 异步资源入口 |
| --- | --- | --- |
| 微信支付 V2 | `PayV2Client` | `wechat_sdk_python.pay.v2.aio_api`，涉及商户双向 TLS 的接口可单独配置 `async_cert_http_client` |
| 微信支付 V3 | `PayV3Client` | `wechat_sdk_python.pay.aio_api`，服务商交易接口位于其 `partner.transactions` 子包 |
| x402 | `X402Client` | 从 `wechat_sdk_python.pay.aipay.aio_api.x402` 导入 `PreorderAPI` |

## 调用尚未封装的接口

调用尚未封装的 JSON 接口时，向对应客户端的 `request()` 传入 HTTP 方法和相对路径，用 `params=` 传查询参数，用 `json=` 传请求体。微信支付 V2 使用 `PayV2Client.request(..., data=业务字段)` 生成签名 XML。[各协议的调用方式](https://github.com/tiyee/wechat-sdk-python/blob/master/docs/usage.md#调用尚未封装的接口)

下面以公众号查询用户标签为例，演示如何直接发起请求。将该公众号下用户的 OpenID 写入环境变量 `WECHAT_OPENID`。客户端会自动附加公众号的 `access_token`，检查微信错误码后，再将响应解析为 `UserTagsResponse`。

```python
from os import environ

from pydantic import Field

from wechat_sdk_python.core.models import BaseResponse
from wechat_sdk_python.core.responses import response_parser
from wechat_sdk_python.official_account import OfficialAccountClient


class UserTagsResponse(BaseResponse):
    tag_id_list: list[int] = Field(alias="tagid_list")


with OfficialAccountClient(
    app_id=environ["WECHAT_APP_ID"], secret_id=environ["WECHAT_APP_SECRET"]
) as client:
    result = client.request(
        "POST",
        "/cgi-bin/tags/getidlist",
        json={"openid": environ["WECHAT_OPENID"]},
        result_processor=response_parser(UserTagsResponse),
    )
    print(result.tag_id_list)
```

在协程中，对同一个接口使用 `await client.arequest(...)`。下面复用上例的响应模型，由 Client 获取凭据并校验响应。

```python
async def get_user_tags(client: OfficialAccountClient, open_id: str) -> list[int]:
    result = await client.arequest(
        "POST",
        "/cgi-bin/tags/getidlist",
        json={"openid": open_id},
        result_processor=response_parser(UserTagsResponse),
    )
    return result.tag_id_list
```

## 企业微信

企业自建应用使用 `WorkClient`。将企业 ID 写入环境变量 `CORPID`，将自建应用的 Secret 写入 `APP_SECRET`。客户端会自动获取并缓存 `access_token`。

下面的示例向一位成员发送文本消息。`AGENT_ID` 是同一应用的 AgentId，`USERID` 是该应用可见范围内成员的账号。

```python
from os import environ

from wechat_sdk_python.work import WorkClient
from wechat_sdk_python.work.api.message import MessageAPI

with WorkClient(app_id=environ["CORPID"], secret_id=environ["APP_SECRET"]) as client:
    result = MessageAPI(client).send(
        agent_id=int(environ["AGENT_ID"]),
        to_user=environ["USERID"],
        msg_type="text",
        text={"content": "这是一条来自自建应用的测试消息。"},
    )
    print(result.msg_id)
```

接入代开发应用、第三方应用、服务商、智能机器人或智能硬件时，按调用身份选择客户端。[各身份的凭据配置](https://github.com/tiyee/wechat-sdk-python/blob/master/docs/usage.md#企业微信) · [服务端接口与权限清单](https://github.com/tiyee/wechat-sdk-python/blob/master/docs/work-api.md)

接收企业微信推送时，用 `client.callback(token=..., encoding_aes_key=...)` 创建回调组件。通过 `callback.on(TextMessage)` 注册处理函数，向 `dispatch` 或 `await adispatch` 传入原始请求体和签名参数。第三方套件和硬件型号可以使用共享的 `ticket_store` 自动接收和更新票据。[回调接入与被动回复](https://github.com/tiyee/wechat-sdk-python/blob/master/docs/work-callback.md)

## 微信支付 V3 服务商收款

服务商用自己的 AppID、商户号、API 证书和私钥创建 `PayV3Client`，并配置微信支付公钥用于验签。同一个客户端可以为多个子商户收款。下单、查单和关单时，均传入原订单所属的子商户号 `sub_mch_id`。[客户端配置示例](https://github.com/tiyee/wechat-sdk-python/blob/master/docs/usage.md#微信支付)

以下服务端函数为子商户的小程序创建一笔 1.25 元的订单。`order_no` 是业务系统已保存的商户订单号，`sub_open_id` 是付款用户在该小程序 `sub_app_id` 下的 OpenID。将函数返回的参数交给小程序调用 `wx.requestPayment`。

```python
from wechat_sdk_python.pay import PayV3Client
from wechat_sdk_python.pay.api.partner.transactions.jsapi import JsapiAPI
from wechat_sdk_python.pay.frontend import PayFrontend


def create_miniapp_payment(
    client: PayV3Client, *, sub_mch_id, sub_app_id, sub_open_id, order_no, notify_url
):
    order = JsapiAPI(client).prepay(
        sub_mch_id=sub_mch_id,
        sub_app_id=sub_app_id,
        payer={"sub_openid": sub_open_id},
        description="商品",
        out_trade_no=order_no,
        amount={"total": 125},
        notify_url=notify_url,
    )
    return PayFrontend(client).payment(
        channel="miniapp", prepay_id=order.prepay_id, sub_app_id=sub_app_id
    )
```

各支付渠道从 `wechat_sdk_python.pay.api.partner.transactions` 下对应的模块导入。异步下单时，从 `wechat_sdk_python.pay.aio_api.partner.transactions.jsapi` 导入 `JsapiAPI`，在协程中调用 `await JsapiAPI(client).prepay(...)`。取得 `prepay_id` 后，仍用 `PayFrontend(client).payment(...)` 在本地生成调起参数。

| 支付渠道 | 模块 | 下单方法 | 如何使用结果 |
| --- | --- | --- | --- |
| 公众号、小程序 | `jsapi` | `JsapiAPI(client).prepay(...)` | 用 `prepay_id` 生成调起参数。在服务商自己的应用内支付时，下单传 `payer={"sp_openid": sp_open_id}`，调起签名使用服务商 AppID |
| App | `app` | `AppAPI(client).prepay(...)` | 用 `prepay_id` 生成调起参数。子商户 App 调起时，向 `PayFrontend(client).payment` 同时传入下单时的 `sub_app_id` 和 `sub_mch_id` |
| H5 | `h5` | `H5API(client).prepay(...)` | 跳转到返回的 `h5_url` |
| Native | `native` | `NativeAPI(client).prepay(...)` | 用返回的 `code_url` 生成收款二维码 |

### 查单与关单

四种渠道都使用 `OrderAPI`。查询时传入原订单的子商户号，以及商户订单号 `out_trade_no` 或微信支付订单号 `transaction_id`，两种订单号任选其一。

```python
from wechat_sdk_python.pay.api.partner.transactions.order import OrderAPI

orders = OrderAPI(client)
order = orders.get_order(sub_mch_id=sub_mch_id, out_trade_no=order_no)
print(order.trade_state)
```

业务取消一笔尚未支付的订单时，调用 `orders.close_order(sub_mch_id=sub_mch_id, out_trade_no=order_no)`。使用聚合入口 `PartnerTransactionsAPI(client)` 时，可通过其 `.order` 属性调用这两个方法。

### 支付通知

在 `notify_url` 对应的服务端处理器中，将原始请求头 `headers` 和请求体字节 `raw_body` 传给 `Notifications` 实例。客户端需配置服务商的 32 字节 `api_v3_key`。

```python
from wechat_sdk_python.pay.notifications import Notifications

notifications = Notifications(client)
event = notifications.parse(headers, raw_body, scenario="partner_payment")
```

验签解密后，从 `event.plaintext` 读取交易信息，核对原订单的子商户号、订单号、金额和币种。按通知 ID 幂等入账，事务提交后调用 `notifications.acknowledge()` 应答。[服务商接入示例](https://github.com/tiyee/wechat-sdk-python/blob/master/docs/pay.md#服务商代子商户收款)

## 使用文档

| 业务 | 接入说明 | 接口映射 |
| --- | --- | --- |
| 小程序 | [登录](https://github.com/tiyee/wechat-sdk-python/blob/master/docs/usage.md#登录) · [虚拟支付与账务签名](https://github.com/tiyee/wechat-sdk-python/blob/master/docs/usage.md#虚拟支付与账务签名) · [即时配送](https://github.com/tiyee/wechat-sdk-python/blob/master/docs/usage.md#即时配送) | [服务端接口](https://github.com/tiyee/wechat-sdk-python/blob/master/docs/miniapp-api.md#服务端接口) |
| 公众号 | [模板消息](https://github.com/tiyee/wechat-sdk-python/blob/master/docs/usage.md#发送模板消息) · [素材与网页授权](https://github.com/tiyee/wechat-sdk-python/blob/master/docs/usage.md#素材与网页授权) | [订阅号](https://github.com/tiyee/wechat-sdk-python/blob/master/docs/official-account-api.md#订阅号) · [服务号](https://github.com/tiyee/wechat-sdk-python/blob/master/docs/official-account-api.md#服务号) |
| 微信小店 | [角色选择与佣金单查询](https://github.com/tiyee/wechat-sdk-python/blob/master/docs/usage.md#微信小店接口) | [商家、达人、带货机构和供货商接口](https://github.com/tiyee/wechat-sdk-python/blob/master/docs/store-api-inventory.md) |
| 视频号 | [客户端与账号凭据](https://github.com/tiyee/wechat-sdk-python/blob/master/docs/usage.md#选择客户端) | [基础、直播、橱窗与本地生活接口](https://github.com/tiyee/wechat-sdk-python/blob/master/docs/channels-api-inventory.md) |
| 企业微信 | [自建、代开发、第三方及服务商配置](https://github.com/tiyee/wechat-sdk-python/blob/master/docs/usage.md#企业微信) | [服务端接口和权限](https://github.com/tiyee/wechat-sdk-python/blob/master/docs/work-api.md) |
| 微信支付与 x402 | [Native 下单](https://github.com/tiyee/wechat-sdk-python/blob/master/docs/usage.md#微信支付) · [服务商收款](#微信支付-v3-服务商收款) · [支付接入示例](https://github.com/tiyee/wechat-sdk-python/blob/master/docs/pay.md) | [支付接口与普通商户产品目录](https://github.com/tiyee/wechat-sdk-python/blob/master/docs/pay-api.md) |

各业务的导入方式见[客户端列表](https://github.com/tiyee/wechat-sdk-python/blob/master/docs/usage.md#选择客户端)。接入时可查阅[返回值与异常](https://github.com/tiyee/wechat-sdk-python/blob/master/docs/usage.md#返回值与异常)、[凭据与通信加密](https://github.com/tiyee/wechat-sdk-python/blob/master/docs/usage.md#凭据与通信加密)及[调用尚未封装的接口](https://github.com/tiyee/wechat-sdk-python/blob/master/docs/usage.md#调用尚未封装的接口)。

## 回调

- 小程序在创建 `MiniAppClient` 时传入 `callback_token` 即可启用回调处理器。处理器通过 `client.callback.receive(...)` 校验并解析推送，通过 `client.callback.reply(...)` 生成应答。[回调配置](https://github.com/tiyee/wechat-sdk-python/blob/master/docs/usage.md#小程序事件回调) · [推送事件清单](https://github.com/tiyee/wechat-sdk-python/blob/master/docs/miniapp-api.md#推送事件)
- 公众号可在收到用户消息的同一次 HTTP 请求中被动回复。[消息回调接入与联调](https://github.com/tiyee/wechat-sdk-python/blob/master/docs/official-account-callback.md)
- 微信支付回调需要验证通知签名并解密通知资源。[支付通知处理示例](https://github.com/tiyee/wechat-sdk-python/blob/master/docs/pay.md#接收入站通知)
