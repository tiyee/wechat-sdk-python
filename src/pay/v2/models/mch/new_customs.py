"""微信支付 V2 商户重新报关的数据模型."""

from typing import Optional

from pydantic import Field

from .....core.models import BaseResponse
from .._request import V2Request


class CustomDeclareRedeclareRequest(V2Request):
    """重推报关的请求参数.

    Attributes:
        customs: 海关。
        mch_customs_no: 商户海关备案号。
        transaction_id: 微信支付订单号。
        out_trade_no: 商户订单号。
    """

    customs: str = Field(min_length=1, description="海关。")
    mch_customs_no: Optional[str] = Field(None, description="商户海关备案号。")
    transaction_id: Optional[str] = Field(None, description="微信支付订单号。")
    out_trade_no: Optional[str] = Field(None, description="商户订单号。")


class CustomDeclareRedeclareResponse(BaseResponse):
    """重推报关的响应数据.

    Attributes:
        return_code: 返回状态码。
        return_msg: 返回信息。
        sign_type: 签名类型。
        sign: 签名。
        app_id: 公众账号ID。协议字段为 appid。
        mch_id: 商户号。
        result_code: 业务结果。
        err_code: 错误代码。
        err_code_des: 错误代码描述。
        state: 状态码。
        transaction_id: 微信支付订单号。
        sub_order_no: 商户子订单号。
        sub_order_id: 微信子订单号。
        modify_time: 最后更新时间。
        explanation: 申报结果说明。
    """

    return_code: str = Field(description="返回状态码")
    return_msg: Optional[str] = Field(None, description="返回信息")
    sign_type: str = Field(description="签名类型")
    sign: str = Field(description="签名")
    app_id: str = Field(alias="appid", description="公众账号ID")
    mch_id: str = Field(description="商户号")
    result_code: str = Field(description="业务结果")
    err_code: Optional[str] = Field(None, description="错误代码")
    err_code_des: Optional[str] = Field(None, description="错误代码描述")
    state: str = Field(description="状态码")
    transaction_id: str = Field(description="微信支付订单号")
    sub_order_no: Optional[str] = Field(None, description="商户子订单号")
    sub_order_id: Optional[str] = Field(None, description="微信子订单号")
    modify_time: str = Field(description="最后更新时间")
    explanation: Optional[str] = Field(None, description="申报结果说明")
