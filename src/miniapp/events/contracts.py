"""Callback contracts keyed by the Event value on the wire.

Attributes:
    EVENTS: 按事件名索引的应答规则。
"""

from typing import NamedTuple, Tuple


class EventSpec(NamedTuple):
    """声明小程序事件的接收方、必填字段及应答规则.

    Attributes:
        document: 文档路径。
        recipient: 接收方。
        reply_event: 应答事件名。
        required: 必填字段。
        echo: 应答时原样返回的字段。
    """

    document: str
    recipient: str
    reply_event: str
    required: Tuple[str, ...]
    echo: Tuple[str, ...]


EVENTS = {
    "wxa_media_check": EventSpec(
        "API/sec-center/sec-check/api_mediacheckasync.md", "小程序开发者", "", (), ()
    ),
    "charge_mp_service_quota_notify": EventSpec(
        "event_push/charge/charge_mp_service_quota_notify.md",
        "小程序开发者",
        "",
        (),
        (),
    ),
    "charge_mp_service_validity_notify": EventSpec(
        "event_push/charge/charge_mp_service_validity_notify.md",
        "小程序开发者",
        "",
        (),
        (),
    ),
    "update_waybill_status": EventSpec(
        "event_push/deliver/deliver_by_business/Delivery_order_delivery_status_update_notification_interface.md",
        "商户",
        "update_waybill_status",
        (
            "ToUserName",
            "FromUserName",
            "CreateTime",
            "MsgType",
            "Event",
            "resultcode",
            "resultmsg",
        ),
        (),
    ),
    "transport_cancel_order": EventSpec(
        "event_push/deliver/deliver_by_provider/Cancel_order_operation.md",
        "运力方",
        "transport_cancel_order",
        (
            "ToUserName",
            "FromUserName",
            "CreateTime",
            "MsgType",
            "Event",
            "resultcode",
            "resultmsg",
            "deduct_fee",
            "desc",
        ),
        (),
    ),
    "transport_query_order_status": EventSpec(
        "event_push/deliver/deliver_by_provider/Check_order_status.md",
        "运力方",
        "transport_query_order_status",
        (
            "ToUserName",
            "FromUserName",
            "CreateTime",
            "MsgType",
            "Event",
            "resultcode",
            "resultmsg",
            "order_status",
            "waybill_id",
        ),
        (),
    ),
    "transport_confirm_return_to_biz": EventSpec(
        "event_push/deliver/deliver_by_provider/Exceptionally_delivered_merchant_receipt_confirmation.md",
        "运力方",
        "transport_confirm_return_to_biz",
        (
            "ToUserName",
            "FromUserName",
            "CreateTime",
            "MsgType",
            "Event",
            "resultcode",
            "resultmsg",
        ),
        (),
    ),
    "transport_precancel_order": EventSpec(
        "event_push/deliver/deliver_by_provider/Precancellation_of_orders.md",
        "运力方",
        "transport_precancel_order",
        (
            "ToUserName",
            "FromUserName",
            "CreateTime",
            "MsgType",
            "Event",
            "resultcode",
            "resultmsg",
            "deduct_fee",
            "desc",
        ),
        (),
    ),
    "mock_update_order_status": EventSpec(
        "event_push/deliver/deliver_by_provider/Simulate_update_order_status_interface.md",
        "运力方",
        "mock_update_order_status",
        (
            "ToUserName",
            "FromUserName",
            "CreateTime",
            "MsgType",
            "Event",
            "resultcode",
            "resultmsg",
        ),
        (),
    ),
    "update_business_bind_result": EventSpec(
        "event_push/express/business/Bind_merchant_review_result_update_event.md",
        "商户",
        "",
        (),
        (),
    ),
    "wxainsurance_claim_result": EventSpec(
        "event_push/express/business/claim_settlement_result.md", "商户", "", (), ()
    ),
    "cancel_waybill": EventSpec(
        "event_push/express/provider/Cancel_order_event.md",
        "运力方",
        "cancel_waybill",
        (
            "ToUserName",
            "FromUserName",
            "CreateTime",
            "MsgType",
            "Event",
            "BizID",
            "OrderID",
            "WayBillID",
            "ResultCode",
            "ResultMsg",
        ),
        ("BizID", "OrderID", "WayBillID"),
    ),
    "get_quota": EventSpec(
        "event_push/express/provider/Query_merchant_balance_events.md",
        "运力方",
        "get_quota",
        (
            "ToUserName",
            "FromUserName",
            "CreateTime",
            "MsgType",
            "Event",
            "BizID",
            "ResultCode",
            "ResultMsg",
            "Quota",
        ),
        (),
    ),
    "add_waybill": EventSpec(
        "event_push/express/provider/Request_an_order_event.md",
        "运力方",
        "add_waybill",
        (
            "ToUserName",
            "FromUserName",
            "CreateTime",
            "MsgType",
            "Event",
            "Token",
            "OrderID",
            "BizID",
            "WayBillID",
            "ResultCode",
            "ResultMsg",
            "WaybillData",
        ),
        ("Token", "OrderID", "BizID"),
    ),
    "check_biz": EventSpec(
        "event_push/express/provider/Review_merchant_events.md",
        "运力方",
        "check_biz",
        (
            "ToUserName",
            "FromUserName",
            "CreateTime",
            "MsgType",
            "Event",
            "BizID",
            "ResultCode",
            "ResultMsg",
            "Quota",
        ),
        (),
    ),
    "remind_waybill": EventSpec(
        "event_push/express/provider/User_reminder.md",
        "运力方",
        "remind_waybill",
        ("ToUserName", "FromUserName", "CreateTime", "MsgType", "Event", "ResultCode"),
        (),
    ),
    "cancel_single_waybill": EventSpec(
        "event_push/express/provider/cancel_order.md",
        "运力方",
        "cancel_single_waybill",
        ("ToUserName", "FromUserName", "CreateTime", "MsgType", "Event", "ResultCode"),
        (),
    ),
    "waybill_notify_query": EventSpec(
        "event_push/express/provider/check_order_status.md",
        "运力方",
        "waybill_notify_query",
        (
            "ToUserName",
            "FromUserName",
            "CreateTime",
            "MsgType",
            "Event",
            "ResultCode",
            "ResultMsg",
            "Path",
            "WaybillCreateTime",
        ),
        (),
    ),
    "waybill_query_expect_time_range": EventSpec(
        "event_push/express/provider/check_reservation.md",
        "运力方",
        "waybill_query_expect_time_range",
        (
            "ToUserName",
            "FromUserName",
            "CreateTime",
            "MsgType",
            "Event",
            "ResultCode",
            "ExpectTimeRange",
            "ValidTimeRange",
        ),
        (),
    ),
    "query_single_waybill_fee": EventSpec(
        "event_push/express/provider/check_standard_shipping.md",
        "运力方",
        "query_single_waybill",
        (
            "ToUserName",
            "FromUserName",
            "CreateTime",
            "MsgType",
            "Event",
            "ResultCode",
            "OnlinePay",
            "PayResult",
        ),
        (),
    ),
    "add_express_path": EventSpec(
        "event_push/express/provider/logistics.onPathUpdate.md", "运力方", "", (), ()
    ),
    "notify_single_waybill_pay": EventSpec(
        "event_push/express/provider/payment_completion_notification.md",
        "运力方",
        "query_single_waybill_pay",
        ("ToUserName", "FromUserName", "CreateTime", "MsgType", "Event", "ResultCode"),
        (),
    ),
    "query_single_waybill": EventSpec(
        "event_push/express/provider/query_waybill.md",
        "运力方",
        "query_single_waybill",
        (
            "ToUserName",
            "FromUserName",
            "CreateTime",
            "MsgType",
            "Event",
            "ResultCode",
            "OnlinePay",
            "PayResult",
        ),
        (),
    ),
    "waybill_evaluate_agent": EventSpec(
        "event_push/express/provider/rate_my_brother.md",
        "运力方",
        "waybill_evaluate_agent",
        ("ToUserName", "FromUserName", "CreateTime", "MsgType", "Event", "ResultCode"),
        (),
    ),
    "add_single_waybill": EventSpec(
        "event_push/express/provider/shipping_capacity_order.md",
        "运力方",
        "add_single_waybill",
        ("ToUserName", "FromUserName", "CreateTime", "MsgType", "Event", "ResultCode"),
        (),
    ),
    "waybill_complaint": EventSpec(
        "event_push/express/provider/user_complaints.md",
        "运力方",
        "waybill_complaint",
        ("ToUserName", "FromUserName", "CreateTime", "MsgType", "Event", "ResultCode"),
        (),
    ),
    "wxa_comment_bad_score": EventSpec(
        "event_push/guarantee/negative.md", "小程序开发者", "", (), ()
    ),
    "wxalive_push_message_notify": EventSpec(
        "event_push/liveplayer/longterm_subscription.md", "小程序开发者", "", (), ()
    ),
    "wxalive_follow_notify": EventSpec(
        "event_push/liveplayer/status_synchronization.md", "小程序开发者", "", (), ()
    ),
    "secvod_upload_event": EventSpec(
        "event_push/mini_drama/asset_upload_completion_event.md",
        "小程序开发者",
        "",
        (),
        (),
    ),
    "secvod_audit_event": EventSpec(
        "event_push/mini_drama/drama_review_status_event.md", "小程序开发者", "", (), ()
    ),
    "wxa_punish_event": EventSpec(
        "event_push/platform/Penalty_for_Violation.md", "小程序开发者", "", (), ()
    ),
    "user_authorization_revoke": EventSpec(
        "event_push/platform/authorized_user_information_changes.md",
        "小程序开发者",
        "",
        (),
        (),
    ),
}

for name in ("user_info_modified", "user_authorization_cancellation"):
    EVENTS[name] = EVENTS["user_authorization_revoke"]
