# wechat-sdk-python
[![PyPI version](https://badge.fury.io/py/wechat-sdk-python.svg)](https://badge.fury.io/py/wechat-sdk-python)
[![Download count](https://img.shields.io/pypi/dm/wechat-sdk-python)](https://img.shields.io/pypi/dm/wechat-sdk-python)

用于在 Python 服务端调用微信 API 的同步 SDK，支持 Python 3.9 及以上版本。

## 安装

使用 pip 从 PyPI 安装：

```bash
python -m pip install wechat-sdk-python
```

## 快速开始

以小程序登录为例。将小程序的 AppID 和 AppSecret 分别写入环境变量 `WECHAT_APP_ID` 和 `WECHAT_APP_SECRET`，将前端 `wx.login()` 返回的一次性凭证写入 `WECHAT_LOGIN_CODE`。

```python
from os import environ

from wechat_sdk.miniapp import MiniAppClient

with MiniAppClient(
    app_id=environ["WECHAT_APP_ID"], secret_id=environ["WECHAT_APP_SECRET"]
) as client:
    session = client.user_login.code_to_session(environ["WECHAT_LOGIN_CODE"])
    open_id = session.open_id
    session_key = session.session_key
```

## 调用尚未封装的接口

调用尚未封装的 JSON 接口时，向对应客户端的 `request()` 传入 HTTP 方法和相对路径，用 `params=` 传查询参数，用 `json=` 传请求体。微信支付 V2 使用 `PayV2Client.request(..., data=业务字段)` 生成签名 XML。[各协议的调用方式](https://github.com/tiyee/wechat-sdk-python/blob/master/docs/usage.md#调用尚未封装的接口)

下面以公众号查询用户标签为例，演示如何直接发起请求。将该公众号下用户的 OpenID 写入环境变量 `WECHAT_OPENID`。客户端会自动附加公众号的 `access_token`，检查微信错误码后，再将响应解析为 `UserTagsResponse`。

```python
from os import environ

from pydantic import Field

from wechat_sdk.core.models import BaseResponse
from wechat_sdk.core.responses import response_parser
from wechat_sdk.official_account import OfficialAccountClient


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

## 企业微信

企业自建应用使用 `WorkClient`。将企业 ID 写入环境变量 `CORPID`，将自建应用的 Secret 写入 `APP_SECRET`。客户端会自动获取并缓存 `access_token`。

下面的示例向一位成员发送文本消息。`AGENT_ID` 是同一应用的 AgentId，`USERID` 是该应用可见范围内成员的账号。

```python
from os import environ

from wechat_sdk.work import WorkClient

with WorkClient(app_id=environ["CORPID"], secret_id=environ["APP_SECRET"]) as client:
    result = client.message.send(
        agent_id=int(environ["AGENT_ID"]),
        to_user=environ["USERID"],
        msg_type="text",
        text={"content": "这是一条来自自建应用的测试消息。"},
    )
    print(result.msg_id)
```

接入代开发应用、第三方应用、服务商、智能机器人或智能硬件时，按调用身份选择客户端。[各身份的凭据配置](https://github.com/tiyee/wechat-sdk-python/blob/master/docs/usage.md#企业微信) · [服务端接口与权限清单](https://github.com/tiyee/wechat-sdk-python/blob/master/docs/work-api.md)

## 微信支付 V3 服务商收款

服务商用自己的 AppID、商户号、API 证书和私钥创建 `PayV3Client`，并配置微信支付公钥用于验签。同一个客户端可以为多个子商户收款。下单、查单和关单时，均传入原订单所属的子商户号 `sub_mch_id`。[客户端配置示例](https://github.com/tiyee/wechat-sdk-python/blob/master/docs/usage.md#微信支付)

以下服务端函数为子商户的小程序创建一笔 1.25 元的订单。`order_no` 是业务系统已保存的商户订单号，`sub_open_id` 是付款用户在该小程序 `sub_app_id` 下的 OpenID。将函数返回的参数交给小程序调用 `wx.requestPayment`。

```python
from wechat_sdk.pay import PayV3Client


def create_miniapp_payment(
    client: PayV3Client, *, sub_mch_id, sub_app_id, sub_open_id, order_no, notify_url
):
    order = client.partner_transactions.jsapi.prepay(
        sub_mch_id=sub_mch_id,
        sub_app_id=sub_app_id,
        payer={"sub_openid": sub_open_id},
        description="商品",
        out_trade_no=order_no,
        amount={"total": 125},
        notify_url=notify_url,
    )
    return client.frontend.payment(
        channel="miniapp", prepay_id=order.prepay_id, sub_app_id=sub_app_id
    )
```

下表中的 `orders` 表示 `client.partner_transactions`。

| 场景 | 服务端调用 | 返回值或处理方式 |
| --- | --- | --- |
| 公众号、小程序下单 | `orders.jsapi.prepay(...)` | 返回 `prepay_id`。在服务商自己的应用内调起时，传 `payer={"sp_openid": sp_open_id}`，使用服务商 AppID 生成调起签名 |
| App 下单 | `orders.app.prepay(...)` | 返回 `prepay_id`。子商户 App 调起时，向 `client.frontend.payment` 同时传入下单时的 `sub_app_id` 和 `sub_mch_id` |
| H5、Native 下单 | `orders.h5.prepay(...)`、`orders.native.prepay(...)` | H5 跳转至 `h5_url`，Native 用 `code_url` 生成二维码 |
| 查单 | `orders.get_order(sub_mch_id=sub_mch_id, out_trade_no=order_no)` | 读取 `trade_state`。也可用微信支付订单号 `transaction_id` 查询，两种单号任选一种 |
| 关单 | `orders.close_order(sub_mch_id=sub_mch_id, out_trade_no=order_no)` | 关闭尚未支付的订单 |

在 `notify_url` 对应的服务端处理器中，调用 `event = client.notifications.parse(headers, raw_body, scenario="partner_payment")`。其中 `headers` 和 `raw_body` 分别为原始请求头和请求体字节，客户端需配置服务商的 32 字节 `api_v3_key`。验签解密后，从 `event.plaintext` 读取交易信息，核对原订单的子商户号、订单号、金额和币种。按通知 ID 幂等入账，事务提交后调用 `client.notifications.acknowledge()` 应答。[服务商接入示例](https://github.com/tiyee/wechat-sdk-python/blob/master/docs/pay.md#服务商代子商户收款)

## 使用文档

| 业务 | 接入说明 | 接口映射 |
| --- | --- | --- |
| 小程序 | [登录](https://github.com/tiyee/wechat-sdk-python/blob/master/docs/usage.md#登录) · [虚拟支付与账务签名](https://github.com/tiyee/wechat-sdk-python/blob/master/docs/usage.md#虚拟支付与账务签名) · [即时配送](https://github.com/tiyee/wechat-sdk-python/blob/master/docs/usage.md#即时配送) | [服务端接口](https://github.com/tiyee/wechat-sdk-python/blob/master/docs/miniapp-api.md#服务端接口) |
| 公众号 | [模板消息](https://github.com/tiyee/wechat-sdk-python/blob/master/docs/usage.md#发送模板消息) · [素材与网页授权](https://github.com/tiyee/wechat-sdk-python/blob/master/docs/usage.md#素材与网页授权) | [订阅号](https://github.com/tiyee/wechat-sdk-python/blob/master/docs/official-account-api.md#订阅号) · [服务号](https://github.com/tiyee/wechat-sdk-python/blob/master/docs/official-account-api.md#服务号) |
| 微信小店 | [角色选择与佣金单查询](https://github.com/tiyee/wechat-sdk-python/blob/master/docs/usage.md#微信小店接口) | [商家、达人、带货机构和供货商接口](https://github.com/tiyee/wechat-sdk-python/blob/master/docs/store-api-inventory.md) |
| 视频号 | [客户端与账号凭据](https://github.com/tiyee/wechat-sdk-python/blob/master/docs/usage.md#选择客户端) | [基础、直播、橱窗与本地生活接口](https://github.com/tiyee/wechat-sdk-python/blob/master/docs/channels-api-inventory.md) |
| 企业微信 | [自建、代开发、第三方及服务商配置](https://github.com/tiyee/wechat-sdk-python/blob/master/docs/usage.md#企业微信) | [服务端接口和权限](https://github.com/tiyee/wechat-sdk-python/blob/master/docs/work-api.md) |
| 微信支付与 x402 | [Native 下单](https://github.com/tiyee/wechat-sdk-python/blob/master/docs/usage.md#微信支付) · [服务商收款](#微信支付-v3-服务商收款) · [支付接入示例](https://github.com/tiyee/wechat-sdk-python/blob/master/docs/pay.md) | [支付接口与普通商户产品目录](https://github.com/tiyee/wechat-sdk-python/blob/master/docs/pay-api.md) |

开放平台提供通用 HTTP 客户端，第三方平台票据及授权方凭据由接入方维护。各业务的导入方式见[客户端列表](https://github.com/tiyee/wechat-sdk-python/blob/master/docs/usage.md#选择客户端)。接入时可查阅[返回值与异常](https://github.com/tiyee/wechat-sdk-python/blob/master/docs/usage.md#返回值与异常)、[凭据与通信加密](https://github.com/tiyee/wechat-sdk-python/blob/master/docs/usage.md#凭据与通信加密)及[调用尚未封装的接口](https://github.com/tiyee/wechat-sdk-python/blob/master/docs/usage.md#调用尚未封装的接口)。

## 回调

- 小程序接收事件推送后，可用 `client.callback.reply` 生成应答。[回调配置](https://github.com/tiyee/wechat-sdk-python/blob/master/docs/usage.md#小程序事件回调) · [推送事件清单](https://github.com/tiyee/wechat-sdk-python/blob/master/docs/miniapp-api.md#推送事件)
- 公众号可在收到用户消息的同一次 HTTP 请求中被动回复。[消息回调接入与联调](https://github.com/tiyee/wechat-sdk-python/blob/master/docs/official-account-callback.md)
- 微信支付回调需要验证通知签名并解密通知资源。[支付通知处理示例](https://github.com/tiyee/wechat-sdk-python/blob/master/docs/pay.md#接收入站通知)
