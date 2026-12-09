# 微信支付接入示例

收款与退款示例沿用[微信支付入门示例](usage.md#微信支付)中的普通商户客户端 `client`。每次创建交易、退款、转账或授权前，先在业务系统保存对应的商户单号。网络超时时，用原单号查询微信侧的处理状态。

## 收款与退款

| 场景 | 服务端数据 | 客户端处理 |
| --- | --- | --- |
| Native、H5 | `native.prepay(...).code_url`、`h5.prepay(...).h5_url` | 展示二维码或跳转至返回的 H5 地址 |
| JSAPI、小程序 | `jsapi.prepay(..., payer={"openid": open_id}).prepay_id` | 取 `frontend.payment(...)` 返回的参数，调用 `getBrandWCPayRequest` 或 `wx.requestPayment` |
| APP | `app.prepay(...).prepay_id` | 用 `frontend.payment(channel="app", ...)` 填充 OpenSDK 请求，iOS 使用 `channel="ios"` |
| 合单 | 从 `wechat_sdk_python.pay.api.combine_transactions` 的对应渠道模块导入资源类下单 | 签名使用下单的 `combine_appid` 和合单商户的凭据 |
| 医保混合支付 | `OrdersAPI(client).create_order(...).mix_trade_no` | 调用 `frontend.medical` 生成 `requestMedicalInsurancePay` 参数。有自费部分时同时传入普通订单的 `prepay_id` |
| 转账收款或免确认授权 | 转账或授权返回待用户确认的 `package_info` | JSAPI 使用 `frontend.transfer(channel="jsapi", ...)`。Android、iOS 和鸿蒙使用 `channel="app"` 的 `businessType` 和 `query` |

```python
from wechat_sdk_python.pay.api.refund.domestic.refunds import RefundsAPI
from wechat_sdk_python.pay.api.transactions.jsapi import JsapiAPI
from wechat_sdk_python.pay.frontend import PayFrontend

# 小程序和 JSAPI 的 OpenID 均取自本次下单的 appid。
prepay = JsapiAPI(client).prepay(
    payer={"openid": open_id},
    description="商品",
    out_trade_no=order_no,
    amount={"total": 125},
    notify_url=payment_notify_url,
)
launch = PayFrontend(client).payment(channel="miniapp", prepay_id=prepay.prepay_id)
# 将 launch 返回给小程序，前端执行 wx.requestPayment(launch)。

refunds = RefundsAPI(client)
refunds.create_refund(
    out_trade_no=order_no,
    out_refund_no=refund_no,
    notify_url=refund_notify_url,
    amount={"refund": 125, "total": 125, "currency": "CNY"},
)
refund = refunds.get_refund(out_refund_no=refund_no)
```

合单查单使用 `CombineTransactionsAPI(client).get_order(combine_out_trade_no=...)`。关闭合单时传入原合单号及需要关闭的 `sub_orders`。支付结果以验签后的通知或查单响应为准。

## 服务商代子商户收款

用服务商的 AppID、商户号和私钥创建 `PayV3Client`。同一个 Client 可以服务多个子商户，每笔下单、查单和关单都传入该笔订单的 `sub_mch_id`。以下示例在子商户的小程序内收款。

```python
from wechat_sdk_python.pay.api.partner.transactions.jsapi import JsapiAPI
from wechat_sdk_python.pay.api.partner.transactions.order import OrderAPI
from wechat_sdk_python.pay.frontend import PayFrontend

prepay = JsapiAPI(client).prepay(
    sub_mch_id=sub_mch_id,
    sub_app_id=sub_app_id,
    payer={"sub_openid": sub_open_id},
    description="商品",
    out_trade_no=order_no,
    amount={"total": 125},
    notify_url=payment_notify_url,
)
launch = PayFrontend(client).payment(
    channel="miniapp", prepay_id=prepay.prepay_id, sub_app_id=sub_app_id
)
# 小程序将 launch 传给 wx.requestPayment。
orders = OrderAPI(client)
order = orders.get_order(sub_mch_id=sub_mch_id, out_trade_no=order_no)
```

在服务商自己的公众号或小程序内支付时，使用 `payer={"sp_openid": sp_open_id}`，调起签名使用 Client 的 AppID。App、H5 和 Native 下单分别调用同一包下 `app.AppAPI`、`h5.H5API` 和 `native.NativeAPI` 的 `prepay` 方法。子商户 App 调起支付时，给 `frontend.payment` 同时传入原订单的 `sub_app_id` 和 `sub_mch_id`。未支付的订单可用 `orders.close_order(sub_mch_id=sub_mch_id, out_trade_no=order_no)` 关闭。[微信支付服务商接入指引](https://pay.wechatpay.cn/doc/v3/partner/4012069859)

服务商收款回调使用 `Notifications(client).parse(headers, raw_body, scenario="partner_payment")`。SDK 验签、解密并检查服务商商户号。入账前，按原订单核对 `sub_mch_id`、商户订单号、金额和币种，并按通知 ID 幂等处理。

## 账单、电子回单和图片

```python
from wechat_sdk_python.pay.api.bill import BillAPI
from wechat_sdk_python.pay.api.fund_app.mch_transfer.elec_sign import ElecSignAPI
from wechat_sdk_python.pay.api.merchant_service.images import ImagesAPI

bills = BillAPI(client)
bill = bills.get_trade_bill(bill_date="2026-11-20", tar_type="GZIP")
content = bills.download(**bill.model_dump(exclude_unset=True))

receipts = ElecSignAPI(client)
receipts.create_receipt(out_bill_no=bill_no)
receipt = receipts.get_receipt(out_bill_no=bill_no)
if receipt.state == "FINISHED":
    pdf = receipts.download(
        download_url=receipt.download_url,
        hash_type=receipt.hash_type,
        hash_value=receipt.hash_value,
    )

from pathlib import Path

images = ImagesAPI(client)
media_id = images.upload(
    filename="complaint.png", file=Path("complaint.png").read_bytes()
).media_id
image = images.get_image(media_id=media_id)
```

下载返回校验通过的原始字节。营销批次明细的链接字段名是 `url`，将其作为 `download_url` 并同时传入 `hash_type`、`hash_value`。电子回单处于 `GENERATING` 时，用相同单号再次查询。营销图片上传使用 `marketing.favor.media.upload_image`，返回 `media_url`。

## 接收入站通知

V3 客户端按 `Wechatpay-Serial` 选择可信凭据，校验同步应答和回调通知的签名，并允许签名时间戳与本机时间最多相差五分钟。平台证书切换到微信支付公钥的灰度期间，配置新公钥和旧证书，并通过 `wechat_pay_serial` 选中新公钥 ID。普通下单和查单也会在请求头携带该 ID。[微信支付公钥切换说明](https://pay.weixin.qq.com/doc/v3/merchant/4013038816.md)

构造 `PayClient` 时传入商户配置的 32 字节 `api_v3_key`。回调处理器按自己的 URL 指定 `scenario`，传入原始请求头和原始请求体。解析结果保留通知 ID、事件类型和加密资源，解密后的业务对象在 `plaintext` 中。

```python
from wechat_sdk_python.pay.notifications import Notifications

notifications = Notifications(client)
event = notifications.parse(headers, raw_body, scenario="payment")
paid = event.plaintext
# 下面的 orders 是商户应用的订单仓储。事务内按商户单号读取并锁定订单。
with orders.transaction() as tx:
    order = tx.lock_order(paid["out_trade_no"])
    if (paid["appid"], paid["amount"]["currency"], paid["amount"]["total"]) != (
        order.appid,
        order.currency,
        order.total,
    ):
        raise ValueError("通知与原订单不匹配")
    # 通知 ID 有唯一约束。订单状态和微信交易号也要核对，确保同一交易只入账一次。
    if tx.insert_notification_if_absent(event.id):
        tx.mark_paid_once(order, paid["transaction_id"])
response = notifications.acknowledge()  # 在事务成功提交后向微信返回 HTTP 204
```

签名、解密或业务核对失败时，商户可以使用 `Notifications(client).reject("处理失败")` 返回失败应答。验签后的重复通知仍要应答。合单使用 `combine` 并逐笔比对商品单号、子商户和金额。退款使用 `refund` 并核对退款单号、状态和金额。其他场景包括 `medical`、`payscore`、`parking_entry`、`parking_payment`、`profitsharing`、`transfer`、`transfer_authorization`、`coupon`、`mall_authorization`、`mall_payment`、`mall_refund`、`complaint` 和 `security`。

## 支付分、停车与发券

支付分详情页和发券使用 V2 签名。下文的 `v2` 是通过 `PayV2Client(app_id=app_id, mch_id=mch_id, api_key=api_v2_key)` 创建的客户端。

- 支付分创单返回的 `package` 传给 `frontend.score_confirm(channel=..., package=...)`。打开详情页用 `PayV2Frontend(v2).score_detail(channel=..., service_id=..., out_order_no=...)`。JSAPI 使用 `jsapi`，Android、iOS、鸿蒙使用 `app`，小程序使用 `miniapp`。旧版小程序跳转使用 `miniapp_legacy`。用户返回后，从 `wechat_sdk_python.pay.api.pay_score.service_order` 导入 `ServiceOrderAPI`，用 `ServiceOrderAPI(client).get_order(service_id=..., query_id=...)` 核对订单。
- 停车开通使用 `frontend.parking(channel=..., open_id=..., plate_number=..., plate_color=...)`。返回后调用 `vehicle.parking.services.find` 查询开通状态。停车入场通知使用 `parking_entry`，离场扣费结果使用 `parking_payment`。垫资还款参数由 `frontend.parking_repayment(channel=..., open_id=...)` 生成。
- 发券插件使用 `PayV2Frontend(v2).coupon_plugin(coupons=[{"stock_id": stock_id, "out_request_no": request_no}])` 填充 `send-coupon` 组件。H5 使用 `PayV2Frontend(v2).coupon_url(stock_id=..., out_request_no=..., open_id=...)` 生成跳转链接。按发券结果核对每张券的状态，可通过 `marketing.favor.users.coupons.get_coupon` 查询详情。

## x402

平台分配的开发者私钥、公钥 ID 和开发者 ID 单独配置。用普通预下单返回的 `code_url`、`h5_url` 或 `prepay_id` 填充对应的 `pay_data`。下例使用已加载的 RSA 私钥和现成的 Native 预支付链接。

```python
import time

from wechat_sdk_python.pay.aipay import X402Client, X402Credential
from wechat_sdk_python.pay.aipay.x402 import PreorderAPI

with X402Client(
    credential=X402Credential(developer_id, pub_key_id, developer_private_key)
) as aipay:
    result = PreorderAPI(aipay).prepay(
        payment_required={
            "skill_info": {"skill_id": skill_id, "skill_version": "1.0.0"},
            "pay_type": "GOODS_PAY",
            "pay_mode": "AUTH_AND_PAY",
            "expires_at": str(int(time.time()) + 600),
            "pay_items": [
                {
                    "product_id": product_id,
                    "pay_data": {"type": "code_url", "value": code_url},
                }
            ],
        }
    )
    payment_code = result.payment_code
```

## V2、刷脸与医保一码付

```python
from wechat_sdk_python.pay import PayV2Client
from wechat_sdk_python.pay.v2.api.face import FaceAPI
from wechat_sdk_python.pay.v2.api.micro_pay import MicroPayAPI

with PayV2Client(
    app_id=app_id,
    mch_id=mch_id,
    api_key=api_v2_key,
    cert=("apiclient_cert.pem", "apiclient_key.pem"),
) as v2:
    auth = FaceAPI(v2).get_wx_pay_face_auth_info(
        raw_data=terminal_raw_data,
        device_id=device_id,
        store_id=store_id,
        store_name=store_name,
    )
    # 终端用 auth.auth_info 换取付款码后，商户服务端再发起扣款。
    result = MicroPayAPI(v2).pay(
        body="商品",
        total_fee=125,
        sp_bill_create_ip=merchant_ip,
        auth_code=terminal_payment_code,
        out_trade_no=order_no,
    )
```

付款码扣款超时或返回 `USERPAYING`、`SYSTEMERROR` 时，保留原单号，调用 `OrderQueryAPI(v2).get_order(out_trade_no=order_no)` 核对状态，再将最终结果返回终端。退款、撤销、资金账单和红包走商户证书连接。V2 退款通知将原始 XML 传给 `v2.decrypt_refund_notification`，持久化退款结果后用 `v2.refund_acknowledgement()` 返回 XML。校园离线刷脸使用 API v3 的 `offline_face_mch` 和 `offline_face` 资源。

V2 通用调用接收业务字段字典，例如 `v2.request("POST", "/pay/orderquery", data={"out_trade_no": order_no})`。客户端补充账号信息，按 V2 协议签名并发送 XML。已封装的证书接口自动选择商户证书连接。扩展使用相同商户字段和签名规则的 XML 接口时，若官方要求双向 TLS，传入 `require_cert=True`。解密退款通知后，可用 `refund_recv_account` 读取退款入账账户，导出的协议字段保留微信使用的 `refund_recv_accout`。

医保一码付需要省中台先解码，再查询一码付状态并取得自费付款凭据。微信直连扣款复用上面的 V2 付款码接口。省中台或收单机构提供的实际地址、请求契约和测试环境是这一段联调的前置条件。
