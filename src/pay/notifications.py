"""Authenticated API v3 notifications, including shared event names across products."""

import json
from dataclasses import dataclass
from typing import Mapping

import httpx

from ..core.request import validate_request
from ._resource import PayResource
from .models.notifications import PaymentNotification
from .sign import PayCryptoError
from .sign import decrypt_resource as decrypt_resource


@dataclass(frozen=True)
class _Scenario:
    """微信支付通知的事件和商户标识约定.

    Attributes:
        events: 适用的事件类型。
        original_types: 解密前标注的原始资源类型。
        merchant_field: 用于核对商户身份的字段。
        reference: 业务单据的关联字段。
    """

    events: tuple
    original_types: tuple
    merchant_field: str
    reference: str


_REFUNDS = ("REFUND.SUCCESS", "REFUND.ABNORMAL", "REFUND.CLOSED")
_SCENARIOS = {
    "payment": _Scenario(
        ("TRANSACTION.SUCCESS",), ("transaction",), "mchid", "out_trade_no"
    ),
    "partner_payment": _Scenario(
        ("TRANSACTION.SUCCESS",), ("transaction",), "sp_mchid", "out_trade_no"
    ),
    "combine": _Scenario(
        ("TRANSACTION.SUCCESS",),
        ("transaction",),
        "combine_mchid",
        "combine_out_trade_no",
    ),
    "refund": _Scenario(_REFUNDS, ("refund",), "mchid", "out_refund_no"),
    "medical": _Scenario(("MEDICAL_INSURANCE.SUCCESS",), (), "", "mix_trade_no"),
    "payscore": _Scenario(
        ("PAYSCORE.USER_CONFIRM", "PAYSCORE.USER_PAID"),
        ("payscore",),
        "mchid",
        "out_order_no",
    ),
    "parking_entry": _Scenario(
        ("TRANSACTION.SUCCESS",), (), "sp_mchid", "out_parking_no"
    ),
    "parking_payment": _Scenario(
        ("TRANSACTION.SUCCESS", "TRANSACTION.FAIL", "TRANSACTION.PAY_BACK"),
        (),
        "sp_mchid",
        "out_trade_no",
    ),
    "profitsharing": _Scenario(
        ("TRANSACTION.SUCCESS",), ("profitsharing",), "", "out_order_no"
    ),
    "transfer": _Scenario(
        ("MCHTRANSFER.BILL.FINISHED",), ("mch_payment",), "mch_id", "out_bill_no"
    ),
    "transfer_authorization": _Scenario(
        ("MCHTRANSFER.AUTHORIZATION.CONFIRMED", "MCHTRANSFER.AUTHORIZATION.CLOSED"),
        ("mch_payment",),
        "",
        "out_authorization_no",
    ),
    "coupon": _Scenario(
        ("COUPON.USE",), ("coupon",), "stock_creator_mchid", "coupon_id"
    ),
    "mall_authorization": _Scenario(
        ("MALL_AUTH.ACTIVATE_CARD",), ("discount_card",), "mchid", "openid"
    ),
    "mall_payment": _Scenario(
        ("MALL_TRANSACTION.SUCCESS",), ("discount_card",), "mchid", "transaction_id"
    ),
    "mall_refund": _Scenario(
        ("MALL_REFUND.SUCCESS",), ("discount_card", "mall_refund"), "mchid", "refund_id"
    ),
    "complaint": _Scenario(
        ("COMPLAINT.CREATE", "COMPLAINT.STATE_CHANGE"),
        ("complaint",),
        "",
        "complaint_id",
    ),
    "security": _Scenario(
        ("SECURITY_ECHO.SUCCESS",), ("security",), "", "echo_message"
    ),
}


class Notifications(PayResource):
    """解析和应答微信支付通知."""

    @validate_request
    def parse(
        self, headers: Mapping[str, str], body: bytes, *, scenario: str
    ) -> PaymentNotification:
        """接口英文名：POST {notify_url}.

        该接口用于验签并解密微信支付向商户投递的业务通知。

        Args:
            headers (Mapping[str, str]): 微信回调请求的原始 HTTP 头。
            body (bytes): 原始通知报文字节。
            scenario (str): 用于校验事件类型和商户标识的业务场景。

        Returns:
            PaymentNotification: 验签后的通知信封，plaintext 为当前业务场景的解密数据。

        Notes:
            https://pay.weixin.qq.com/doc/v3/merchant/4012075420.md
        """
        rule = _SCENARIOS[scenario]
        self.client.verify_signature(headers, body)
        try:
            envelope = json.loads(body)
            event = envelope["event_type"]
            resource = envelope["resource"]
            if (
                not envelope["id"]
                or envelope["resource_type"] != "encrypt-resource"
                or event not in rule.events
                or (
                    rule.original_types
                    and resource.get("original_type") not in rule.original_types
                )
            ):
                raise PayCryptoError("Unexpected payment notification type")
            data = json.loads(self.client.decrypt_resource(resource))
            if not isinstance(data, dict) or not data.get(rule.reference):
                raise PayCryptoError("Missing payment notification business identifier")
            if (
                rule.merchant_field
                and data.get(rule.merchant_field) != self.client.merchant.mch_id
            ):
                raise PayCryptoError("Unexpected notification merchant")
            if scenario == "profitsharing":
                receiver = data.get("receiver")
                if (
                    not data.get("mchid")
                    or not isinstance(receiver, dict)
                    or receiver.get("type") != "MERCHANT_ID"
                    or receiver.get("account") != self.client.merchant.mch_id
                ):
                    raise PayCryptoError("Unexpected profitsharing receiver")
            if scenario == "partner_payment" and not data.get("sub_mchid"):
                raise PayCryptoError("Missing notification sub-merchant")
            if scenario in {"payment", "partner_payment"} and (
                data.get("trade_state") != "SUCCESS"
                or type(data["amount"]["total"]) is not int
            ):
                raise PayCryptoError("Invalid payment result")
            if scenario == "combine":
                orders = data["sub_orders"]
                if (
                    not isinstance(orders, list)
                    or not orders
                    or any(
                        not order.get("out_trade_no")
                        or not order.get("mchid")
                        or order.get("trade_state") != "SUCCESS"
                        or type(order["amount"]["total_amount"]) is not int
                        for order in orders
                    )
                ):
                    raise PayCryptoError("Invalid combined payment result")
            if (
                scenario == "refund"
                and data.get("refund_status") != event.split(".")[1]
            ):
                raise PayCryptoError("Inconsistent refund status")
        except (
            KeyError,
            TypeError,
            AttributeError,
            UnicodeError,
            json.JSONDecodeError,
        ) as exc:
            raise PayCryptoError("Invalid payment notification") from exc
        return self.client.result_processor.payment_notification(
            {**envelope, "plaintext": data}
        )

    @staticmethod
    def acknowledge() -> httpx.Response:
        """Return success after the application commits its idempotent business update.

        Returns:
            httpx.Response: 通知处理成功的 HTTP 响应。
        """
        return httpx.Response(204)

    @staticmethod
    def reject(message: str) -> httpx.Response:
        """生成支付通知处理失败的 HTTP 响应.

        Args:
            message (str): 消息内容。

        Returns:
            httpx.Response: 通知处理失败的 HTTP 响应。
        """
        return httpx.Response(500, json={"code": "FAIL", "message": message})
