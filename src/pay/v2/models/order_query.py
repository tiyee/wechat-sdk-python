"""微信支付 V2 订单查询的数据模型."""

from typing import Optional

from pydantic import Field

from ....core.models import BaseResponse
from ._request import V2Request


class GetOrderRequest(V2Request):
    """查询指定订单.

    Attributes:
        transaction_id: 微信支付订单号，与 out_trade_no 二选一；微信建议优先使用此编号。
        out_trade_no: 商户系统中的订单号，与 transaction_id 二选一。
    """

    transaction_id: Optional[str] = Field(
        None,
        description="微信支付订单号，与 out_trade_no 二选一；微信建议优先使用此编号。",
    )
    out_trade_no: Optional[str] = Field(
        None, description="商户系统中的订单号，与 transaction_id 二选一。"
    )


class GetOrderResponse(BaseResponse):
    """查询订单的响应数据.

    Attributes:
        return_code: 返回状态码。
        return_msg: 返回信息。
        app_id: 公众账号ID。协议字段为 appid。
        mch_id: 商户号。
        nonce_str: 随机字符串。
        sign: 签名。
        result_code: 业务结果。
        err_code: 错误代码。
        err_code_des: 错误代码描述。
        device_info: 设备号。
        open_id: 用户标识。协议字段为 openid。
        is_subscribe: 该字段已废弃。
        trade_type: 交易类型。
        trade_state: 交易状态。
        bank_type: 付款银行。
        total_fee: 标价金额。
        settlement_total_fee: 应结订单金额。
        fee_type: 标价币种。
        cash_fee: 现金支付金额。
        cash_fee_type: 现金支付币种。
        coupon_fee: 代金券金额。
        coupon_count: 代金券使用数量。
        transaction_id: 微信支付订单号。
        attach: 附加数据。
        time_end: 支付完成时间。
        trade_state_desc: 交易状态描述。
        out_trade_no: 商户订单号。
    """

    return_code: str = Field(description="返回状态码")
    return_msg: str = Field(description="返回信息")
    app_id: str = Field(alias="appid", description="公众账号ID")
    mch_id: str = Field(description="商户号")
    nonce_str: str = Field(description="随机字符串")
    sign: str = Field(description="签名")
    result_code: str = Field(description="业务结果")
    err_code: Optional[str] = Field(None, description="错误代码")
    err_code_des: Optional[str] = Field(None, description="错误代码描述")
    device_info: Optional[str] = Field(None, description="设备号")
    open_id: Optional[str] = Field(None, alias="openid", description="用户标识")
    is_subscribe: Optional[str] = Field(None, description="该字段已废弃")
    trade_type: Optional[str] = Field(None, description="交易类型")
    trade_state: str = Field(description="交易状态")
    bank_type: Optional[str] = Field(None, description="付款银行")
    total_fee: Optional[str] = Field(None, description="标价金额")
    settlement_total_fee: Optional[str] = Field(None, description="应结订单金额")
    fee_type: Optional[str] = Field(None, description="标价币种")
    cash_fee: Optional[str] = Field(None, description="现金支付金额")
    cash_fee_type: Optional[str] = Field(None, description="现金支付币种")
    coupon_fee: Optional[str] = Field(None, description="代金券金额")
    coupon_count: Optional[str] = Field(None, description="代金券使用数量")
    transaction_id: Optional[str] = Field(None, description="微信支付订单号")
    attach: Optional[str] = Field(None, description="附加数据")
    time_end: Optional[str] = Field(None, description="支付完成时间")
    trade_state_desc: Optional[str] = Field(None, description="交易状态描述")
    out_trade_no: str = Field(description="商户订单号")
