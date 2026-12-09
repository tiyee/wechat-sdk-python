from typing import Optional

from pydantic import Field

from .....core.models import BaseResponse
from .._request import V2Request


class CustomDeclareRedeclareRequest(V2Request):
    customs: str = Field(min_length=1, description="海关。")
    mch_customs_no: Optional[str] = Field(None, description="商户海关备案号。")
    transaction_id: Optional[str] = Field(None, description="微信支付订单号。")
    out_trade_no: Optional[str] = Field(None, description="商户订单号。")


class CustomDeclareRedeclareResponse(BaseResponse):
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
