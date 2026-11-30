# 微信支付服务端接口开发计划

首批交付目标是让普通商户从 `PayClient` 调用 Native 预下单，取得 `code_url`，再用商户订单号或微信订单号查询同一笔交易。本期也覆盖合单、退款、资金与经营接口、入站回调、x402、V2 和刷脸支付。下文的 SDK 入口均为拟开发接口。本计划以 2026-11-25 核对的普通商户索引为基线，官方标注更新时间为 2026-11-23。[微信支付普通商户文档索引](https://pay.weixin.qq.com/doc/v3/merchant/llms.txt)

## 范围与计数

官方索引有 577 个文档链接，其中 28 个产品栏目的「API列表」共有 271 个不同页面。按每页实际调用方向和请求地址核对如下。付款码、红包、报关和刷脸由索引中的产品页转入独立文档，另见下文的实施范围。

| 类型 | API 列表页数 | 开发交付 |
| --- | ---: | --- |
| 普通商户 API v3 固定路由 | 182 | 按 HTTP 方法和路径模板去重得到 103 个操作。相同路径上的 GET、POST、PUT、DELETE 分别计数。 |
| 普通商户动态下载 | 13 | 12 页指向账单下载，1 页指向转账电子回单下载。分别使用上一步返回的 URL。 |
| x402 预下单 | 1 | 独立域名、凭据及签名协议。 |
| 微信发往商户的回调 | 37 | 交付回调验签、解密、应答和按产品回放的样例。 |
| 客户端调起、跳转或插件 | 38 | 交付服务端所需的签名、参数或链接以及前后端对接样例。实际调起由相应客户端完成。 |
| **合计** | **271** | **103 个固定操作加 2 种动态下载，在下表映射为 100 个 API v3 主动调用方法。** |

普通支付与合单的 10 个产品栏目会重复列出查单、退款和账单。按路由复用请求实现，每个产品仍按其详情页校验字段和返回值。例如 JSAPI 和小程序共用 `/v3/pay/transactions/jsapi`，下单时的 OpenID 属于请求中的 AppID，后续调起支付的参数分别验收。[JSAPI 下单](https://pay.weixin.qq.com/doc/v3/merchant/4012791856.md) · [小程序下单](https://pay.weixin.qq.com/doc/v3/merchant/4012791897.md)

## 模块与方法

- 从 `src/wechat_sdk/pay/api/` 起按固定资源路径建目录，V3 路径省略版本前缀 `/v3/`。V2 和 V3 的资源目录及客户端入口均省略重复的 `pay` 层和 HTTP 路径中的 `cgi-bin` 技术前缀，连字符转为下划线。保留发往微信的原路径拼写和占位符。以 Native 为例，`POST /v3/pay/transactions/native` 落在 `transactions/native.py`，公开入口为 `client.transactions.native.prepay(...)`。合单 Native 位于 `combine_transactions/native.py`。同时承载子模块的资源（如 `transactions`）通过包导出自身的查单和关单方法。
- 同一资源按业务操作使用 `get_`、`create_`、`update_`、`delete_` 前缀。列表与详情可用复数和单数区分，如 `get_complaints` 和 `get_complaint`。路径已指明动作时取动作名，如 `close_order` 或 `unfreeze`。HTTP 动词按官方文档发送，例如分账删除接收方仍使用 POST。
- 普通与合单支付的 `native.py`、`jsapi.py`、`app.py`、`h5.py` 均提供 `prepay`。Native 返回包含 `code_url` 的响应，H5 为 `h5_url`，JSAPI、小程序和 APP 为 `prepay_id`。付款码和刷脸的直接扣款方法用 `pay`，停车扣费受理用 `deduct`。[Native 下单](https://pay.weixin.qq.com/doc/v3/merchant/4012791877.md) · [H5 下单](https://pay.weixin.qq.com/doc/v3/merchant/4012791834.md) · [停车扣费受理](https://pay.weixin.qq.com/doc/v3/merchant/4012534352.md)
- 交易、资金、分账账单从 `client.bill.download(...)` 下载，电子回单从 `client.fund_app.mch_transfer.elecsign.download(...)` 下载。批次的退款／核销明细接口先返回 `url`、`hash_type`、`hash_value`，在返回值中保留这三项。[账单](https://pay.weixin.qq.com/doc/v3/merchant/4013071238.md) · [分账账单下载](https://pay.weixin.qq.com/doc/v3/merchant/4012289690.md) · [电子回单下载](https://pay.weixin.qq.com/doc/v3/merchant/4013866774.md) · [代金券退款明细](https://pay.weixin.qq.com/doc/v3/merchant/4012463523.md)

医保的 `med_ins.orders.create_order(...)` 创建混合订单并返回 `mix_trade_no`。有自费部分时传入普通支付预下单取得的 `prepay_id`，纯医保场景按文档省略该字段。[医保混合下单](https://pay.weixin.qq.com/doc/v3/merchant/4016781466.md)

### 单号合并规则

同一业务操作仅查询键不同，通过互斥的关键字参数选择路由。SDK 同时保留各分支的必填参数、编码位置和业务响应。对于下列二选一入口，两个单号都传、都缺或选中的单号为空时，在发送请求前报错。

| 公开方法 | 输入如何决定请求 |
| --- | --- |
| `med_ins.orders.get_order(*, out_trade_no=None, mix_trade_no=None)` | `out_trade_no` 走 `/v3/med-ins/orders/out-trade-no/{out_trade_no}`，`mix_trade_no` 走 `/v3/med-ins/orders/mix-trade-no/{mix_trade_no}`。两支均为 GET，单号在路径中，查询串为空。[商户单号](https://pay.weixin.qq.com/doc/v3/merchant/4016781490.md) · [医保混合订单号](https://pay.weixin.qq.com/doc/v3/merchant/4016781479.md) |
| `transactions.get_order(...)` | `transaction_id` 走 `id/{transaction_id}`，`out_trade_no` 走 `out-trade-no/{out_trade_no}`。两支的查询串均带下单商户的 `mchid`。[微信订单号](https://pay.weixin.qq.com/doc/v3/merchant/4012791858.md) · [商户订单号](https://pay.weixin.qq.com/doc/v3/merchant/4012791859.md) |
| `payscore.serviceorder.get_order(...)` | 同一路径 `GET /v3/payscore/serviceorder`，在 query 中传 `appid`、`service_id`，以及 `out_order_no`、`query_id` 之一。[支付分查单](https://pay.weixin.qq.com/doc/v3/merchant/4012587902.md) |
| `fund_app.mch_transfer.transfer_bills.get_transfer(...)` 和 `elecsign.get_receipt(...)` | 同一资源下按 `out_bill_no` 或 `transfer_bill_no` 选择 GET 路径，各自的单号进入对应的路径段。[查转账单](https://pay.weixin.qq.com/doc/v3/merchant/4012716437.md) · [查电子回单](https://pay.weixin.qq.com/doc/v3/merchant/4012716455.md) |
| `fund_app.mch_transfer.elecsign.create_receipt(...)` | 两种申请合并。商户单号选择以 `/out-bill-no` 结尾的 POST 地址，JSON 为 `{"out_bill_no": "..."}`。微信单号选择 `/transfer-bill-no`，JSON 为 `{"transfer_bill_no": "..."}`。[商户单号申请](https://pay.weixin.qq.com/doc/v3/merchant/4012716452.md) · [微信单号申请](https://pay.weixin.qq.com/doc/v3/merchant/4012716456.md) |

### 公开方法的 docstring

首行优先采用 `接口英文名：<官方英文名>` 并保留官方拼写。有英文名的例子是刷脸平台的 `get_wxpayface_authinfo`。支付文档未给出官方英文名时，按本次确认的约定使用 HTTP 方法和路径。空一行后以“该接口用于”说明操作及对象。多路由方法首行列主路由，其他路由和适用条件写在用途之后，并附各自的官方链接。主路由只用于文档展示，调用时由传入的单号选择。[仓库接口文档约定](../AGENTS.md) · [刷脸支付文档](https://pay.weixin.qq.com/wiki/doc/wxfacepay/develop/android/facepay.html)

以下以医保商户单号为主路由演示格式。

```text
接口英文名：GET /v3/med-ins/orders/out-trade-no/{out_trade_no}

该接口用于按商户订单号或医保自费混合订单号查询医保混合订单的下单结果。

传入 mix_trade_no 时使用 GET /v3/med-ins/orders/mix-trade-no/{mix_trade_no}。
```

## 交付阶段与验收

仓库已有 `PayClient` 的 API v3 RSA 请求签名、响应验签、商户凭据和敏感字段加解密。`request()` 当前面向同一商户域名和 JSON 对象响应，`OrderAPI`、`RefundAPI` 为占位类。新增资源分组应接入现有客户端，保留直接调用 `request()` 的行为。建立 `refund/domestic/` 时，将现有 `api/refund.py` 迁为包并从 `refund/__init__.py` 继续导出 `RefundAPI`，用原导入路径回归验证。[支付客户端](../src/wechat_sdk/pay/client.py) · [凭据实现](../src/wechat_sdk/pay/sign.py) · [现有支付测试](../tests/test_pay.py)

| 阶段 | 交付内容 | 可离线验收的场景 |
| --- | --- | --- |
| 1 · 普通交易 | API v3 JSON、204 空响应、业务错误，四种渠道预下单、合并查单、关单 | 从公开入口调用 Native 预下单，断言 JSON 含 `appid`、`mchid`、`description`、`out_trade_no`、`notify_url` 及以分计的 `amount.total`。验签后取得 `code_url`。回放两种查单、关单 204、未知平台序列号、错误签名、超时。 |
| 2 · 收款闭环 | 合单、退款、异常退款、交易／资金账单，以及支付和退款入站通知 | 合单按合单号关闭并核对子单。退款可按商户退款单号查询。用签名及加密样例回放支付、退款及重复通知。申请账单后用返回的 URL 下载并验证文件哈希。 |
| 3 · 医保、支付分、停车 | 医保下单／查询／通知退款、支付分服务单、停车扣费及对应回调 | 用相同测试号分别走两条医保路径。支付分断言 query 二选一。校验医保敏感字段密文与 `Wechatpay-Serial` 配套，区分停车入场、扣费受理和最终付款结果。 |
| 4 · 资金业务 | 分账与回退、转账、免确认授权、电子回单及对应回调 | 分别用商户／微信单号申请和查询回单，验证两个 POST 请求体及两个 GET 路径。回放回单生成中、可下载和哈希不符。 |
| 5 · 商户经营和工具 | 营销、商圈、支付即服务、消费者投诉、签名测试和平台证书，以及各自的通知 | 同一投诉通知地址跑通增查改删，验证 PATCH 服务人员信息、图片上传签名、图片二进制响应。按产品回放经营类通知。 |
| 6 · AI 支付 | x402 独立请求域名和签名配置 | 固定时间和随机串验证认证头，以已取得的支付信息换取 `payment_code`，回放错误凭据及过期请求。[x402 预下单](https://pay.weixin.qq.com/doc/v3/merchant/4035576740.md) |
| 7 · V2、刷脸与医保一码付 | V2 XML、按接口启用商户证书、V2 退款通知、刷脸凭证及扣款、一码付直连对接 | 回放付款码扣款、结果未知后查单、退款结果解密、红包发放与查询和报关重推。刷脸按凭证、终端支付码和扣款结果三步联调。医保一码付独立记录省中台依赖。 |

阶段 3–5 可以共用阶段 1 的传输和阶段 2 的回调基础。阶段 6 的平台凭据与阶段 7 的 V2 商户密钥分别配置。离线验收通过后，用具备相应产品权限的商户逐项联调，将真实交易、回调、证书和文件结果与测试夹具分开记录。

### 传输和回放要求

1. 复用现有 RSA 凭据和连接池。以 `httpx.MockTransport` 捕获实际请求，核对 HTTP 方法、编码后的路径与查询串、请求体字节和签名。对正常签名响应先验签，再按契约解析 JSON、空响应或二进制，关单成功的 204 按空响应处理。业务异常保留 HTTP 状态与微信返回的 `code`、`message`。对下单、转账和扣款的网络超时回放“原单号查单”，避免重复发起资金操作。[签名与验签](https://pay.weixin.qq.com/doc/v3/merchant/4012365342.md) · [关单](https://pay.weixin.qq.com/doc/v3/merchant/4012791881.md)
2. 账单按上一步的 `download_url` 保留完整 path 和 query，签名凭据限定于对应的官方主机。根据接口规则处理文件响应，例如账单成功下载响应无签名头，应核对申请时取得的哈希。代金券批次的退款／核销明细页也明确标注无响应签名，分别回放其下载信息和哈希校验。签名例外限定到相应接口，其他需要签名的响应在缺少签名头时应失败。营销图片和投诉图片使用各自的 multipart 字段和成功响应，按官方规则签 `meta` JSON，并验证其中的文件 SHA-256。[账单下载](https://pay.weixin.qq.com/doc/v3/merchant/4013071238.md) · [图片上传签名](https://pay.weixin.qq.com/doc/v3/merchant/4012365335.md) · [投诉图片](https://pay.weixin.qq.com/doc/v3/merchant/4012467250.md)
3. 为每个 HTTP 方法与路径分支准备请求样例。为同一路由在不同产品下的字段差异保留产品样例。逐项校验文档链接、docstring 首行和中文用途。下载、入站通知、前端签名和扩展协议单列用例，以成功和失败回放验证每个方向。

## API v3 主动调用清单

每行是一个公开方法。合并单号时同一行列出两个完整请求和对应详情页。同一路由在多个产品栏目重复出现时列代表页。花括号表示调用时替换的值，`{download_url}` 取自上一步响应。

### 基础支付、合单、退款和账单

| SDK 入口（相对于 client） | HTTP 方法和路径 | 官方接口 |
| --- | --- | --- |
| `transactions.native.prepay` | `POST /v3/pay/transactions/native` | [Native下单](https://pay.weixin.qq.com/doc/v3/merchant/4012791877.md) |
| `transactions.jsapi.prepay` | `POST /v3/pay/transactions/jsapi` | [JSAPI下单](https://pay.weixin.qq.com/doc/v3/merchant/4012791856.md) |
| `transactions.app.prepay` | `POST /v3/pay/transactions/app` | [APP下单](https://pay.weixin.qq.com/doc/v3/merchant/4013070347.md) |
| `transactions.h5.prepay` | `POST /v3/pay/transactions/h5` | [H5下单](https://pay.weixin.qq.com/doc/v3/merchant/4012791834.md) |
| `transactions.get_order` | `GET /v3/pay/transactions/id/{transaction_id}`<br>`GET /v3/pay/transactions/out-trade-no/{out_trade_no}` | [微信支付订单号查询订单](https://pay.weixin.qq.com/doc/v3/merchant/4012791858.md)<br>[商户订单号查询订单](https://pay.weixin.qq.com/doc/v3/merchant/4012791859.md) |
| `transactions.close_order` | `POST /v3/pay/transactions/out-trade-no/{out_trade_no}/close` | [关闭订单](https://pay.weixin.qq.com/doc/v3/merchant/4012791860.md) |
| `combine_transactions.native.prepay` | `POST /v3/combine-transactions/native` | [Native合单下单](https://pay.weixin.qq.com/doc/v3/merchant/4012556982.md) |
| `combine_transactions.jsapi.prepay` | `POST /v3/combine-transactions/jsapi` | [JSAPI合单下单](https://pay.weixin.qq.com/doc/v3/merchant/4012556926.md) |
| `combine_transactions.app.prepay` | `POST /v3/combine-transactions/app` | [App合单下单](https://pay.weixin.qq.com/doc/v3/merchant/4012556944.md) |
| `combine_transactions.h5.prepay` | `POST /v3/combine-transactions/h5` | [H5合单下单](https://pay.weixin.qq.com/doc/v3/merchant/4012556961.md) |
| `combine_transactions.get_order` | `GET /v3/combine-transactions/out-trade-no/{combine_out_trade_no}` | [查询合单订单](https://pay.weixin.qq.com/doc/v3/merchant/4013421222.md) |
| `combine_transactions.close_order` | `POST /v3/combine-transactions/out-trade-no/{combine_out_trade_no}/close` | [关闭合单订单](https://pay.weixin.qq.com/doc/v3/merchant/4013421225.md) |
| `refund.domestic.refunds.create_refund` | `POST /v3/refund/domestic/refunds` | [申请退款](https://pay.weixin.qq.com/doc/v3/merchant/4013071036.md) |
| `refund.domestic.refunds.get_refund` | `GET /v3/refund/domestic/refunds/{out_refund_no}` | [查询单笔退款（通过商户退款单号）](https://pay.weixin.qq.com/doc/v3/merchant/4013071041.md) |
| `refund.domestic.refunds.apply_abnormal_refund` | `POST /v3/refund/domestic/refunds/{refund_id}/apply-abnormal-refund` | [发起异常退款](https://pay.weixin.qq.com/doc/v3/merchant/4013071193.md) |
| `bill.get_tradebill` | `GET /v3/bill/tradebill` | [申请交易账单](https://pay.weixin.qq.com/doc/v3/merchant/4013071227.md) |
| `bill.get_fundflowbill` | `GET /v3/bill/fundflowbill` | [申请资金账单](https://pay.weixin.qq.com/doc/v3/merchant/4013071235.md) |
| `bill.download` | `GET {download_url}` | [下载账单](https://pay.weixin.qq.com/doc/v3/merchant/4013071238.md) |

### 医保、支付分和停车

| SDK 入口（相对于 client） | HTTP 方法和路径 | 官方接口 |
| --- | --- | --- |
| `med_ins.orders.create_order` | `POST /v3/med-ins/orders` | [医保自费混合收款下单](https://pay.weixin.qq.com/doc/v3/merchant/4016781466.md) |
| `med_ins.orders.get_order` | `GET /v3/med-ins/orders/out-trade-no/{out_trade_no}`<br>`GET /v3/med-ins/orders/mix-trade-no/{mix_trade_no}` | [使用商户订单号查看下单结果](https://pay.weixin.qq.com/doc/v3/merchant/4016781490.md)<br>[使用医保自费混合订单号查看下单结果](https://pay.weixin.qq.com/doc/v3/merchant/4016781479.md) |
| `med_ins.refunds.notify` | `POST /v3/med-ins/refunds/notify` | [医保退款通知](https://pay.weixin.qq.com/doc/v3/merchant/4016781561.md) |
| `payscore.serviceorder.create_order` | `POST /v3/payscore/serviceorder` | [创建支付分订单](https://pay.weixin.qq.com/doc/v3/merchant/4012587900.md) |
| `payscore.serviceorder.get_order` | `GET /v3/payscore/serviceorder` | [查询支付分订单](https://pay.weixin.qq.com/doc/v3/merchant/4012587902.md) |
| `payscore.serviceorder.cancel` | `POST /v3/payscore/serviceorder/{out_order_no}/cancel` | [取消支付分订单](https://pay.weixin.qq.com/doc/v3/merchant/4012587905.md) |
| `payscore.serviceorder.complete` | `POST /v3/payscore/serviceorder/{out_order_no}/complete` | [完结支付分订单](https://pay.weixin.qq.com/doc/v3/merchant/4012587955.md) |
| `payscore.serviceorder.update_amount` | `POST /v3/payscore/serviceorder/{out_order_no}/modify` | [修改订单金额](https://pay.weixin.qq.com/doc/v3/merchant/4012587957.md) |
| `payscore.serviceorder.sync` | `POST /v3/payscore/serviceorder/{out_order_no}/sync` | [同步订单状态](https://pay.weixin.qq.com/doc/v3/merchant/4012587962.md) |
| `vehicle.parking.parkings.create_parking` | `POST /v3/vehicle/parking/parkings` | [创建停车入场](https://pay.weixin.qq.com/doc/v3/merchant/4012533937.md) |
| `vehicle.parking.services.find` | `GET /v3/vehicle/parking/services/find` | [查询车牌服务开通信息](https://pay.weixin.qq.com/doc/v3/merchant/4012534043.md) |
| `vehicle.transactions.get_order` | `GET /v3/vehicle/transactions/out-trade-no/{out_trade_no}` | [查询订单](https://pay.weixin.qq.com/doc/v3/merchant/4012534308.md) |
| `vehicle.transactions.parking.deduct` | `POST /v3/vehicle/transactions/parking` | [扣费受理](https://pay.weixin.qq.com/doc/v3/merchant/4012534352.md) |

### 分账和商家转账

| SDK 入口（相对于 client） | HTTP 方法和路径 | 官方接口 |
| --- | --- | --- |
| `profitsharing.orders.create_order` | `POST /v3/profitsharing/orders` | [请求分账](https://pay.weixin.qq.com/doc/v3/merchant/4012524936.md) |
| `profitsharing.orders.get_order` | `GET /v3/profitsharing/orders/{out_order_no}` | [查询分账结果](https://pay.weixin.qq.com/doc/v3/merchant/4012525210.md) |
| `profitsharing.orders.unfreeze` | `POST /v3/profitsharing/orders/unfreeze` | [解冻剩余资金](https://pay.weixin.qq.com/doc/v3/merchant/4012526374.md) |
| `profitsharing.return_orders.create_return_order` | `POST /v3/profitsharing/return-orders` | [请求分账回退](https://pay.weixin.qq.com/doc/v3/merchant/4012525287.md) |
| `profitsharing.return_orders.get_return_order` | `GET /v3/profitsharing/return-orders/{out_return_no}` | [查询分账回退结果](https://pay.weixin.qq.com/doc/v3/merchant/4012526279.md) |
| `profitsharing.transactions.get_amounts` | `GET /v3/profitsharing/transactions/{transaction_id}/amounts` | [查询剩余待分金额](https://pay.weixin.qq.com/doc/v3/merchant/4012457939.md) |
| `profitsharing.receivers.add` | `POST /v3/profitsharing/receivers/add` | [添加分账接收方](https://pay.weixin.qq.com/doc/v3/merchant/4012528995.md) |
| `profitsharing.receivers.delete` | `POST /v3/profitsharing/receivers/delete` | [删除分账接收方](https://pay.weixin.qq.com/doc/v3/merchant/4012529590.md) |
| `profitsharing.bills.get_bill` | `GET /v3/profitsharing/bills` | [申请分账账单](https://pay.weixin.qq.com/doc/v3/merchant/4012529628.md) |
| `fund_app.mch_transfer.transfer_bills.create_transfer` | `POST /v3/fund-app/mch-transfer/transfer-bills` | [发起转账](https://pay.weixin.qq.com/doc/v3/merchant/4012716434.md) |
| `fund_app.mch_transfer.transfer_bills.get_transfer` | `GET /v3/fund-app/mch-transfer/transfer-bills/out-bill-no/{out_bill_no}`<br>`GET /v3/fund-app/mch-transfer/transfer-bills/transfer-bill-no/{transfer_bill_no}` | [商户单号查询转账单](https://pay.weixin.qq.com/doc/v3/merchant/4012716437.md)<br>[微信单号查询转账单](https://pay.weixin.qq.com/doc/v3/merchant/4012716457.md) |
| `fund_app.mch_transfer.transfer_bills.cancel` | `POST /v3/fund-app/mch-transfer/transfer-bills/out-bill-no/{out_bill_no}/cancel` | [撤销转账](https://pay.weixin.qq.com/doc/v3/merchant/4012716458.md) |
| `fund_app.mch_transfer.transfer_bills.pre_transfer_with_authorization` | `POST /v3/fund-app/mch-transfer/transfer-bills/pre-transfer-with-authorization` | [发起转账并完成免确认收款授权](https://pay.weixin.qq.com/doc/v3/merchant/4014399293.md) |
| `fund_app.mch_transfer.transfer_bills.transfer` | `POST /v3/fund-app/mch-transfer/transfer-bills/transfer` | [用户授权后转账](https://pay.weixin.qq.com/doc/v3/merchant/4014399371.md) |
| `fund_app.mch_transfer.user_confirm_authorization.create_authorization` | `POST /v3/fund-app/mch-transfer/user-confirm-authorization` | [发起免确认收款授权](https://pay.weixin.qq.com/doc/v3/merchant/4015901167.md) |
| `fund_app.mch_transfer.user_confirm_authorization.get_authorization` | `GET /v3/fund-app/mch-transfer/user-confirm-authorization/out-authorization-no/{out_authorization_no}` | [商户单号查询授权结果](https://pay.weixin.qq.com/doc/v3/merchant/4014399423.md) |
| `fund_app.mch_transfer.user_confirm_authorization.close` | `POST /v3/fund-app/mch-transfer/user-confirm-authorization/out-authorization-no/{out_authorization_no}/close` | [解除免确认收款授权](https://pay.weixin.qq.com/doc/v3/merchant/4015653811.md) |
| `fund_app.mch_transfer.elecsign.create_receipt` | `POST /v3/fund-app/mch-transfer/elecsign/out-bill-no`<br>`POST /v3/fund-app/mch-transfer/elecsign/transfer-bill-no` | [商户单号申请电子回单](https://pay.weixin.qq.com/doc/v3/merchant/4012716452.md)<br>[微信单号申请电子回单](https://pay.weixin.qq.com/doc/v3/merchant/4012716456.md) |
| `fund_app.mch_transfer.elecsign.get_receipt` | `GET /v3/fund-app/mch-transfer/elecsign/out-bill-no/{out_bill_no}`<br>`GET /v3/fund-app/mch-transfer/elecsign/transfer-bill-no/{transfer_bill_no}` | [商户单号查询电子回单](https://pay.weixin.qq.com/doc/v3/merchant/4012716436.md)<br>[微信单号查询电子回单](https://pay.weixin.qq.com/doc/v3/merchant/4012716455.md) |
| `fund_app.mch_transfer.elecsign.download` | `GET {download_url}` | [下载电子回单](https://pay.weixin.qq.com/doc/v3/merchant/4013866774.md) |

### 营销与商圈

| SDK 入口（相对于 client） | HTTP 方法和路径 | 官方接口 |
| --- | --- | --- |
| `marketing.favor.media.upload_image` | `POST /v3/marketing/favor/media/image-upload` | [图片上传（营销专用）](https://pay.weixin.qq.com/doc/v3/merchant/4012557233.md) |
| `marketing.favor.coupon_stocks.create_stock` | `POST /v3/marketing/favor/coupon-stocks` | [创建代金券批次](https://pay.weixin.qq.com/doc/v3/merchant/4012534633.md) |
| `marketing.favor.stocks.start` | `POST /v3/marketing/favor/stocks/{stock_id}/start` | [激活代金券批次](https://pay.weixin.qq.com/doc/v3/merchant/4012460137.md) |
| `marketing.favor.stocks.pause` | `POST /v3/marketing/favor/stocks/{stock_id}/pause` | [暂停代金券批次](https://pay.weixin.qq.com/doc/v3/merchant/4012460305.md) |
| `marketing.favor.stocks.restart` | `POST /v3/marketing/favor/stocks/{stock_id}/restart` | [重启代金券批次](https://pay.weixin.qq.com/doc/v3/merchant/4012460411.md) |
| `marketing.favor.stocks.get_stocks` | `GET /v3/marketing/favor/stocks` | [条件查询批次列表](https://pay.weixin.qq.com/doc/v3/merchant/4012460489.md) |
| `marketing.favor.stocks.get_stock` | `GET /v3/marketing/favor/stocks/{stock_id}` | [查询批次详情](https://pay.weixin.qq.com/doc/v3/merchant/4012460564.md) |
| `marketing.favor.stocks.get_merchants` | `GET /v3/marketing/favor/stocks/{stock_id}/merchants` | [查询代金券可用商户](https://pay.weixin.qq.com/doc/v3/merchant/4012463358.md) |
| `marketing.favor.stocks.get_items` | `GET /v3/marketing/favor/stocks/{stock_id}/items` | [查询代金券可用单品](https://pay.weixin.qq.com/doc/v3/merchant/4012463442.md) |
| `marketing.favor.stocks.get_refund_flow` | `GET /v3/marketing/favor/stocks/{stock_id}/refund-flow` | [下载批次退款明细](https://pay.weixin.qq.com/doc/v3/merchant/4012463523.md) |
| `marketing.favor.stocks.get_use_flow` | `GET /v3/marketing/favor/stocks/{stock_id}/use-flow` | [下载批次核销明细](https://pay.weixin.qq.com/doc/v3/merchant/4012463585.md) |
| `marketing.favor.users.coupons.get_coupons` | `GET /v3/marketing/favor/users/{openid}/coupons` | [根据商户号查用户的券](https://pay.weixin.qq.com/doc/v3/merchant/4012534690.md) |
| `marketing.favor.users.coupons.create_coupon` | `POST /v3/marketing/favor/users/{openid}/coupons` | [发放指定批次的代金券](https://pay.weixin.qq.com/doc/v3/merchant/4012463767.md) |
| `marketing.favor.users.coupons.get_coupon` | `GET /v3/marketing/favor/users/{openid}/coupons/{coupon_id}` | [查询代金券详情](https://pay.weixin.qq.com/doc/v3/merchant/4012486942.md) |
| `marketing.favor.callbacks.get_callback` | `GET /v3/marketing/favor/callbacks` | [查询代金券消息通知地址](https://pay.weixin.qq.com/doc/v3/merchant/4012464070.md) |
| `marketing.favor.callbacks.update_callback` | `POST /v3/marketing/favor/callbacks` | [设置代金券消息通知地址](https://pay.weixin.qq.com/doc/v3/merchant/4012464198.md) |
| `marketing.partnerships.build` | `POST /v3/marketing/partnerships/build` | [建立合作关系](https://pay.weixin.qq.com/doc/v3/merchant/4012380498.md) |
| `marketing.partnerships.get_partnerships` | `GET /v3/marketing/partnerships` | [查询合作关系列表](https://pay.weixin.qq.com/doc/v3/merchant/4012380536.md) |
| `marketing.paygiftactivity.unique_threshold_activity.create_activity` | `POST /v3/marketing/paygiftactivity/unique-threshold-activity` | [创建全场满额送活动](https://pay.weixin.qq.com/doc/v3/merchant/4012487898.md) |
| `marketing.paygiftactivity.activities.get_activities` | `GET /v3/marketing/paygiftactivity/activities` | [获取支付有礼活动列表](https://pay.weixin.qq.com/doc/v3/merchant/4012489126.md) |
| `marketing.paygiftactivity.activities.get_activity` | `GET /v3/marketing/paygiftactivity/activities/{activity_id}` | [获取活动详情接口](https://pay.weixin.qq.com/doc/v3/merchant/4012487971.md) |
| `marketing.paygiftactivity.activities.get_merchants` | `GET /v3/marketing/paygiftactivity/activities/{activity_id}/merchants` | [获取活动发券商户号](https://pay.weixin.qq.com/doc/v3/merchant/4012466149.md) |
| `marketing.paygiftactivity.activities.get_goods` | `GET /v3/marketing/paygiftactivity/activities/{activity_id}/goods` | [获取活动指定商品列表](https://pay.weixin.qq.com/doc/v3/merchant/4012466448.md) |
| `marketing.paygiftactivity.activities.terminate` | `POST /v3/marketing/paygiftactivity/activities/{activity_id}/terminate` | [终止活动](https://pay.weixin.qq.com/doc/v3/merchant/4012466523.md) |
| `marketing.paygiftactivity.activities.add_merchants` | `POST /v3/marketing/paygiftactivity/activities/{activity_id}/merchants/add` | [新增活动发券商户号](https://pay.weixin.qq.com/doc/v3/merchant/4012466671.md) |
| `marketing.paygiftactivity.activities.delete_merchants` | `POST /v3/marketing/paygiftactivity/activities/{activity_id}/merchants/delete` | [删除活动发券商户号](https://pay.weixin.qq.com/doc/v3/merchant/4012466787.md) |
| `businesscircle.points.notify` | `POST /v3/businesscircle/points/notify` | [商圈会员积分同步](https://pay.weixin.qq.com/doc/v3/merchant/4012534698.md) |
| `businesscircle.user_authorizations.get_authorization` | `GET /v3/businesscircle/user-authorizations/{openid}` | [商圈会员积分服务授权查询](https://pay.weixin.qq.com/doc/v3/merchant/4012534848.md) |
| `businesscircle.users.points.get_commit_status` | `GET /v3/businesscircle/users/{openid}/points/commit_status` | [商圈会员待积分状态查询](https://pay.weixin.qq.com/doc/v3/merchant/4012534994.md) |
| `businesscircle.parkings.sync` | `POST /v3/businesscircle/parkings` | [商圈会员停车状态同步](https://pay.weixin.qq.com/doc/v3/merchant/4012535502.md) |

### 服务人员、投诉和安全工具

| SDK 入口（相对于 client） | HTTP 方法和路径 | 官方接口 |
| --- | --- | --- |
| `smartguide.guides.get_guides` | `GET /v3/smartguide/guides` | [服务人员查询](https://pay.weixin.qq.com/doc/v3/merchant/4012535123.md) |
| `smartguide.guides.create_guide` | `POST /v3/smartguide/guides` | [服务人员注册](https://pay.weixin.qq.com/doc/v3/merchant/4012535138.md) |
| `smartguide.guides.update_guide` | `PATCH /v3/smartguide/guides/{guide_id}` | [服务人员更新](https://pay.weixin.qq.com/doc/v3/merchant/4012535160.md) |
| `smartguide.guides.assign` | `POST /v3/smartguide/guides/{guide_id}/assign` | [服务人员分配](https://pay.weixin.qq.com/doc/v3/merchant/4012535161.md) |
| `merchant_service.complaints_v2.get_complaints` | `GET /v3/merchant-service/complaints-v2` | [查询投诉单列表](https://pay.weixin.qq.com/doc/v3/merchant/4012533431.md) |
| `merchant_service.complaints_v2.get_complaint` | `GET /v3/merchant-service/complaints-v2/{complaint_id}` | [查询投诉单详情](https://pay.weixin.qq.com/doc/v3/merchant/4012533436.md) |
| `merchant_service.complaints_v2.get_negotiation_history` | `GET /v3/merchant-service/complaints-v2/{complaint_id}/negotiation-historys` | [查询投诉单协商历史](https://pay.weixin.qq.com/doc/v3/merchant/4012533439.md) |
| `merchant_service.complaints_v2.respond` | `POST /v3/merchant-service/complaints-v2/{complaint_id}/response` | [回复用户](https://pay.weixin.qq.com/doc/v3/merchant/4012467254.md) |
| `merchant_service.complaints_v2.complete` | `POST /v3/merchant-service/complaints-v2/{complaint_id}/complete` | [反馈处理完成](https://pay.weixin.qq.com/doc/v3/merchant/4012467255.md) |
| `merchant_service.complaints_v2.update_refund_progress` | `POST /v3/merchant-service/complaints-v2/{complaint_id}/update-refund-progress` | [更新退款审批结果](https://pay.weixin.qq.com/doc/v3/merchant/4012467256.md) |
| `merchant_service.complaints_v2.respond_immediate_service` | `POST /v3/merchant-service/complaints-v2/{complaint_id}/response-immediate-service` | [回复需要即时服务的投诉单](https://pay.weixin.qq.com/doc/v3/merchant/4017151596.md) |
| `merchant_service.complaint_notifications.create_callback` | `POST /v3/merchant-service/complaint-notifications` | [创建投诉通知回调地址](https://pay.weixin.qq.com/doc/v3/merchant/4012458679.md) |
| `merchant_service.complaint_notifications.get_callback` | `GET /v3/merchant-service/complaint-notifications` | [查询投诉通知回调地址](https://pay.weixin.qq.com/doc/v3/merchant/4012459014.md) |
| `merchant_service.complaint_notifications.update_callback` | `PUT /v3/merchant-service/complaint-notifications` | [更新投诉通知回调地址](https://pay.weixin.qq.com/doc/v3/merchant/4012459282.md) |
| `merchant_service.complaint_notifications.delete_callback` | `DELETE /v3/merchant-service/complaint-notifications` | [删除投诉通知回调地址](https://pay.weixin.qq.com/doc/v3/merchant/4012460452.md) |
| `merchant_service.images.upload` | `POST /v3/merchant-service/images/upload` | [图片上传接口](https://pay.weixin.qq.com/doc/v3/merchant/4012467250.md) |
| `merchant_service.images.get_image` | `GET /v3/merchant-service/images/{media_id}` | [图片请求接口](https://pay.weixin.qq.com/doc/v3/merchant/4012467251.md) |
| `security.echo` | `POST /v3/security/echo` | [商户签名验签／加解密测试](https://pay.weixin.qq.com/doc/v3/merchant/4014551946.md) |
| `certificates.get_certificates` | `GET /v3/certificates` | [下载平台证书](https://pay.weixin.qq.com/doc/v3/merchant/4012551764.md) |

## 微信发往商户的通知

37 个 v3 通知文档入口随所属产品阶段交付。应用提供回调 URL，SDK 接受原始 headers、body 和预期的业务场景。先校验平台签名、时间戳，再用 APIv3 密钥按 `resource.algorithm` 解密并验证认证标签。应用在可靠记录通知后应答，按通知 ID 和业务单号幂等处理。用有效通知、重复通知、密文或签名被改动、凭据轮换、商户号不匹配和未知事件回放整条链路。[回调注意事项](https://pay.weixin.qq.com/doc/v3/merchant/4012075420.md) · [证书和回调报文解密](https://pay.weixin.qq.com/doc/v3/merchant/4012071382.md)

| 通知分组 | 解密后核验的业务对象与代表页 |
| --- | --- |
| 普通支付、合单支付、退款 | 普通支付核对商户号、订单号、金额与交易状态。合单核对合单号及子单。两者可同时出现 `TRANSACTION.SUCCESS` 和 `original_type=transaction`，由接收场景及解密后的订单结构区分。退款覆盖成功、异常、关闭及商户退款单号。[普通支付](https://pay.weixin.qq.com/doc/v3/merchant/4012791861.md) · [合单](https://pay.weixin.qq.com/doc/v3/merchant/4013421231.md) · [退款](https://pay.weixin.qq.com/doc/v3/merchant/4013071196.md) |
| 医保、支付分、停车 | 医保混合订单收款成功。支付分确认、支付成功和退款。停车入场状态、订单扣款及退款。医保退款的 `POST /v3/med-ins/refunds/notify` 由商户主动发送，已列入主动调用表。[医保收款](https://pay.weixin.qq.com/doc/v3/merchant/4016781554.md) · [支付分确认](https://pay.weixin.qq.com/doc/v3/merchant/4012587953.md) · [停车扣款](https://pay.weixin.qq.com/doc/v3/merchant/4012284311.md) |
| 分账、转账 | 分账资金变动、转账单终态、免确认收款授权状态各有自己的资源字段和业务单号。[分账动态](https://pay.weixin.qq.com/doc/v3/merchant/4012289679.md) · [转账结果](https://pay.weixin.qq.com/doc/v3/merchant/4012712115.md) · [免确认授权](https://pay.weixin.qq.com/doc/v3/merchant/4014512908.md) |
| 营销与商圈 | 代金券核销，商圈会员积分授权、场内支付及退款。为每类事件核对券、会员或交易标识。[核销](https://pay.weixin.qq.com/doc/v3/merchant/4012285250.md) · [商圈授权](https://pay.weixin.qq.com/doc/v3/merchant/4012285836.md) · [场内支付](https://pay.weixin.qq.com/doc/v3/merchant/4012285856.md) · [场内退款](https://pay.weixin.qq.com/doc/v3/merchant/4012285869.md) |
| 消费者投诉、公钥测试 | 投诉创建和状态变化关联投诉单号。公钥测试用 `SECURITY_ECHO.SUCCESS` 验证商户的接收流程。[投诉通知](https://pay.weixin.qq.com/doc/v3/merchant/4012289719.md) · [回调测试](https://pay.weixin.qq.com/doc/v3/merchant/4015164042.md) |

## 前端调起所需的服务端数据

38 个页面按五类交付对接样例。直接支付结果以验签后的通知或查单结果为准。

| 页面范围 | 页数 | 服务端交付 |
| --- | ---: | --- |
| 普通与合单的 JSAPI、APP、小程序、H5、Native | 10 | 前三类提供各自的调起签名与参数，H5 交付跳转 URL，Native 交付可生成二维码的 URL。分别验证普通与合单凭据。[JSAPI 示例](https://pay.weixin.qq.com/doc/v3/merchant/4012791857.md) · [Native 示例](https://pay.weixin.qq.com/doc/v3/merchant/4012791878.md) |
| 医保混合支付 | 2 | 按医保下单结果生成 JSAPI 和小程序调起所需的数据。[小程序](https://pay.weixin.qq.com/doc/v3/merchant/4016781545.md) · [JSAPI](https://pay.weixin.qq.com/doc/v3/merchant/4016781549.md) |
| 商家转账 | 8 | 面向 JSAPI、Android、iOS 和鸿蒙，提供用户确认收款及免确认授权两种流程的参数和结果查询。[用户确认收款](https://pay.weixin.qq.com/doc/v3/merchant/4012716430.md) · [免确认授权](https://pay.weixin.qq.com/doc/v3/merchant/4015930512.md) |
| 支付分、停车 | 16 | 12 页覆盖支付分确认和详情页，4 页覆盖停车开通和垫资还款跳转。按渠道记录调起所需的订单信息、签名和返回处理。[支付分确认](https://pay.weixin.qq.com/doc/v3/merchant/4012587945.md) · [停车还款](https://pay.weixin.qq.com/doc/v3/merchant/4012284369.md) |
| 小程序发券插件、H5 发券 | 2 | 按两份文档各自规定的字段生成 V2 HMAC-SHA256 签名。提供插件入参或领券链接及发券结果核对样例。[小程序发券](https://pay.weixin.qq.com/doc/v3/merchant/4012285674.md) · [H5 发券](https://pay.weixin.qq.com/doc/v3/merchant/4012285783.md) |

## x402、V2 和刷脸支付

**x402**　 使用 `wechat_sdk.pay.aipay.X402Client` 创建独立客户端。入口 `aipay.preorder.prepay(...)` 对应 `POST /aipay/preorder`，请求主机为 `aipay.wxpapp.weixin.qq.com`。凭据由 `developer_platform` 分配，认证头使用 `SKILLHUB-SHA256-RSA2048`。以普通预下单已经取得的 `code_url`、`prepay_id` 或 `h5_url` 构造 `payment_required`，返回一次性 `payment_code`。用对应平台凭据回放签名串、响应和错误码。[x402 接口与签名指引](https://pay.weixin.qq.com/doc/v3/merchant/4035576740.md)

**V2 主动调用**　 V3 普通商户索引指向的付款码、现金红包和清关报关三个 V2 栏目共有 15 个 API 列表页。其中 14 项是商户主动调用，另 1 项是退款回调。下表的模块从 V2 客户端的资源根目录起算。传输使用 V2 商户密钥，按接口选择 MD5 或 HMAC-SHA256 以及客户端证书。V2 凭据和客户端连接配置与 API v3 独立。分别处理 XML 通信状态 `return_code`、业务状态 `result_code` 和文件响应。[V2 普通商户索引](https://pay.weixin.qq.com/doc/v2/merchant/llms.txt)

| V2 SDK 入口 | 请求 | 官方接口 |
| --- | --- | --- |
| `micropay.pay` | `POST /pay/micropay` | [付款码支付](https://pay.weixin.qq.com/doc/v2/merchant/4011937125.md) |
| `orderquery.get_order` | `POST /pay/orderquery` | [查询订单](https://pay.weixin.qq.com/doc/v2/merchant/4011937320.md) |
| `secapi.reverse` | `POST /secapi/pay/reverse` | [撤销订单](https://pay.weixin.qq.com/doc/v2/merchant/4011937361.md) |
| `secapi.refund.create_refund` | `POST /secapi/pay/refund` | [申请退款](https://pay.weixin.qq.com/doc/v2/merchant/4011937624.md) |
| `refundquery.get_refund` | `POST /pay/refundquery` | [查询退款](https://pay.weixin.qq.com/doc/v2/merchant/4011939577.md) |
| `downloadbill.download` | `POST /pay/downloadbill` | [下载交易账单](https://pay.weixin.qq.com/doc/v2/merchant/4011939627.md) |
| `downloadfundflow.download` | `POST /pay/downloadfundflow` | [下载资金账单](https://pay.weixin.qq.com/doc/v2/merchant/4011939779.md) |
| `payitil.report` | `POST /payitil/report` | [交易保障上报](https://pay.weixin.qq.com/doc/v2/merchant/4011939966.md) |
| `tools.authcodetoopenid.get_openid` | `POST /tools/authcodetoopenid` | [付款码查询 OpenID](https://pay.weixin.qq.com/doc/v2/merchant/4011940944.md) |
| `mmpaymkttransfers.sendredpack` | `POST /mmpaymkttransfers/sendredpack` | [发放红包](https://pay.weixin.qq.com/doc/v2/merchant/4011974053.md) |
| `mmpaymkttransfers.gethbinfo` | `POST /mmpaymkttransfers/gethbinfo` | [查询红包记录](https://pay.weixin.qq.com/doc/v2/merchant/4011981612.md) |
| `mch.customs.customdeclareorder` | `POST /cgi-bin/mch/customs/customdeclareorder` | [提交报关](https://pay.weixin.qq.com/doc/v2/merchant/4011985151.md) |
| `mch.customs.customdeclarequery` | `POST /cgi-bin/mch/customs/customdeclarequery` | [查询报关](https://pay.weixin.qq.com/doc/v2/merchant/4011985273.md) |
| `mch.newcustoms.customdeclareredeclare` | `POST /cgi-bin/mch/newcustoms/customdeclareredeclare` | [重推报关](https://pay.weixin.qq.com/doc/v2/merchant/4011985318.md) |

**V2 入站退款通知**　 商户接收 XML，按 V2 文档解密 `req_info` 并读取退款状态。以同一退款的首次通知、重复通知、解密失败和 XML 应答验证重入处理，单独维护 V2 的样例。[退款结果通知](https://pay.weixin.qq.com/doc/v2/merchant/4011940955.md)

**常规刷脸**　 终端取得 `rawdata` 后，商户服务端向 `payapp.weixin.qq.com/face/get_wxpayface_authinfo` 申请 `authinfo`。终端随后取得支付码，商户通过 `micropay.pay` 扣款。查单和撤销复用上表的 V2 入口。分别验证凭证有效期、终端码透传、支付结果未知后的查单，以及回传给设备的支付结果。[刷脸 SDK 支付流程](https://pay.weixin.qq.com/wiki/doc/wxfacepay/develop/android/facepay.html)

**校园离线刷脸**　 刷脸平台另有 API v3 专项指引。按 `/v3/offlinefacemch` 编排机构查询、授权、用户查询／修改及解约，按 `/v3/offlineface` 编排设备凭证、预签约、采集结果、交易与还款链接。机构查询用一个 `get_organizations` 承载机构 ID 和名称两种 query。用独立的机构、用户和签约测试数据验收，这些专项路由单独计数。[校园刷脸开发指引](https://pay.weixin.qq.com/wiki/doc/wxfacepay/develop/k12-development-guidelines.html)

**医保一码付**　 接入验收覆盖省中台解码后查询一码付状态、获取自费付款凭据，再按支付渠道发起自费扣款。直连微信的自费扣款复用 V2 付款码接口，省中台和收单机构的操作按对应接入方提供的契约联调。商户索引给出了流程及依赖。实施前需由对接方提供实际接口地址和测试环境。[医保一码付开发指引](https://pay.weixin.qq.com/doc/v3/merchant/4026276043.md)
