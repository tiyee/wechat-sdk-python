"""微信支付 V2 退款查询的数据模型."""

from typing import Optional

from pydantic import Field

from ....core.models import BaseResponse
from ._request import V2Request


class GetRefundRequest(V2Request):
    """查询退款的请求参数.

    Attributes:
        refund_id: 微信退款单号。
        out_refund_no: 商户退款单号。
        transaction_id: 微信支付订单号。
        out_trade_no: 商户订单号。
    """

    refund_id: Optional[str] = Field(None, description="微信退款单号。")
    out_refund_no: Optional[str] = Field(None, description="商户退款单号。")
    transaction_id: Optional[str] = Field(None, description="微信支付订单号。")
    out_trade_no: Optional[str] = Field(None, description="商户订单号。")


class GetRefundResponse(BaseResponse):
    """查询退款的响应数据.

    Attributes:
        return_code: 返回状态码。
        return_msg: 返回信息。
        result_code: 业务结果。
        err_code: 错误码。
        err_code_des: 错误描述。
        app_id: 公众账号ID。协议字段为 appid。
        mch_id: 商户号。
        nonce_str: 随机字符串。
        sign: 签名。
        total_refund_count: 订单总退款次数。
        transaction_id: 微信订单号。
        total_fee: 订单金额。
        settlement_total_fee: 应结订单金额。
        fee_type: 货币种类。
        cash_fee: 现金支付金额。
        refund_count: 退款笔数。
        refund_fee: 退款总金额。
        coupon_refund_fee: 代金券退款总金额。
        out_trade_no: 商户订单号。
    """

    return_code: str = Field(description="返回状态码")
    return_msg: str = Field(description="返回信息")
    result_code: str = Field(description="业务结果")
    err_code: Optional[str] = Field(None, description="错误码")
    err_code_des: Optional[str] = Field(None, description="错误描述")
    app_id: str = Field(alias="appid", description="公众账号ID")
    mch_id: str = Field(description="商户号")
    nonce_str: str = Field(description="随机字符串")
    sign: str = Field(description="签名")
    total_refund_count: Optional[str] = Field(None, description="订单总退款次数")
    transaction_id: str = Field(description="微信订单号")
    total_fee: Optional[str] = Field(None, description="订单金额")
    settlement_total_fee: Optional[str] = Field(None, description="应结订单金额")
    fee_type: Optional[str] = Field(None, description="货币种类")
    cash_fee: Optional[str] = Field(None, description="现金支付金额")
    refund_count: str = Field(description="退款笔数")
    refund_fee: Optional[str] = Field(None, description="退款总金额")
    coupon_refund_fee: Optional[str] = Field(None, description="代金券退款总金额")
    out_trade_no: str = Field(description="商户订单号")
