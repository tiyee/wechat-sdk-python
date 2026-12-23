"""微信支付 V2 付款码支付的数据模型."""

from typing import Optional

from pydantic import Field

from ....core.models import BaseResponse
from ._request import V2Request, XMLPositiveInteger


class PayRequest(V2Request):
    """付款码支付的请求参数.

    Attributes:
        out_trade_no: 商户订单号。
        body: 商品描述。
        total_fee: 订单金额。
        sp_bill_create_ip: 终端IP。协议字段为 spbill_create_ip。
        auth_code: 付款码。
    """

    out_trade_no: str = Field(min_length=1, description="商户订单号。")
    body: str = Field(min_length=1, description="商品描述。")
    total_fee: XMLPositiveInteger = Field(description="订单金额。")
    sp_bill_create_ip: str = Field(
        alias="spbill_create_ip", min_length=1, description="终端IP。"
    )
    auth_code: str = Field(min_length=1, description="付款码。")


class PayResponse(BaseResponse):
    """付款码支付的响应数据.

    Attributes:
        return_code: 返回状态码。
        return_msg: 返回信息。
        app_id: 公众账号ID。协议字段为 appid。
        mch_id: 商户号。
        device_info: 设备号。
        nonce_str: 随机字符串。
        sign: 签名。
        result_code: 业务结果。
        err_code: 错误代码。
        err_code_des: 错误代码描述。
        open_id: 用户标识。协议字段为 openid。
        is_subscribe: 该字段已废弃。
        trade_type: 交易类型。
        bank_type: 付款银行。
        fee_type: 货币类型。
        total_fee: 订单金额。
        settlement_total_fee: 应结订单金额。
        coupon_fee: 代金券金额。
        cash_fee_type: 现金支付货币类型。
        cash_fee: 现金支付金额。
        transaction_id: 微信支付订单号。
        attach: 商家数据包。
        time_end: 支付完成时间。
        promotion_detail: 营销详情。
        out_trade_no: 商户订单号。
    """

    return_code: str = Field(description="返回状态码")
    return_msg: str = Field(description="返回信息")
    app_id: str = Field(alias="appid", description="公众账号ID")
    mch_id: str = Field(description="商户号")
    device_info: Optional[str] = Field(None, description="设备号")
    nonce_str: str = Field(description="随机字符串")
    sign: str = Field(description="签名")
    result_code: str = Field(description="业务结果")
    err_code: Optional[str] = Field(None, description="错误代码")
    err_code_des: Optional[str] = Field(None, description="错误代码描述")
    open_id: str = Field(alias="openid", description="用户标识")
    is_subscribe: str = Field(description="该字段已废弃")
    trade_type: str = Field(description="交易类型")
    bank_type: str = Field(description="付款银行")
    fee_type: Optional[str] = Field(None, description="货币类型")
    total_fee: str = Field(description="订单金额")
    settlement_total_fee: Optional[str] = Field(None, description="应结订单金额")
    coupon_fee: Optional[str] = Field(None, description="代金券金额")
    cash_fee_type: Optional[str] = Field(None, description="现金支付货币类型")
    cash_fee: Optional[str] = Field(None, description="现金支付金额")
    transaction_id: str = Field(description="微信支付订单号")
    attach: Optional[str] = Field(None, description="商家数据包")
    time_end: str = Field(description="支付完成时间")
    promotion_detail: Optional[str] = Field(None, description="营销详情")
    out_trade_no: str = Field(description="商户订单号")
