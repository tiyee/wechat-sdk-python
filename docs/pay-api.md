# 微信支付接口映射

按支付协议选择客户端，将表中的方法名接在实例之后调用。例如，普通商户使用 `PayV3Client` 的 `transactions.native.prepay(...)` 创建 Native 订单。“—”表示本地处理，例如解析回调或生成前端调起参数。[支付接入示例](pay.md)

## PayV3Client

| SDK 方法 | 请求 | 官方接口 |
| --- | --- | --- |
| `transactions.native.prepay` | `POST /v3/pay/transactions/native` | [详情](https://pay.weixin.qq.com/doc/v3/merchant/4012791877.md) |
| `transactions.jsapi.prepay` | `POST /v3/pay/transactions/jsapi` | [详情](https://pay.weixin.qq.com/doc/v3/merchant/4012791856.md) |
| `transactions.app.prepay` | `POST /v3/pay/transactions/app` | [详情](https://pay.weixin.qq.com/doc/v3/merchant/4013070347.md) |
| `transactions.h5.prepay` | `POST /v3/pay/transactions/h5` | [详情](https://pay.weixin.qq.com/doc/v3/merchant/4012791834.md) |
| `transactions.get_order` | `GET /v3/pay/transactions/id/{transaction_id}` | [详情](https://pay.weixin.qq.com/doc/v3/merchant/4012791858.md) |
| `transactions.get_order` | `GET /v3/pay/transactions/out-trade-no/{out_trade_no}` | [详情](https://pay.weixin.qq.com/doc/v3/merchant/4012791859.md) |
| `transactions.close_order` | `POST /v3/pay/transactions/out-trade-no/{out_trade_no}/close` | [详情](https://pay.weixin.qq.com/doc/v3/merchant/4012791860.md) |
| `partner_transactions.native.prepay` | `POST /v3/pay/partner/transactions/native` | [详情](https://pay.wechatpay.cn/doc/v3/partner/4012738659) |
| `partner_transactions.jsapi.prepay` | `POST /v3/pay/partner/transactions/jsapi` | [详情](https://pay.wechatpay.cn/doc/v3/partner/4012759974) |
| `partner_transactions.app.prepay` | `POST /v3/pay/partner/transactions/app` | [详情](https://pay.wechatpay.cn/doc/v3/partner/4013080231) |
| `partner_transactions.h5.prepay` | `POST /v3/pay/partner/transactions/h5` | [详情](https://pay.wechatpay.cn/doc/v3/partner/4012738604) |
| `partner_transactions.get_order` | `GET /v3/pay/partner/transactions/id/{transaction_id}` | [详情](https://pay.wechatpay.cn/doc/v3/partner/4012738964) |
| `partner_transactions.get_order` | `GET /v3/pay/partner/transactions/out-trade-no/{out_trade_no}` | [详情](https://pay.wechatpay.cn/doc/v3/partner/4012739008) |
| `partner_transactions.close_order` | `POST /v3/pay/partner/transactions/out-trade-no/{out_trade_no}/close` | [详情](https://pay.wechatpay.cn/doc/v3/partner/4012760108) |
| `partner_transactions.jsapi.prepay` | `POST /v3/pay/partner/transactions/jsapi` | [详情](https://pay.wechatpay.cn/doc/v3/partner/4012738519) |
| `combine_transactions.native.prepay` | `POST /v3/combine-transactions/native` | [详情](https://pay.weixin.qq.com/doc/v3/merchant/4012556982.md) |
| `combine_transactions.jsapi.prepay` | `POST /v3/combine-transactions/jsapi` | [详情](https://pay.weixin.qq.com/doc/v3/merchant/4012556926.md) |
| `combine_transactions.app.prepay` | `POST /v3/combine-transactions/app` | [详情](https://pay.weixin.qq.com/doc/v3/merchant/4012556944.md) |
| `combine_transactions.h5.prepay` | `POST /v3/combine-transactions/h5` | [详情](https://pay.weixin.qq.com/doc/v3/merchant/4012556961.md) |
| `combine_transactions.get_order` | `GET /v3/combine-transactions/out-trade-no/{combine_out_trade_no}` | [详情](https://pay.weixin.qq.com/doc/v3/merchant/4013421222.md) |
| `combine_transactions.close_order` | `POST /v3/combine-transactions/out-trade-no/{combine_out_trade_no}/close` | [详情](https://pay.weixin.qq.com/doc/v3/merchant/4013421225.md) |
| `refund.domestic.refunds.create_refund` | `POST /v3/refund/domestic/refunds` | [详情](https://pay.weixin.qq.com/doc/v3/merchant/4013071036.md) |
| `refund.domestic.refunds.get_refund` | `GET /v3/refund/domestic/refunds/{out_refund_no}` | [详情](https://pay.weixin.qq.com/doc/v3/merchant/4013071041.md) |
| `refund.domestic.refunds.apply_abnormal_refund` | `POST /v3/refund/domestic/refunds/{refund_id}/apply-abnormal-refund` | [详情](https://pay.weixin.qq.com/doc/v3/merchant/4013071193.md) |
| `bill.get_trade_bill` | `GET /v3/bill/tradebill` | [详情](https://pay.weixin.qq.com/doc/v3/merchant/4013071227.md) |
| `bill.get_fund_flow_bill` | `GET /v3/bill/fundflowbill` | [详情](https://pay.weixin.qq.com/doc/v3/merchant/4013071235.md) |
| `bill.download` | `GET {download_url}` | [详情](https://pay.weixin.qq.com/doc/v3/merchant/4013071238.md) |
| `med_ins.orders.create_order` | `POST /v3/med-ins/orders` | [详情](https://pay.weixin.qq.com/doc/v3/merchant/4016781466.md) |
| `med_ins.orders.get_order` | `GET /v3/med-ins/orders/out-trade-no/{out_trade_no}` | [详情](https://pay.weixin.qq.com/doc/v3/merchant/4016781490.md) |
| `med_ins.orders.get_order` | `GET /v3/med-ins/orders/mix-trade-no/{mix_trade_no}` | [详情](https://pay.weixin.qq.com/doc/v3/merchant/4016781479.md) |
| `med_ins.refunds.notify` | `POST /v3/med-ins/refunds/notify` | [详情](https://pay.weixin.qq.com/doc/v3/merchant/4016781561.md) |
| `pay_score.service_order.create_order` | `POST /v3/payscore/serviceorder` | [详情](https://pay.weixin.qq.com/doc/v3/merchant/4012587900.md) |
| `pay_score.service_order.get_order` | `GET /v3/payscore/serviceorder` | [详情](https://pay.weixin.qq.com/doc/v3/merchant/4012587902.md) |
| `pay_score.service_order.get_order` | `GET /v3/payscore/serviceorder` | [详情](https://pay.weixin.qq.com/doc/v3/merchant/4012587902.md) |
| `pay_score.service_order.cancel` | `POST /v3/payscore/serviceorder/{out_order_no}/cancel` | [详情](https://pay.weixin.qq.com/doc/v3/merchant/4012587905.md) |
| `pay_score.service_order.complete` | `POST /v3/payscore/serviceorder/{out_order_no}/complete` | [详情](https://pay.weixin.qq.com/doc/v3/merchant/4012587955.md) |
| `pay_score.service_order.update_amount` | `POST /v3/payscore/serviceorder/{out_order_no}/modify` | [详情](https://pay.weixin.qq.com/doc/v3/merchant/4012587957.md) |
| `pay_score.service_order.sync` | `POST /v3/payscore/serviceorder/{out_order_no}/sync` | [详情](https://pay.weixin.qq.com/doc/v3/merchant/4012587962.md) |
| `vehicle.parking.parkings.create_parking` | `POST /v3/vehicle/parking/parkings` | [详情](https://pay.weixin.qq.com/doc/v3/merchant/4012533937.md) |
| `vehicle.parking.services.find` | `GET /v3/vehicle/parking/services/find` | [详情](https://pay.weixin.qq.com/doc/v3/merchant/4012534043.md) |
| `vehicle.transactions.get_order` | `GET /v3/vehicle/transactions/out-trade-no/{out_trade_no}` | [详情](https://pay.weixin.qq.com/doc/v3/merchant/4012534308.md) |
| `vehicle.transactions.parking.deduct` | `POST /v3/vehicle/transactions/parking` | [详情](https://pay.weixin.qq.com/doc/v3/merchant/4012534352.md) |
| `profit_sharing.orders.create_order` | `POST /v3/profitsharing/orders` | [详情](https://pay.weixin.qq.com/doc/v3/merchant/4012524936.md) |
| `profit_sharing.orders.get_order` | `GET /v3/profitsharing/orders/{out_order_no}` | [详情](https://pay.weixin.qq.com/doc/v3/merchant/4012525210.md) |
| `profit_sharing.orders.unfreeze` | `POST /v3/profitsharing/orders/unfreeze` | [详情](https://pay.weixin.qq.com/doc/v3/merchant/4012526374.md) |
| `profit_sharing.return_orders.create_return_order` | `POST /v3/profitsharing/return-orders` | [详情](https://pay.weixin.qq.com/doc/v3/merchant/4012525287.md) |
| `profit_sharing.return_orders.get_return_order` | `GET /v3/profitsharing/return-orders/{out_return_no}` | [详情](https://pay.weixin.qq.com/doc/v3/merchant/4012526279.md) |
| `profit_sharing.transactions.get_amounts` | `GET /v3/profitsharing/transactions/{transaction_id}/amounts` | [详情](https://pay.weixin.qq.com/doc/v3/merchant/4012457939.md) |
| `profit_sharing.receivers.add` | `POST /v3/profitsharing/receivers/add` | [详情](https://pay.weixin.qq.com/doc/v3/merchant/4012528995.md) |
| `profit_sharing.receivers.delete` | `POST /v3/profitsharing/receivers/delete` | [详情](https://pay.weixin.qq.com/doc/v3/merchant/4012529590.md) |
| `profit_sharing.bills.get_bill` | `GET /v3/profitsharing/bills` | [详情](https://pay.weixin.qq.com/doc/v3/merchant/4012529628.md) |
| `fund_app.mch_transfer.transfer_bills.create_transfer` | `POST /v3/fund-app/mch-transfer/transfer-bills` | [详情](https://pay.weixin.qq.com/doc/v3/merchant/4012716434.md) |
| `fund_app.mch_transfer.transfer_bills.get_transfer` | `GET /v3/fund-app/mch-transfer/transfer-bills/out-bill-no/{out_bill_no}` | [详情](https://pay.weixin.qq.com/doc/v3/merchant/4012716437.md) |
| `fund_app.mch_transfer.transfer_bills.get_transfer` | `GET /v3/fund-app/mch-transfer/transfer-bills/transfer-bill-no/{transfer_bill_no}` | [详情](https://pay.weixin.qq.com/doc/v3/merchant/4012716457.md) |
| `fund_app.mch_transfer.transfer_bills.cancel` | `POST /v3/fund-app/mch-transfer/transfer-bills/out-bill-no/{out_bill_no}/cancel` | [详情](https://pay.weixin.qq.com/doc/v3/merchant/4012716458.md) |
| `fund_app.mch_transfer.transfer_bills.pre_transfer_with_authorization` | `POST /v3/fund-app/mch-transfer/transfer-bills/pre-transfer-with-authorization` | [详情](https://pay.weixin.qq.com/doc/v3/merchant/4014399293.md) |
| `fund_app.mch_transfer.transfer_bills.transfer` | `POST /v3/fund-app/mch-transfer/transfer-bills/transfer` | [详情](https://pay.weixin.qq.com/doc/v3/merchant/4014399371.md) |
| `fund_app.mch_transfer.user_confirm_authorization.create_authorization` | `POST /v3/fund-app/mch-transfer/user-confirm-authorization` | [详情](https://pay.weixin.qq.com/doc/v3/merchant/4015901167.md) |
| `fund_app.mch_transfer.user_confirm_authorization.get_authorization` | `GET /v3/fund-app/mch-transfer/user-confirm-authorization/out-authorization-no/{out_authorization_no}` | [详情](https://pay.weixin.qq.com/doc/v3/merchant/4014399423.md) |
| `fund_app.mch_transfer.user_confirm_authorization.close` | `POST /v3/fund-app/mch-transfer/user-confirm-authorization/out-authorization-no/{out_authorization_no}/close` | [详情](https://pay.weixin.qq.com/doc/v3/merchant/4015653811.md) |
| `fund_app.mch_transfer.elec_sign.create_receipt` | `POST /v3/fund-app/mch-transfer/elecsign/out-bill-no` | [详情](https://pay.weixin.qq.com/doc/v3/merchant/4012716452.md) |
| `fund_app.mch_transfer.elec_sign.create_receipt` | `POST /v3/fund-app/mch-transfer/elecsign/transfer-bill-no` | [详情](https://pay.weixin.qq.com/doc/v3/merchant/4012716456.md) |
| `fund_app.mch_transfer.elec_sign.get_receipt` | `GET /v3/fund-app/mch-transfer/elecsign/out-bill-no/{out_bill_no}` | [详情](https://pay.weixin.qq.com/doc/v3/merchant/4012716436.md) |
| `fund_app.mch_transfer.elec_sign.get_receipt` | `GET /v3/fund-app/mch-transfer/elecsign/transfer-bill-no/{transfer_bill_no}` | [详情](https://pay.weixin.qq.com/doc/v3/merchant/4012716455.md) |
| `fund_app.mch_transfer.elec_sign.download` | `GET {download_url}` | [详情](https://pay.weixin.qq.com/doc/v3/merchant/4013866774.md) |
| `marketing.favor.media.upload_image` | `POST /v3/marketing/favor/media/image-upload` | [详情](https://pay.weixin.qq.com/doc/v3/merchant/4012557233.md) |
| `marketing.favor.coupon_stocks.create_stock` | `POST /v3/marketing/favor/coupon-stocks` | [详情](https://pay.weixin.qq.com/doc/v3/merchant/4012534633.md) |
| `marketing.favor.stocks.start` | `POST /v3/marketing/favor/stocks/{stock_id}/start` | [详情](https://pay.weixin.qq.com/doc/v3/merchant/4012460137.md) |
| `marketing.favor.stocks.pause` | `POST /v3/marketing/favor/stocks/{stock_id}/pause` | [详情](https://pay.weixin.qq.com/doc/v3/merchant/4012460305.md) |
| `marketing.favor.stocks.restart` | `POST /v3/marketing/favor/stocks/{stock_id}/restart` | [详情](https://pay.weixin.qq.com/doc/v3/merchant/4012460411.md) |
| `marketing.favor.stocks.get_stocks` | `GET /v3/marketing/favor/stocks` | [详情](https://pay.weixin.qq.com/doc/v3/merchant/4012460489.md) |
| `marketing.favor.stocks.get_stock` | `GET /v3/marketing/favor/stocks/{stock_id}` | [详情](https://pay.weixin.qq.com/doc/v3/merchant/4012460564.md) |
| `marketing.favor.stocks.get_merchants` | `GET /v3/marketing/favor/stocks/{stock_id}/merchants` | [详情](https://pay.weixin.qq.com/doc/v3/merchant/4012463358.md) |
| `marketing.favor.stocks.get_items` | `GET /v3/marketing/favor/stocks/{stock_id}/items` | [详情](https://pay.weixin.qq.com/doc/v3/merchant/4012463442.md) |
| `marketing.favor.stocks.get_refund_flow` | `GET /v3/marketing/favor/stocks/{stock_id}/refund-flow` | [详情](https://pay.weixin.qq.com/doc/v3/merchant/4012463523.md) |
| `marketing.favor.stocks.get_use_flow` | `GET /v3/marketing/favor/stocks/{stock_id}/use-flow` | [详情](https://pay.weixin.qq.com/doc/v3/merchant/4012463585.md) |
| `marketing.favor.users.coupons.get_coupons` | `GET /v3/marketing/favor/users/{openid}/coupons` | [详情](https://pay.weixin.qq.com/doc/v3/merchant/4012534690.md) |
| `marketing.favor.users.coupons.create_coupon` | `POST /v3/marketing/favor/users/{openid}/coupons` | [详情](https://pay.weixin.qq.com/doc/v3/merchant/4012463767.md) |
| `marketing.favor.users.coupons.get_coupon` | `GET /v3/marketing/favor/users/{openid}/coupons/{coupon_id}` | [详情](https://pay.weixin.qq.com/doc/v3/merchant/4012486942.md) |
| `marketing.favor.callbacks.get_callback` | `GET /v3/marketing/favor/callbacks` | [详情](https://pay.weixin.qq.com/doc/v3/merchant/4012464070.md) |
| `marketing.favor.callbacks.update_callback` | `POST /v3/marketing/favor/callbacks` | [详情](https://pay.weixin.qq.com/doc/v3/merchant/4012464198.md) |
| `marketing.partnerships.build` | `POST /v3/marketing/partnerships/build` | [详情](https://pay.weixin.qq.com/doc/v3/merchant/4012380498.md) |
| `marketing.partnerships.get_partnerships` | `GET /v3/marketing/partnerships` | [详情](https://pay.weixin.qq.com/doc/v3/merchant/4012380536.md) |
| `marketing.pay_gift_activity.unique_threshold_activity.create_activity` | `POST /v3/marketing/paygiftactivity/unique-threshold-activity` | [详情](https://pay.weixin.qq.com/doc/v3/merchant/4012487898.md) |
| `marketing.pay_gift_activity.activities.get_activities` | `GET /v3/marketing/paygiftactivity/activities` | [详情](https://pay.weixin.qq.com/doc/v3/merchant/4012489126.md) |
| `marketing.pay_gift_activity.activities.get_activity` | `GET /v3/marketing/paygiftactivity/activities/{activity_id}` | [详情](https://pay.weixin.qq.com/doc/v3/merchant/4012487971.md) |
| `marketing.pay_gift_activity.activities.get_merchants` | `GET /v3/marketing/paygiftactivity/activities/{activity_id}/merchants` | [详情](https://pay.weixin.qq.com/doc/v3/merchant/4012466149.md) |
| `marketing.pay_gift_activity.activities.get_goods` | `GET /v3/marketing/paygiftactivity/activities/{activity_id}/goods` | [详情](https://pay.weixin.qq.com/doc/v3/merchant/4012466448.md) |
| `marketing.pay_gift_activity.activities.terminate` | `POST /v3/marketing/paygiftactivity/activities/{activity_id}/terminate` | [详情](https://pay.weixin.qq.com/doc/v3/merchant/4012466523.md) |
| `marketing.pay_gift_activity.activities.add_merchants` | `POST /v3/marketing/paygiftactivity/activities/{activity_id}/merchants/add` | [详情](https://pay.weixin.qq.com/doc/v3/merchant/4012466671.md) |
| `marketing.pay_gift_activity.activities.delete_merchants` | `POST /v3/marketing/paygiftactivity/activities/{activity_id}/merchants/delete` | [详情](https://pay.weixin.qq.com/doc/v3/merchant/4012466787.md) |
| `business_circle.points.notify` | `POST /v3/businesscircle/points/notify` | [详情](https://pay.weixin.qq.com/doc/v3/merchant/4012534698.md) |
| `business_circle.user_authorizations.get_authorization` | `GET /v3/businesscircle/user-authorizations/{openid}` | [详情](https://pay.weixin.qq.com/doc/v3/merchant/4012534848.md) |
| `business_circle.users.points.get_commit_status` | `GET /v3/businesscircle/users/{openid}/points/commit_status` | [详情](https://pay.weixin.qq.com/doc/v3/merchant/4012534994.md) |
| `business_circle.parkings.sync` | `POST /v3/businesscircle/parkings` | [详情](https://pay.weixin.qq.com/doc/v3/merchant/4012535502.md) |
| `smart_guide.guides.get_guides` | `GET /v3/smartguide/guides` | [详情](https://pay.weixin.qq.com/doc/v3/merchant/4012535123.md) |
| `smart_guide.guides.create_guide` | `POST /v3/smartguide/guides` | [详情](https://pay.weixin.qq.com/doc/v3/merchant/4012535138.md) |
| `smart_guide.guides.update_guide` | `PATCH /v3/smartguide/guides/{guide_id}` | [详情](https://pay.weixin.qq.com/doc/v3/merchant/4012535160.md) |
| `smart_guide.guides.assign` | `POST /v3/smartguide/guides/{guide_id}/assign` | [详情](https://pay.weixin.qq.com/doc/v3/merchant/4012535161.md) |
| `merchant_service.complaints_v2.get_complaints` | `GET /v3/merchant-service/complaints-v2` | [详情](https://pay.weixin.qq.com/doc/v3/merchant/4012533431.md) |
| `merchant_service.complaints_v2.get_complaint` | `GET /v3/merchant-service/complaints-v2/{complaint_id}` | [详情](https://pay.weixin.qq.com/doc/v3/merchant/4012533436.md) |
| `merchant_service.complaints_v2.get_negotiation_history` | `GET /v3/merchant-service/complaints-v2/{complaint_id}/negotiation-historys` | [详情](https://pay.weixin.qq.com/doc/v3/merchant/4012533439.md) |
| `merchant_service.complaints_v2.respond` | `POST /v3/merchant-service/complaints-v2/{complaint_id}/response` | [详情](https://pay.weixin.qq.com/doc/v3/merchant/4012467254.md) |
| `merchant_service.complaints_v2.complete` | `POST /v3/merchant-service/complaints-v2/{complaint_id}/complete` | [详情](https://pay.weixin.qq.com/doc/v3/merchant/4012467255.md) |
| `merchant_service.complaints_v2.update_refund_progress` | `POST /v3/merchant-service/complaints-v2/{complaint_id}/update-refund-progress` | [详情](https://pay.weixin.qq.com/doc/v3/merchant/4012467256.md) |
| `merchant_service.complaints_v2.respond_immediate_service` | `POST /v3/merchant-service/complaints-v2/{complaint_id}/response-immediate-service` | [详情](https://pay.weixin.qq.com/doc/v3/merchant/4017151596.md) |
| `merchant_service.complaint_notifications.create_callback` | `POST /v3/merchant-service/complaint-notifications` | [详情](https://pay.weixin.qq.com/doc/v3/merchant/4012458679.md) |
| `merchant_service.complaint_notifications.get_callback` | `GET /v3/merchant-service/complaint-notifications` | [详情](https://pay.weixin.qq.com/doc/v3/merchant/4012459014.md) |
| `merchant_service.complaint_notifications.update_callback` | `PUT /v3/merchant-service/complaint-notifications` | [详情](https://pay.weixin.qq.com/doc/v3/merchant/4012459282.md) |
| `merchant_service.complaint_notifications.delete_callback` | `DELETE /v3/merchant-service/complaint-notifications` | [详情](https://pay.weixin.qq.com/doc/v3/merchant/4012460452.md) |
| `merchant_service.images.upload` | `POST /v3/merchant-service/images/upload` | [详情](https://pay.weixin.qq.com/doc/v3/merchant/4012467250.md) |
| `merchant_service.images.get_image` | `GET /v3/merchant-service/images/{media_id}` | [详情](https://pay.weixin.qq.com/doc/v3/merchant/4012467251.md) |
| `security.echo` | `POST /v3/security/echo` | [详情](https://pay.weixin.qq.com/doc/v3/merchant/4014551946.md) |
| `certificates.get_certificates` | `GET /v3/certificates` | [详情](https://pay.weixin.qq.com/doc/v3/merchant/4012551764.md) |
| `offline_face_mch.organizations.get_organizations` | `GET /v3/offlinefacemch/organizations` | [详情](https://pay.weixin.qq.com/wiki/doc/wxfacepay/develop/k12-development-guidelines.html) |
| `offline_face_mch.organizations.get_organizations` | `GET /v3/offlinefacemch/organizations` | [详情](https://pay.weixin.qq.com/wiki/doc/wxfacepay/develop/k12-development-guidelines.html) |
| `offline_face_mch.tokens.create_token` | `POST /v3/offlinefacemch/tokens` | [详情](https://pay.weixin.qq.com/wiki/doc/wxfacepay/develop/k12-development-guidelines.html) |
| `offline_face_mch.organizations.get_user` | `GET /v3/offlinefacemch/organizations/{organization_id}/users/out-user-id/{out_user_id}` | [详情](https://pay.weixin.qq.com/wiki/doc/wxfacepay/develop/k12-development-guidelines.html) |
| `offline_face_mch.organizations.update_user` | `PATCH /v3/offlinefacemch/organizations/{organization_id}/users/out-user-id/{out_user_id}` | [详情](https://pay.weixin.qq.com/wiki/doc/wxfacepay/develop/k12-development-guidelines.html) |
| `offline_face_mch.organizations.terminate_contract` | `POST /v3/offlinefacemch/organizations/{organization_id}/users/user-id/{user_id}/terminate-contract` | [详情](https://pay.weixin.qq.com/wiki/doc/wxfacepay/develop/k12-development-guidelines.html) |
| `offline_face.auth_info.get_auth_info` | `POST /v3/offlineface/authinfo` | [详情](https://pay.weixin.qq.com/wiki/doc/wxfacepay/develop/k12-development-guidelines.html) |
| `offline_face.contracts.presign` | `POST /v3/offlineface/contracts/presign` | [详情](https://pay.weixin.qq.com/wiki/doc/wxfacepay/develop/k12-development-guidelines.html) |
| `offline_face.contracts.get_contract` | `GET /v3/offlineface/contracts/{contract_id}` | [详情](https://pay.weixin.qq.com/wiki/doc/wxfacepay/develop/k12-development-guidelines.html) |
| `offline_face.transactions.pay` | `POST /v3/offlineface/transactions` | [详情](https://pay.weixin.qq.com/wiki/doc/wxfacepay/develop/k12-development-guidelines.html) |
| `offline_face.transactions.get_order` | `GET /v3/offlineface/transactions/out-trade-no/{out_trade_no}` | [详情](https://pay.weixin.qq.com/wiki/doc/wxfacepay/develop/k12-development-guidelines.html) |
| `offline_face.face_collections.get_collection` | `GET /v3/offlineface/face-collections/{collection_id}` | [详情](https://pay.weixin.qq.com/wiki/doc/wxfacepay/develop/k12-development-guidelines.html) |
| `offline_face.face_collections.get_collections` | `GET /v3/offlineface/face-collections` | [详情](https://pay.weixin.qq.com/wiki/doc/wxfacepay/develop/k12-development-guidelines.html) |
| `offline_face.repayment_url.create_url` | `POST /v3/offlineface/repayment-url` | [详情](https://pay.weixin.qq.com/wiki/doc/wxfacepay/develop/k12-development-guidelines.html) |
| `transactions.jsapi.prepay` | `POST /v3/pay/transactions/jsapi` | [详情](https://pay.weixin.qq.com/doc/v3/merchant/4012791897.md) |
| `combine_transactions.jsapi.prepay` | `POST /v3/combine-transactions/jsapi` | [详情](https://pay.weixin.qq.com/doc/v3/merchant/4012556931.md) |
| `med_ins.orders.create_order` | `POST /v3/med-ins/orders` | [详情](https://pay.weixin.qq.com/doc/v3/merchant/4016781466.md) |
| `frontend.payment` | — | [详情](https://pay.weixin.qq.com/doc/v3/merchant/4012791898.md) |
| `frontend.medical` | — | [详情](https://pay.weixin.qq.com/doc/v3/merchant/4016781545.md) |
| `frontend.transfer` | — | [详情](https://pay.weixin.qq.com/doc/v3/merchant/4012716430.md) |
| `frontend.score_confirm` | — | [详情](https://pay.weixin.qq.com/doc/v3/merchant/4012587945.md) |
| `frontend.parking` | — | [详情](https://pay.weixin.qq.com/doc/v3/merchant/4012284186.md) |
| `frontend.parking_repayment` | — | [详情](https://pay.weixin.qq.com/doc/v3/merchant/4012284369.md) |
| `notifications.parse` | — | [详情](https://pay.weixin.qq.com/doc/v3/merchant/4012075420.md) |

## PayV2Client

| SDK 方法 | 请求 | 官方接口 |
| --- | --- | --- |
| `download_bill.download` | `POST /pay/downloadbill` | [详情](https://pay.weixin.qq.com/doc/v2/merchant/4011939627.md) |
| `download_fund_flow.download` | `POST /pay/downloadfundflow` | [详情](https://pay.weixin.qq.com/doc/v2/merchant/4011939779.md) |
| `face.get_wx_pay_face_auth_info` | `POST /face/get_wxpayface_authinfo` | [详情](https://pay.weixin.qq.com/wiki/doc/wxfacepay/develop/android/facepay.html) |
| `mch.customs.custom_declare_order` | `POST /cgi-bin/mch/customs/customdeclareorder` | [详情](https://pay.weixin.qq.com/doc/v2/merchant/4011985151.md) |
| `mch.customs.custom_declare_query` | `POST /cgi-bin/mch/customs/customdeclarequery` | [详情](https://pay.weixin.qq.com/doc/v2/merchant/4011985273.md) |
| `mch.new_customs.custom_declare_redeclare` | `POST /cgi-bin/mch/newcustoms/customdeclareredeclare` | [详情](https://pay.weixin.qq.com/doc/v2/merchant/4011985318.md) |
| `micro_pay.pay` | `POST /pay/micropay` | [详情](https://pay.weixin.qq.com/doc/v2/merchant/4011937125.md) |
| `mm_pay_mkt_transfers.send_red_pack` | `POST /mmpaymkttransfers/sendredpack` | [详情](https://pay.weixin.qq.com/doc/v2/merchant/4011974053.md) |
| `mm_pay_mkt_transfers.get_hb_info` | `POST /mmpaymkttransfers/gethbinfo` | [详情](https://pay.weixin.qq.com/doc/v2/merchant/4011981612.md) |
| `order_query.get_order` | `POST /pay/orderquery` | [详情](https://pay.weixin.qq.com/doc/v2/merchant/4011937320.md) |
| `pay_itil.report` | `POST /payitil/report` | [详情](https://pay.weixin.qq.com/doc/v2/merchant/4011939966.md) |
| `refund_query.get_refund` | `POST /pay/refundquery` | [详情](https://pay.weixin.qq.com/doc/v2/merchant/4011939577.md) |
| `sec_api.reverse` | `POST /secapi/pay/reverse` | [详情](https://pay.weixin.qq.com/doc/v2/merchant/4011937361.md) |
| `sec_api.refund.create_refund` | `POST /secapi/pay/refund` | [详情](https://pay.weixin.qq.com/doc/v2/merchant/4011937624.md) |
| `tools.auth_code_to_open_id.get_open_id` | `POST /tools/authcodetoopenid` | [详情](https://pay.weixin.qq.com/doc/v2/merchant/4011940944.md) |
| `decrypt_refund_notification` | — | [详情](https://pay.weixin.qq.com/doc/v2/merchant/4011940955.md) |
| `frontend.score_detail` | — | [详情](https://pay.weixin.qq.com/doc/v3/merchant/4012587983.md) |
| `frontend.coupon_plugin` | — | [详情](https://pay.weixin.qq.com/doc/v3/merchant/4012285674.md) |
| `frontend.coupon_url` | — | [详情](https://pay.weixin.qq.com/doc/v3/merchant/4012285783.md) |

## X402Client

| SDK 方法 | 请求 | 官方接口 |
| --- | --- | --- |
| `preorder.prepay` | `POST /aipay/preorder` | [详情](https://pay.weixin.qq.com/doc/v3/merchant/4035576740.md) |

## 普通商户产品目录

按产品和中文接口名称查找官方详情。最后一列列出客户端实例上的方法或前端操作。x402 预下单使用 `X402Client`，V2 的前端调起方法使用 `PayV2Client`。

| 产品 | 官方接口 | SDK 方法或用途 |
| --- | --- | --- |
| JSAPI支付 | [JSAPI下单](https://pay.weixin.qq.com/doc/v3/merchant/4012791856.md) | `transactions.jsapi.prepay` |
| JSAPI支付 | [JSAPI调起支付](https://pay.weixin.qq.com/doc/v3/merchant/4012791857.md) | `frontend.payment` |
| JSAPI支付 | [微信支付订单号查询订单](https://pay.weixin.qq.com/doc/v3/merchant/4012791858.md) | `transactions.get_order` |
| JSAPI支付 | [商户订单号查询订单](https://pay.weixin.qq.com/doc/v3/merchant/4012791859.md) | `transactions.get_order` |
| JSAPI支付 | [关闭订单](https://pay.weixin.qq.com/doc/v3/merchant/4012791860.md) | `transactions.close_order` |
| JSAPI支付 | [支付成功回调通知](https://pay.weixin.qq.com/doc/v3/merchant/4012791861.md) | `notifications.parse` |
| JSAPI支付 | [退款申请](https://pay.weixin.qq.com/doc/v3/merchant/4012791862.md) | `refund.domestic.refunds.create_refund` |
| JSAPI支付 | [查询单笔退款（通过商户退款单号）](https://pay.weixin.qq.com/doc/v3/merchant/4012791863.md) | `refund.domestic.refunds.get_refund` |
| JSAPI支付 | [发起异常退款](https://pay.weixin.qq.com/doc/v3/merchant/4012791864.md) | `refund.domestic.refunds.apply_abnormal_refund` |
| JSAPI支付 | [退款结果回调通知](https://pay.weixin.qq.com/doc/v3/merchant/4012791865.md) | `notifications.parse` |
| JSAPI支付 | [申请交易账单](https://pay.weixin.qq.com/doc/v3/merchant/4012791866.md) | `bill.get_trade_bill` |
| JSAPI支付 | [申请资金账单](https://pay.weixin.qq.com/doc/v3/merchant/4012791867.md) | `bill.get_fund_flow_bill` |
| JSAPI支付 | [下载账单](https://pay.weixin.qq.com/doc/v3/merchant/4012791868.md) | `bill.download` |
| APP支付 | [APP下单](https://pay.weixin.qq.com/doc/v3/merchant/4013070347.md) | `transactions.app.prepay` |
| APP支付 | [APP调起支付](https://pay.weixin.qq.com/doc/v3/merchant/4013070351.md) | `frontend.payment` |
| APP支付 | [微信支付订单号查询订单](https://pay.weixin.qq.com/doc/v3/merchant/4013070354.md) | `transactions.get_order` |
| APP支付 | [商户订单号查询订单](https://pay.weixin.qq.com/doc/v3/merchant/4013070356.md) | `transactions.get_order` |
| APP支付 | [关闭订单](https://pay.weixin.qq.com/doc/v3/merchant/4013070360.md) | `transactions.close_order` |
| APP支付 | [支付成功回调通知](https://pay.weixin.qq.com/doc/v3/merchant/4013070368.md) | `notifications.parse` |
| APP支付 | [退款申请](https://pay.weixin.qq.com/doc/v3/merchant/4013070371.md) | `refund.domestic.refunds.create_refund` |
| APP支付 | [查询单笔退款（通过商户退款单号）](https://pay.weixin.qq.com/doc/v3/merchant/4013070374.md) | `refund.domestic.refunds.get_refund` |
| APP支付 | [发起异常退款](https://pay.weixin.qq.com/doc/v3/merchant/4013070379.md) | `refund.domestic.refunds.apply_abnormal_refund` |
| APP支付 | [退款结果通知](https://pay.weixin.qq.com/doc/v3/merchant/4013070388.md) | `notifications.parse` |
| APP支付 | [申请交易账单](https://pay.weixin.qq.com/doc/v3/merchant/4013070395.md) | `bill.get_trade_bill` |
| APP支付 | [申请资金账单](https://pay.weixin.qq.com/doc/v3/merchant/4013070400.md) | `bill.get_fund_flow_bill` |
| APP支付 | [下载账单](https://pay.weixin.qq.com/doc/v3/merchant/4013070401.md) | `bill.download` |
| H5支付 | [H5下单](https://pay.weixin.qq.com/doc/v3/merchant/4012791834.md) | `transactions.h5.prepay` |
| H5支付 | [H5调起支付](https://pay.weixin.qq.com/doc/v3/merchant/4012791835.md) | 客户端跳转 h5_url |
| H5支付 | [微信支付订单号查询订单](https://pay.weixin.qq.com/doc/v3/merchant/4012791837.md) | `transactions.get_order` |
| H5支付 | [商户订单号查询订单](https://pay.weixin.qq.com/doc/v3/merchant/4012791838.md) | `transactions.get_order` |
| H5支付 | [关闭订单](https://pay.weixin.qq.com/doc/v3/merchant/4012791839.md) | `transactions.close_order` |
| H5支付 | [支付成功回调通知](https://pay.weixin.qq.com/doc/v3/merchant/4012791836.md) | `notifications.parse` |
| H5支付 | [退款申请](https://pay.weixin.qq.com/doc/v3/merchant/4012810597.md) | `refund.domestic.refunds.create_refund` |
| H5支付 | [查询单笔退款（按商户退款单号）](https://pay.weixin.qq.com/doc/v3/merchant/4012810601.md) | `refund.domestic.refunds.get_refund` |
| H5支付 | [发起异常退款](https://pay.weixin.qq.com/doc/v3/merchant/4012810603.md) | `refund.domestic.refunds.apply_abnormal_refund` |
| H5支付 | [退款结果回调通知](https://pay.weixin.qq.com/doc/v3/merchant/4012810605.md) | `notifications.parse` |
| H5支付 | [申请交易账单](https://pay.weixin.qq.com/doc/v3/merchant/4012810606.md) | `bill.get_trade_bill` |
| H5支付 | [申请资金账单](https://pay.weixin.qq.com/doc/v3/merchant/4012810609.md) | `bill.get_fund_flow_bill` |
| H5支付 | [下载账单](https://pay.weixin.qq.com/doc/v3/merchant/4012810615.md) | `bill.download` |
| Native支付 | [Native下单](https://pay.weixin.qq.com/doc/v3/merchant/4012791877.md) | `transactions.native.prepay` |
| Native支付 | [Native调起支付](https://pay.weixin.qq.com/doc/v3/merchant/4012791878.md) | 客户端使用 code_url 生成二维码 |
| Native支付 | [微信支付订单号查询订单](https://pay.weixin.qq.com/doc/v3/merchant/4012791879.md) | `transactions.get_order` |
| Native支付 | [商户订单号查询订单](https://pay.weixin.qq.com/doc/v3/merchant/4012791880.md) | `transactions.get_order` |
| Native支付 | [关闭订单](https://pay.weixin.qq.com/doc/v3/merchant/4012791881.md) | `transactions.close_order` |
| Native支付 | [支付成功回调通知](https://pay.weixin.qq.com/doc/v3/merchant/4012791882.md) | `notifications.parse` |
| Native支付 | [退款申请](https://pay.weixin.qq.com/doc/v3/merchant/4012791883.md) | `refund.domestic.refunds.create_refund` |
| Native支付 | [查询单笔退款（通过商户退款单号）](https://pay.weixin.qq.com/doc/v3/merchant/4012791884.md) | `refund.domestic.refunds.get_refund` |
| Native支付 | [发起异常退款](https://pay.weixin.qq.com/doc/v3/merchant/4012791885.md) | `refund.domestic.refunds.apply_abnormal_refund` |
| Native支付 | [退款结果回调通知](https://pay.weixin.qq.com/doc/v3/merchant/4012791886.md) | `notifications.parse` |
| Native支付 | [申请交易账单](https://pay.weixin.qq.com/doc/v3/merchant/4012791887.md) | `bill.get_trade_bill` |
| Native支付 | [申请资金账单](https://pay.weixin.qq.com/doc/v3/merchant/4012791888.md) | `bill.get_fund_flow_bill` |
| Native支付 | [下载账单](https://pay.weixin.qq.com/doc/v3/merchant/4012791889.md) | `bill.download` |
| 小程序支付 | [JSAPI/小程序下单](https://pay.weixin.qq.com/doc/v3/merchant/4012791897.md) | `transactions.jsapi.prepay` |
| 小程序支付 | [小程序调起支付](https://pay.weixin.qq.com/doc/v3/merchant/4012791898.md) | `frontend.payment` |
| 小程序支付 | [微信支付订单号查询订单](https://pay.weixin.qq.com/doc/v3/merchant/4012791899.md) | `transactions.get_order` |
| 小程序支付 | [商户订单号查询订单](https://pay.weixin.qq.com/doc/v3/merchant/4012791900.md) | `transactions.get_order` |
| 小程序支付 | [关闭订单](https://pay.weixin.qq.com/doc/v3/merchant/4012791901.md) | `transactions.close_order` |
| 小程序支付 | [支付成功回调通知](https://pay.weixin.qq.com/doc/v3/merchant/4012791902.md) | `notifications.parse` |
| 小程序支付 | [退款申请](https://pay.weixin.qq.com/doc/v3/merchant/4012791903.md) | `refund.domestic.refunds.create_refund` |
| 小程序支付 | [查询单笔退款（通过商户退款单号）](https://pay.weixin.qq.com/doc/v3/merchant/4012791904.md) | `refund.domestic.refunds.get_refund` |
| 小程序支付 | [发起异常退款](https://pay.weixin.qq.com/doc/v3/merchant/4012791905.md) | `refund.domestic.refunds.apply_abnormal_refund` |
| 小程序支付 | [退款结果回调通知](https://pay.weixin.qq.com/doc/v3/merchant/4012791906.md) | `notifications.parse` |
| 小程序支付 | [申请交易账单](https://pay.weixin.qq.com/doc/v3/merchant/4012791907.md) | `bill.get_trade_bill` |
| 小程序支付 | [申请资金账单](https://pay.weixin.qq.com/doc/v3/merchant/4012791908.md) | `bill.get_fund_flow_bill` |
| 小程序支付 | [下载账单](https://pay.weixin.qq.com/doc/v3/merchant/4012791909.md) | `bill.download` |
| JSAPI合单支付 | [JSAPI合单下单](https://pay.weixin.qq.com/doc/v3/merchant/4012556926.md) | `combine_transactions.jsapi.prepay` |
| JSAPI合单支付 | [JSAPI调起支付](https://pay.weixin.qq.com/doc/v3/merchant/4012266069.md) | `frontend.payment` |
| JSAPI合单支付 | [查询合单订单](https://pay.weixin.qq.com/doc/v3/merchant/4013421222.md) | `combine_transactions.get_order` |
| JSAPI合单支付 | [关闭合单订单](https://pay.weixin.qq.com/doc/v3/merchant/4013421225.md) | `combine_transactions.close_order` |
| JSAPI合单支付 | [合单订单支付成功回调通知](https://pay.weixin.qq.com/doc/v3/merchant/4013421231.md) | `notifications.parse` |
| JSAPI合单支付 | [退款申请](https://pay.weixin.qq.com/doc/v3/merchant/4013421249.md) | `refund.domestic.refunds.create_refund` |
| JSAPI合单支付 | [查询单笔退款（通过商户退款单号）](https://pay.weixin.qq.com/doc/v3/merchant/4013421261.md) | `refund.domestic.refunds.get_refund` |
| JSAPI合单支付 | [发起异常退款](https://pay.weixin.qq.com/doc/v3/merchant/4013421269.md) | `refund.domestic.refunds.apply_abnormal_refund` |
| JSAPI合单支付 | [退款结果回调通知](https://pay.weixin.qq.com/doc/v3/merchant/4013421273.md) | `notifications.parse` |
| JSAPI合单支付 | [申请交易账单](https://pay.weixin.qq.com/doc/v3/merchant/4013421277.md) | `bill.get_trade_bill` |
| JSAPI合单支付 | [申请资金账单](https://pay.weixin.qq.com/doc/v3/merchant/4013421284.md) | `bill.get_fund_flow_bill` |
| JSAPI合单支付 | [下载账单](https://pay.weixin.qq.com/doc/v3/merchant/4013421294.md) | `bill.download` |
| APP合单支付 | [App合单下单](https://pay.weixin.qq.com/doc/v3/merchant/4012556944.md) | `combine_transactions.app.prepay` |
| APP合单支付 | [App调起支付](https://pay.weixin.qq.com/doc/v3/merchant/4012266043.md) | `frontend.payment` |
| APP合单支付 | [查询合单订单](https://pay.weixin.qq.com/doc/v3/merchant/4012557006.md) | `combine_transactions.get_order` |
| APP合单支付 | [关闭合单订单](https://pay.weixin.qq.com/doc/v3/merchant/4012577452.md) | `combine_transactions.close_order` |
| APP合单支付 | [合单订单支付成功回调通知](https://pay.weixin.qq.com/doc/v3/merchant/4012158598.md) | `notifications.parse` |
| APP合单支付 | [退款申请](https://pay.weixin.qq.com/doc/v3/merchant/4012556524.md) | `refund.domestic.refunds.create_refund` |
| APP合单支付 | [查询单笔退款（通过商户退款单号）](https://pay.weixin.qq.com/doc/v3/merchant/4012556587.md) | `refund.domestic.refunds.get_refund` |
| APP合单支付 | [发起异常退款](https://pay.weixin.qq.com/doc/v3/merchant/4013420988.md) | `refund.domestic.refunds.apply_abnormal_refund` |
| APP合单支付 | [退款结果回调通知](https://pay.weixin.qq.com/doc/v3/merchant/4012085921.md) | `notifications.parse` |
| APP合单支付 | [申请交易账单](https://pay.weixin.qq.com/doc/v3/merchant/4012556692.md) | `bill.get_trade_bill` |
| APP合单支付 | [申请资金账单](https://pay.weixin.qq.com/doc/v3/merchant/4012556748.md) | `bill.get_fund_flow_bill` |
| APP合单支付 | [下载账单](https://pay.weixin.qq.com/doc/v3/merchant/4012085923.md) | `bill.download` |
| H5合单支付 | [H5合单下单](https://pay.weixin.qq.com/doc/v3/merchant/4012556961.md) | `combine_transactions.h5.prepay` |
| H5合单支付 | [H5调起支付](https://pay.weixin.qq.com/doc/v3/merchant/4012266131.md) | 客户端跳转 h5_url |
| H5合单支付 | [查询合单订单](https://pay.weixin.qq.com/doc/v3/merchant/4013421126.md) | `combine_transactions.get_order` |
| H5合单支付 | [关闭合单订单](https://pay.weixin.qq.com/doc/v3/merchant/4013421130.md) | `combine_transactions.close_order` |
| H5合单支付 | [合单订单支付成功回调通知](https://pay.weixin.qq.com/doc/v3/merchant/4013421143.md) | `notifications.parse` |
| H5合单支付 | [退款申请](https://pay.weixin.qq.com/doc/v3/merchant/4013421148.md) | `refund.domestic.refunds.create_refund` |
| H5合单支付 | [查询单笔退款（通过商户退款单号）](https://pay.weixin.qq.com/doc/v3/merchant/4013421156.md) | `refund.domestic.refunds.get_refund` |
| H5合单支付 | [发起异常退款](https://pay.weixin.qq.com/doc/v3/merchant/4013421164.md) | `refund.domestic.refunds.apply_abnormal_refund` |
| H5合单支付 | [退款结果回调通知](https://pay.weixin.qq.com/doc/v3/merchant/4013421172.md) | `notifications.parse` |
| H5合单支付 | [申请交易账单](https://pay.weixin.qq.com/doc/v3/merchant/4013421176.md) | `bill.get_trade_bill` |
| H5合单支付 | [申请资金账单](https://pay.weixin.qq.com/doc/v3/merchant/4013421185.md) | `bill.get_fund_flow_bill` |
| H5合单支付 | [下载账单](https://pay.weixin.qq.com/doc/v3/merchant/4013421189.md) | `bill.download` |
| Native合单支付 | [Native合单下单](https://pay.weixin.qq.com/doc/v3/merchant/4012556982.md) | `combine_transactions.native.prepay` |
| Native合单支付 | [Native调起支付](https://pay.weixin.qq.com/doc/v3/merchant/4012266088.md) | 客户端使用 code_url 生成二维码 |
| Native合单支付 | [查询合单订单](https://pay.weixin.qq.com/doc/v3/merchant/4013421316.md) | `combine_transactions.get_order` |
| Native合单支付 | [关闭合单订单](https://pay.weixin.qq.com/doc/v3/merchant/4013421330.md) | `combine_transactions.close_order` |
| Native合单支付 | [合单订单支付成功回调通知](https://pay.weixin.qq.com/doc/v3/merchant/4013421336.md) | `notifications.parse` |
| Native合单支付 | [退款申请](https://pay.weixin.qq.com/doc/v3/merchant/4013421340.md) | `refund.domestic.refunds.create_refund` |
| Native合单支付 | [查询单笔退款（按商户退款单号）](https://pay.weixin.qq.com/doc/v3/merchant/4013421346.md) | `refund.domestic.refunds.get_refund` |
| Native合单支付 | [发起异常退款](https://pay.weixin.qq.com/doc/v3/merchant/4013421352.md) | `refund.domestic.refunds.apply_abnormal_refund` |
| Native合单支付 | [退款结果回调通知](https://pay.weixin.qq.com/doc/v3/merchant/4013421356.md) | `notifications.parse` |
| Native合单支付 | [申请交易账单](https://pay.weixin.qq.com/doc/v3/merchant/4013421361.md) | `bill.get_trade_bill` |
| Native合单支付 | [申请资金账单](https://pay.weixin.qq.com/doc/v3/merchant/4013421365.md) | `bill.get_fund_flow_bill` |
| Native合单支付 | [下载账单](https://pay.weixin.qq.com/doc/v3/merchant/4013421368.md) | `bill.download` |
| 小程序合单支付 | [小程序合单下单](https://pay.weixin.qq.com/doc/v3/merchant/4012556931.md) | `combine_transactions.jsapi.prepay` |
| 小程序合单支付 | [小程序调起支付](https://pay.weixin.qq.com/doc/v3/merchant/4012266109.md) | `frontend.payment` |
| 小程序合单支付 | [查询合单订单](https://pay.weixin.qq.com/doc/v3/merchant/4013421401.md) | `combine_transactions.get_order` |
| 小程序合单支付 | [关闭合单订单](https://pay.weixin.qq.com/doc/v3/merchant/4013421404.md) | `combine_transactions.close_order` |
| 小程序合单支付 | [合单订单支付成功回调通知](https://pay.weixin.qq.com/doc/v3/merchant/4013421407.md) | `notifications.parse` |
| 小程序合单支付 | [退款申请](https://pay.weixin.qq.com/doc/v3/merchant/4013421410.md) | `refund.domestic.refunds.create_refund` |
| 小程序合单支付 | [查询单笔退款（通过商户退款单号）](https://pay.weixin.qq.com/doc/v3/merchant/4013421421.md) | `refund.domestic.refunds.get_refund` |
| 小程序合单支付 | [发起异常退款](https://pay.weixin.qq.com/doc/v3/merchant/4013421429.md) | `refund.domestic.refunds.apply_abnormal_refund` |
| 小程序合单支付 | [退款结果回调通知](https://pay.weixin.qq.com/doc/v3/merchant/4013421448.md) | `notifications.parse` |
| 小程序合单支付 | [申请交易账单](https://pay.weixin.qq.com/doc/v3/merchant/4013421450.md) | `bill.get_trade_bill` |
| 小程序合单支付 | [申请资金账单](https://pay.weixin.qq.com/doc/v3/merchant/4013421456.md) | `bill.get_fund_flow_bill` |
| 小程序合单支付 | [下载账单](https://pay.weixin.qq.com/doc/v3/merchant/4013421461.md) | `bill.download` |
| AI支付 | [x402预下单](https://pay.weixin.qq.com/doc/v3/merchant/4035576740.md) | `preorder.prepay` |
| 医保支付 | [医保自费混合收款下单](https://pay.weixin.qq.com/doc/v3/merchant/4016781466.md) | `med_ins.orders.create_order` |
| 医保支付 | [使用医保自费混合订单号查看下单结果](https://pay.weixin.qq.com/doc/v3/merchant/4016781479.md) | `med_ins.orders.get_order` |
| 医保支付 | [使用商户订单号查看下单结果](https://pay.weixin.qq.com/doc/v3/merchant/4016781490.md) | `med_ins.orders.get_order` |
| 医保支付 | [小程序调起医保自费混合支付](https://pay.weixin.qq.com/doc/v3/merchant/4016781545.md) | `frontend.medical` |
| 医保支付 | [JSAPI调起医保自费混合支付](https://pay.weixin.qq.com/doc/v3/merchant/4016781549.md) | `frontend.medical` |
| 医保支付 | [医保混合收款成功通知](https://pay.weixin.qq.com/doc/v3/merchant/4016781554.md) | `notifications.parse` |
| 医保支付 | [医保退款通知](https://pay.weixin.qq.com/doc/v3/merchant/4016781561.md) | `med_ins.refunds.notify` |
| 订单退款 | [申请退款](https://pay.weixin.qq.com/doc/v3/merchant/4013071036.md) | `refund.domestic.refunds.create_refund` |
| 订单退款 | [查询单笔退款（通过商户退款单号）](https://pay.weixin.qq.com/doc/v3/merchant/4013071041.md) | `refund.domestic.refunds.get_refund` |
| 订单退款 | [发起异常退款](https://pay.weixin.qq.com/doc/v3/merchant/4013071193.md) | `refund.domestic.refunds.apply_abnormal_refund` |
| 订单退款 | [退款结果通知](https://pay.weixin.qq.com/doc/v3/merchant/4013071196.md) | `notifications.parse` |
| 下载账单 | [申请交易账单](https://pay.weixin.qq.com/doc/v3/merchant/4013071227.md) | `bill.get_trade_bill` |
| 下载账单 | [申请资金账单](https://pay.weixin.qq.com/doc/v3/merchant/4013071235.md) | `bill.get_fund_flow_bill` |
| 下载账单 | [下载账单](https://pay.weixin.qq.com/doc/v3/merchant/4013071238.md) | `bill.download` |
| 分账 | [请求分账](https://pay.weixin.qq.com/doc/v3/merchant/4012524936.md) | `profit_sharing.orders.create_order` |
| 分账 | [查询分账结果](https://pay.weixin.qq.com/doc/v3/merchant/4012525210.md) | `profit_sharing.orders.get_order` |
| 分账 | [请求分账回退](https://pay.weixin.qq.com/doc/v3/merchant/4012525287.md) | `profit_sharing.return_orders.create_return_order` |
| 分账 | [查询分账回退结果](https://pay.weixin.qq.com/doc/v3/merchant/4012526279.md) | `profit_sharing.return_orders.get_return_order` |
| 分账 | [解冻剩余资金](https://pay.weixin.qq.com/doc/v3/merchant/4012526374.md) | `profit_sharing.orders.unfreeze` |
| 分账 | [查询剩余待分金额](https://pay.weixin.qq.com/doc/v3/merchant/4012457939.md) | `profit_sharing.transactions.get_amounts` |
| 分账 | [添加分账接收方](https://pay.weixin.qq.com/doc/v3/merchant/4012528995.md) | `profit_sharing.receivers.add` |
| 分账 | [删除分账接收方](https://pay.weixin.qq.com/doc/v3/merchant/4012529590.md) | `profit_sharing.receivers.delete` |
| 分账 | [分账动态通知](https://pay.weixin.qq.com/doc/v3/merchant/4012289679.md) | `notifications.parse` |
| 分账 | [申请分账账单](https://pay.weixin.qq.com/doc/v3/merchant/4012529628.md) | `profit_sharing.bills.get_bill` |
| 分账 | [下载账单](https://pay.weixin.qq.com/doc/v3/merchant/4012289690.md) | `bill.download` |
| 商家转账 | [发起转账](https://pay.weixin.qq.com/doc/v3/merchant/4012716434.md) | `fund_app.mch_transfer.transfer_bills.create_transfer` |
| 商家转账 | [JSAPI调起用户确认收款](https://pay.weixin.qq.com/doc/v3/merchant/4012716430.md) | `frontend.transfer` |
| 商家转账 | [撤销转账](https://pay.weixin.qq.com/doc/v3/merchant/4012716458.md) | `fund_app.mch_transfer.transfer_bills.cancel` |
| 商家转账 | [商户单号查询转账单](https://pay.weixin.qq.com/doc/v3/merchant/4012716437.md) | `fund_app.mch_transfer.transfer_bills.get_transfer` |
| 商家转账 | [微信单号查询转账单](https://pay.weixin.qq.com/doc/v3/merchant/4012716457.md) | `fund_app.mch_transfer.transfer_bills.get_transfer` |
| 商家转账 | [商家转账回调通知](https://pay.weixin.qq.com/doc/v3/merchant/4012712115.md) | `notifications.parse` |
| 商家转账 | [APP调起用户确认收款-Android](https://pay.weixin.qq.com/doc/v3/merchant/4012719576.md) | `frontend.transfer` |
| 商家转账 | [APP调起用户确认收款-iOS](https://pay.weixin.qq.com/doc/v3/merchant/4012719578.md) | `frontend.transfer` |
| 商家转账 | [APP调起用户确认收款-鸿蒙](https://pay.weixin.qq.com/doc/v3/merchant/4019670774.md) | `frontend.transfer` |
| 商家转账 | [商户单号申请电子回单](https://pay.weixin.qq.com/doc/v3/merchant/4012716452.md) | `fund_app.mch_transfer.elec_sign.create_receipt` |
| 商家转账 | [商户单号查询电子回单](https://pay.weixin.qq.com/doc/v3/merchant/4012716436.md) | `fund_app.mch_transfer.elec_sign.get_receipt` |
| 商家转账 | [微信单号申请电子回单](https://pay.weixin.qq.com/doc/v3/merchant/4012716456.md) | `fund_app.mch_transfer.elec_sign.create_receipt` |
| 商家转账 | [微信单号查询电子回单](https://pay.weixin.qq.com/doc/v3/merchant/4012716455.md) | `fund_app.mch_transfer.elec_sign.get_receipt` |
| 商家转账 | [下载电子回单](https://pay.weixin.qq.com/doc/v3/merchant/4013866774.md) | `fund_app.mch_transfer.elec_sign.download` |
| 商家转账 | [发起转账并完成免确认收款授权](https://pay.weixin.qq.com/doc/v3/merchant/4014399293.md) | `fund_app.mch_transfer.transfer_bills.pre_transfer_with_authorization` |
| 商家转账 | [发起免确认收款授权](https://pay.weixin.qq.com/doc/v3/merchant/4015901167.md) | `fund_app.mch_transfer.user_confirm_authorization.create_authorization` |
| 商家转账 | [JSAPI调起免确认收款授权](https://pay.weixin.qq.com/doc/v3/merchant/4015930512.md) | `frontend.transfer` |
| 商家转账 | [商户单号查询授权结果](https://pay.weixin.qq.com/doc/v3/merchant/4014399423.md) | `fund_app.mch_transfer.user_confirm_authorization.get_authorization` |
| 商家转账 | [用户授权后转账](https://pay.weixin.qq.com/doc/v3/merchant/4014399371.md) | `fund_app.mch_transfer.transfer_bills.transfer` |
| 商家转账 | [免确认收款授权结果通知](https://pay.weixin.qq.com/doc/v3/merchant/4014512908.md) | `notifications.parse` |
| 商家转账 | [商户单号查询转账单](https://pay.weixin.qq.com/doc/v3/merchant/4024814206.md) | `fund_app.mch_transfer.transfer_bills.get_transfer` |
| 商家转账 | [微信单号查询转账单](https://pay.weixin.qq.com/doc/v3/merchant/4024819515.md) | `fund_app.mch_transfer.transfer_bills.get_transfer` |
| 商家转账 | [解除免确认收款授权](https://pay.weixin.qq.com/doc/v3/merchant/4015653811.md) | `fund_app.mch_transfer.user_confirm_authorization.close` |
| 商家转账 | [Android](https://pay.weixin.qq.com/doc/v3/merchant/4020320167.md) | `frontend.transfer` |
| 商家转账 | [iOS](https://pay.weixin.qq.com/doc/v3/merchant/4020320150.md) | `frontend.transfer` |
| 商家转账 | [鸿蒙](https://pay.weixin.qq.com/doc/v3/merchant/4020320137.md) | `frontend.transfer` |
| 微信支付分 | [创建支付分订单](https://pay.weixin.qq.com/doc/v3/merchant/4012587900.md) | `pay_score.service_order.create_order` |
| 微信支付分 | [查询支付分订单](https://pay.weixin.qq.com/doc/v3/merchant/4012587902.md) | `pay_score.service_order.get_order` |
| 微信支付分 | [取消支付分订单](https://pay.weixin.qq.com/doc/v3/merchant/4012587905.md) | `pay_score.service_order.cancel` |
| 微信支付分 | [JSAPI调起支付分确认订单页](https://pay.weixin.qq.com/doc/v3/merchant/4012587945.md) | `frontend.score_confirm` |
| 微信支付分 | [确认订单回调通知](https://pay.weixin.qq.com/doc/v3/merchant/4012587953.md) | `notifications.parse` |
| 微信支付分 | [完结支付分订单](https://pay.weixin.qq.com/doc/v3/merchant/4012587955.md) | `pay_score.service_order.complete` |
| 微信支付分 | [修改订单金额](https://pay.weixin.qq.com/doc/v3/merchant/4012587957.md) | `pay_score.service_order.update_amount` |
| 微信支付分 | [支付成功回调通知](https://pay.weixin.qq.com/doc/v3/merchant/4012587960.md) | `notifications.parse` |
| 微信支付分 | [同步订单状态](https://pay.weixin.qq.com/doc/v3/merchant/4012587962.md) | `pay_score.service_order.sync` |
| 微信支付分 | [申请退款](https://pay.weixin.qq.com/doc/v3/merchant/4012587971.md) | `refund.domestic.refunds.create_refund` |
| 微信支付分 | [查询退款](https://pay.weixin.qq.com/doc/v3/merchant/4012587973.md) | `refund.domestic.refunds.get_refund` |
| 微信支付分 | [退款结果通知](https://pay.weixin.qq.com/doc/v3/merchant/4012587976.md) | `notifications.parse` |
| 微信支付分 | [JSAPI调起支付分订单详情页](https://pay.weixin.qq.com/doc/v3/merchant/4012587983.md) | `frontend.score_detail` |
| 微信支付分 | [Android](https://pay.weixin.qq.com/doc/v3/merchant/4012587909.md) | `frontend.score_confirm` |
| 微信支付分 | [iOS](https://pay.weixin.qq.com/doc/v3/merchant/4012596359.md) | `frontend.score_confirm` |
| 微信支付分 | [鸿蒙](https://pay.weixin.qq.com/doc/v3/merchant/4015271805.md) | `frontend.score_confirm` |
| 微信支付分 | [wx.openBusinessView](https://pay.weixin.qq.com/doc/v3/merchant/4012587949.md) | `frontend.score_confirm` |
| 微信支付分 | [wx.navigateToMiniProgram（停止新增）](https://pay.weixin.qq.com/doc/v3/merchant/4012596395.md) | `frontend.score_confirm` |
| 微信支付分 | [Android](https://pay.weixin.qq.com/doc/v3/merchant/4012587980.md) | `frontend.score_detail` |
| 微信支付分 | [iOS](https://pay.weixin.qq.com/doc/v3/merchant/4012596423.md) | `frontend.score_detail` |
| 微信支付分 | [鸿蒙](https://pay.weixin.qq.com/doc/v3/merchant/4015271812.md) | `frontend.score_detail` |
| 微信支付分 | [wx.openBusinessView](https://pay.weixin.qq.com/doc/v3/merchant/4012587984.md) | `frontend.score_detail` |
| 微信支付分 | [wx.navigateToMiniProgram（停止新增）](https://pay.weixin.qq.com/doc/v3/merchant/4012596449.md) | `frontend.score_detail` |
| 微信支付分停车服务 | [创建停车入场](https://pay.weixin.qq.com/doc/v3/merchant/4012533937.md) | `vehicle.parking.parkings.create_parking` |
| 微信支付分停车服务 | [停车入场状态变更通知](https://pay.weixin.qq.com/doc/v3/merchant/4012284177.md) | `notifications.parse` |
| 微信支付分停车服务 | [查询车牌服务开通信息](https://pay.weixin.qq.com/doc/v3/merchant/4012534043.md) | `vehicle.parking.services.find` |
| 微信支付分停车服务 | [小程序调起支付分停车服务开通页](https://pay.weixin.qq.com/doc/v3/merchant/4012284186.md) | `frontend.parking` |
| 微信支付分停车服务 | [H5调起微信支付分停车服务开通页](https://pay.weixin.qq.com/doc/v3/merchant/4012284235.md) | `frontend.parking` |
| 微信支付分停车服务 | [App拉起微信支付分停车服务开通页](https://pay.weixin.qq.com/doc/v3/merchant/4012284257.md) | `frontend.parking` |
| 微信支付分停车服务 | [查询订单](https://pay.weixin.qq.com/doc/v3/merchant/4012534308.md) | `vehicle.transactions.get_order` |
| 微信支付分停车服务 | [扣费受理](https://pay.weixin.qq.com/doc/v3/merchant/4012534352.md) | `vehicle.transactions.parking.deduct` |
| 微信支付分停车服务 | [订单支付结果通知](https://pay.weixin.qq.com/doc/v3/merchant/4012284311.md) | `notifications.parse` |
| 微信支付分停车服务 | [微信垫资还款](https://pay.weixin.qq.com/doc/v3/merchant/4012284369.md) | `frontend.parking_repayment` |
| 微信支付分停车服务 | [退款申请](https://pay.weixin.qq.com/doc/v3/merchant/4012557131.md) | `refund.domestic.refunds.create_refund` |
| 微信支付分停车服务 | [退款结果通知](https://pay.weixin.qq.com/doc/v3/merchant/4012083103.md) | `notifications.parse` |
| 微信支付分停车服务 | [查询单笔退款（通过商户退款单号）](https://pay.weixin.qq.com/doc/v3/merchant/4012557161.md) | `refund.domestic.refunds.get_refund` |
| 代金券 | [核销事件回调通知](https://pay.weixin.qq.com/doc/v3/merchant/4012285250.md) | `notifications.parse` |
| 代金券 | [图片上传（营销专用）](https://pay.weixin.qq.com/doc/v3/merchant/4012557233.md) | `marketing.favor.media.upload_image` |
| 代金券 | [创建代金券批次](https://pay.weixin.qq.com/doc/v3/merchant/4012534633.md) | `marketing.favor.coupon_stocks.create_stock` |
| 代金券 | [激活代金券批次](https://pay.weixin.qq.com/doc/v3/merchant/4012460137.md) | `marketing.favor.stocks.start` |
| 代金券 | [暂停代金券批次](https://pay.weixin.qq.com/doc/v3/merchant/4012460305.md) | `marketing.favor.stocks.pause` |
| 代金券 | [重启代金券批次](https://pay.weixin.qq.com/doc/v3/merchant/4012460411.md) | `marketing.favor.stocks.restart` |
| 代金券 | [条件查询批次列表](https://pay.weixin.qq.com/doc/v3/merchant/4012460489.md) | `marketing.favor.stocks.get_stocks` |
| 代金券 | [查询批次详情](https://pay.weixin.qq.com/doc/v3/merchant/4012460564.md) | `marketing.favor.stocks.get_stock` |
| 代金券 | [查询代金券可用商户](https://pay.weixin.qq.com/doc/v3/merchant/4012463358.md) | `marketing.favor.stocks.get_merchants` |
| 代金券 | [查询代金券可用单品](https://pay.weixin.qq.com/doc/v3/merchant/4012463442.md) | `marketing.favor.stocks.get_items` |
| 代金券 | [下载批次退款明细](https://pay.weixin.qq.com/doc/v3/merchant/4012463523.md) | `marketing.favor.stocks.get_refund_flow` |
| 代金券 | [下载批次核销明细](https://pay.weixin.qq.com/doc/v3/merchant/4012463585.md) | `marketing.favor.stocks.get_use_flow` |
| 代金券 | [根据商户号查用户的券](https://pay.weixin.qq.com/doc/v3/merchant/4012534690.md) | `marketing.favor.users.coupons.get_coupons` |
| 代金券 | [发放指定批次的代金券](https://pay.weixin.qq.com/doc/v3/merchant/4012463767.md) | `marketing.favor.users.coupons.create_coupon` |
| 代金券 | [查询代金券详情](https://pay.weixin.qq.com/doc/v3/merchant/4012486942.md) | `marketing.favor.users.coupons.get_coupon` |
| 代金券 | [查询代金券消息通知地址](https://pay.weixin.qq.com/doc/v3/merchant/4012464070.md) | `marketing.favor.callbacks.get_callback` |
| 代金券 | [设置代金券消息通知地址](https://pay.weixin.qq.com/doc/v3/merchant/4012464198.md) | `marketing.favor.callbacks.update_callback` |
| 委托营销 | [建立合作关系](https://pay.weixin.qq.com/doc/v3/merchant/4012380498.md) | `marketing.partnerships.build` |
| 委托营销 | [查询合作关系列表](https://pay.weixin.qq.com/doc/v3/merchant/4012380536.md) | `marketing.partnerships.get_partnerships` |
| 支付有礼 | [图片上传（营销专用）](https://pay.weixin.qq.com/doc/v3/merchant/4012557248.md) | `marketing.favor.media.upload_image` |
| 支付有礼 | [创建全场满额送活动](https://pay.weixin.qq.com/doc/v3/merchant/4012487898.md) | `marketing.pay_gift_activity.unique_threshold_activity.create_activity` |
| 支付有礼 | [获取活动详情接口](https://pay.weixin.qq.com/doc/v3/merchant/4012487971.md) | `marketing.pay_gift_activity.activities.get_activity` |
| 支付有礼 | [获取活动发券商户号](https://pay.weixin.qq.com/doc/v3/merchant/4012466149.md) | `marketing.pay_gift_activity.activities.get_merchants` |
| 支付有礼 | [获取活动指定商品列表](https://pay.weixin.qq.com/doc/v3/merchant/4012466448.md) | `marketing.pay_gift_activity.activities.get_goods` |
| 支付有礼 | [终止活动](https://pay.weixin.qq.com/doc/v3/merchant/4012466523.md) | `marketing.pay_gift_activity.activities.terminate` |
| 支付有礼 | [新增活动发券商户号](https://pay.weixin.qq.com/doc/v3/merchant/4012466671.md) | `marketing.pay_gift_activity.activities.add_merchants` |
| 支付有礼 | [获取支付有礼活动列表](https://pay.weixin.qq.com/doc/v3/merchant/4012489126.md) | `marketing.pay_gift_activity.activities.get_activities` |
| 支付有礼 | [删除活动发券商户号](https://pay.weixin.qq.com/doc/v3/merchant/4012466787.md) | `marketing.pay_gift_activity.activities.delete_merchants` |
| 小程序发券插件 | [小程序发券插件](https://pay.weixin.qq.com/doc/v3/merchant/4012285674.md) | `frontend.coupon_plugin` |
| H5发券 | [H5发券](https://pay.weixin.qq.com/doc/v3/merchant/4012285783.md) | `frontend.coupon_url` |
| 智慧商圈 | [商圈会员积分服务授权结果通知](https://pay.weixin.qq.com/doc/v3/merchant/4012285836.md) | `notifications.parse` |
| 智慧商圈 | [商圈会员场内支付结果通知](https://pay.weixin.qq.com/doc/v3/merchant/4012285856.md) | `notifications.parse` |
| 智慧商圈 | [商圈会员积分同步](https://pay.weixin.qq.com/doc/v3/merchant/4012534698.md) | `business_circle.points.notify` |
| 智慧商圈 | [商圈会员场内退款结果通知](https://pay.weixin.qq.com/doc/v3/merchant/4012285869.md) | `notifications.parse` |
| 智慧商圈 | [商圈会员积分服务授权查询](https://pay.weixin.qq.com/doc/v3/merchant/4012534848.md) | `business_circle.user_authorizations.get_authorization` |
| 智慧商圈 | [商圈会员待积分状态查询](https://pay.weixin.qq.com/doc/v3/merchant/4012534994.md) | `business_circle.users.points.get_commit_status` |
| 智慧商圈 | [商圈会员停车状态同步](https://pay.weixin.qq.com/doc/v3/merchant/4012535502.md) | `business_circle.parkings.sync` |
| 支付即服务 | [服务人员查询](https://pay.weixin.qq.com/doc/v3/merchant/4012535123.md) | `smart_guide.guides.get_guides` |
| 支付即服务 | [服务人员注册](https://pay.weixin.qq.com/doc/v3/merchant/4012535138.md) | `smart_guide.guides.create_guide` |
| 支付即服务 | [服务人员更新](https://pay.weixin.qq.com/doc/v3/merchant/4012535160.md) | `smart_guide.guides.update_guide` |
| 支付即服务 | [服务人员分配](https://pay.weixin.qq.com/doc/v3/merchant/4012535161.md) | `smart_guide.guides.assign` |
| 消费者投诉2.0 | [查询投诉单列表](https://pay.weixin.qq.com/doc/v3/merchant/4012533431.md) | `merchant_service.complaints_v2.get_complaints` |
| 消费者投诉2.0 | [查询投诉单详情](https://pay.weixin.qq.com/doc/v3/merchant/4012533436.md) | `merchant_service.complaints_v2.get_complaint` |
| 消费者投诉2.0 | [查询投诉单协商历史](https://pay.weixin.qq.com/doc/v3/merchant/4012533439.md) | `merchant_service.complaints_v2.get_negotiation_history` |
| 消费者投诉2.0 | [投诉通知回调](https://pay.weixin.qq.com/doc/v3/merchant/4012289719.md) | `notifications.parse` |
| 消费者投诉2.0 | [创建投诉通知回调地址](https://pay.weixin.qq.com/doc/v3/merchant/4012458679.md) | `merchant_service.complaint_notifications.create_callback` |
| 消费者投诉2.0 | [查询投诉通知回调地址](https://pay.weixin.qq.com/doc/v3/merchant/4012459014.md) | `merchant_service.complaint_notifications.get_callback` |
| 消费者投诉2.0 | [更新投诉通知回调地址](https://pay.weixin.qq.com/doc/v3/merchant/4012459282.md) | `merchant_service.complaint_notifications.update_callback` |
| 消费者投诉2.0 | [删除投诉通知回调地址](https://pay.weixin.qq.com/doc/v3/merchant/4012460452.md) | `merchant_service.complaint_notifications.delete_callback` |
| 消费者投诉2.0 | [回复用户](https://pay.weixin.qq.com/doc/v3/merchant/4012467254.md) | `merchant_service.complaints_v2.respond` |
| 消费者投诉2.0 | [反馈处理完成](https://pay.weixin.qq.com/doc/v3/merchant/4012467255.md) | `merchant_service.complaints_v2.complete` |
| 消费者投诉2.0 | [更新退款审批结果](https://pay.weixin.qq.com/doc/v3/merchant/4012467256.md) | `merchant_service.complaints_v2.update_refund_progress` |
| 消费者投诉2.0 | [回复需要即时服务的投诉单](https://pay.weixin.qq.com/doc/v3/merchant/4017151596.md) | `merchant_service.complaints_v2.respond_immediate_service` |
| 消费者投诉2.0 | [图片上传接口](https://pay.weixin.qq.com/doc/v3/merchant/4012467250.md) | `merchant_service.images.upload` |
| 消费者投诉2.0 | [图片请求接口](https://pay.weixin.qq.com/doc/v3/merchant/4012467251.md) | `merchant_service.images.get_image` |
| 微信支付公钥 | [商户签名验签／加解密测试](https://pay.weixin.qq.com/doc/v3/merchant/4014551946.md) | `security.echo` |
| 微信支付公钥 | [回调接口](https://pay.weixin.qq.com/doc/v3/merchant/4015164042.md) | `notifications.parse` |
| 平台证书 | [下载平台证书](https://pay.weixin.qq.com/doc/v3/merchant/4012551764.md) | `certificates.get_certificates` |
