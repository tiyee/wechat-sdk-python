# 小程序接口映射

## 推送事件

使用 `client.callback.receive` 接收事件，通过 `client.callback.reply` 生成应答。[回调配置与示例](usage.md#小程序事件回调)

| 官方事件 | SDK 应答 |
| --- | --- |
| [charge_mp_service_quota_notify](https://developers.weixin.qq.com/miniprogram/dev/server/event_push/charge/charge_mp_service_quota_notify.md) | `success` |
| [charge_mp_service_validity_notify](https://developers.weixin.qq.com/miniprogram/dev/server/event_push/charge/charge_mp_service_validity_notify.md) | `success` |
| [update_waybill_status](https://developers.weixin.qq.com/miniprogram/dev/server/event_push/deliver/deliver_by_business/Delivery_order_delivery_status_update_notification_interface.md) | `update_waybill_status` |
| [transport_cancel_order](https://developers.weixin.qq.com/miniprogram/dev/server/event_push/deliver/deliver_by_provider/Cancel_order_operation.md) | `transport_cancel_order` |
| [transport_query_order_status](https://developers.weixin.qq.com/miniprogram/dev/server/event_push/deliver/deliver_by_provider/Check_order_status.md) | `transport_query_order_status` |
| [transport_confirm_return_to_biz](https://developers.weixin.qq.com/miniprogram/dev/server/event_push/deliver/deliver_by_provider/Exceptionally_delivered_merchant_receipt_confirmation.md) | `transport_confirm_return_to_biz` |
| [transport_precancel_order](https://developers.weixin.qq.com/miniprogram/dev/server/event_push/deliver/deliver_by_provider/Precancellation_of_orders.md) | `transport_precancel_order` |
| [mock_update_order_status](https://developers.weixin.qq.com/miniprogram/dev/server/event_push/deliver/deliver_by_provider/Simulate_update_order_status_interface.md) | `mock_update_order_status` |
| [update_business_bind_result](https://developers.weixin.qq.com/miniprogram/dev/server/event_push/express/business/Bind_merchant_review_result_update_event.md) | `success` |
| [wxainsurance_claim_result](https://developers.weixin.qq.com/miniprogram/dev/server/event_push/express/business/claim_settlement_result.md) | `success` |
| [cancel_waybill](https://developers.weixin.qq.com/miniprogram/dev/server/event_push/express/provider/Cancel_order_event.md) | `cancel_waybill` |
| [get_quota](https://developers.weixin.qq.com/miniprogram/dev/server/event_push/express/provider/Query_merchant_balance_events.md) | `get_quota` |
| [add_waybill](https://developers.weixin.qq.com/miniprogram/dev/server/event_push/express/provider/Request_an_order_event.md) | `add_waybill` |
| [check_biz](https://developers.weixin.qq.com/miniprogram/dev/server/event_push/express/provider/Review_merchant_events.md) | `check_biz` |
| [remind_waybill](https://developers.weixin.qq.com/miniprogram/dev/server/event_push/express/provider/User_reminder.md) | `remind_waybill` |
| [cancel_single_waybill](https://developers.weixin.qq.com/miniprogram/dev/server/event_push/express/provider/cancel_order.md) | `cancel_single_waybill` |
| [waybill_notify_query](https://developers.weixin.qq.com/miniprogram/dev/server/event_push/express/provider/check_order_status.md) | `waybill_notify_query` |
| [waybill_query_expect_time_range](https://developers.weixin.qq.com/miniprogram/dev/server/event_push/express/provider/check_reservation.md) | `waybill_query_expect_time_range` |
| [query_single_waybill_fee](https://developers.weixin.qq.com/miniprogram/dev/server/event_push/express/provider/check_standard_shipping.md) | `query_single_waybill` |
| [add_express_path](https://developers.weixin.qq.com/miniprogram/dev/server/event_push/express/provider/logistics.onPathUpdate.md) | `success` |
| [notify_single_waybill_pay](https://developers.weixin.qq.com/miniprogram/dev/server/event_push/express/provider/payment_completion_notification.md) | `query_single_waybill_pay` |
| [query_single_waybill](https://developers.weixin.qq.com/miniprogram/dev/server/event_push/express/provider/query_waybill.md) | `query_single_waybill` |
| [waybill_evaluate_agent](https://developers.weixin.qq.com/miniprogram/dev/server/event_push/express/provider/rate_my_brother.md) | `waybill_evaluate_agent` |
| [add_single_waybill](https://developers.weixin.qq.com/miniprogram/dev/server/event_push/express/provider/shipping_capacity_order.md) | `add_single_waybill` |
| [waybill_complaint](https://developers.weixin.qq.com/miniprogram/dev/server/event_push/express/provider/user_complaints.md) | `waybill_complaint` |
| [wxa_comment_bad_score](https://developers.weixin.qq.com/miniprogram/dev/server/event_push/guarantee/negative.md) | `success` |
| [wxalive_push_message_notify](https://developers.weixin.qq.com/miniprogram/dev/server/event_push/liveplayer/longterm_subscription.md) | `success` |
| [wxalive_follow_notify](https://developers.weixin.qq.com/miniprogram/dev/server/event_push/liveplayer/status_synchronization.md) | `success` |
| [secvod_upload_event](https://developers.weixin.qq.com/miniprogram/dev/server/event_push/mini_drama/asset_upload_completion_event.md) | `success` |
| [secvod_audit_event](https://developers.weixin.qq.com/miniprogram/dev/server/event_push/mini_drama/drama_review_status_event.md) | `success` |
| [wxa_punish_event](https://developers.weixin.qq.com/miniprogram/dev/server/event_push/platform/Penalty_for_Violation.md) | `success` |
| [user_authorization_revoke](https://developers.weixin.qq.com/miniprogram/dev/server/event_push/platform/authorized_user_information_changes.md) | `success` |
