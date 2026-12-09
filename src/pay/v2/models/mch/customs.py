from typing import Optional

from pydantic import Field

from .....core.models import BaseResponse
from .._request import V2Request


class CustomDeclareOrderRequest(V2Request):
    transaction_id: str = Field(min_length=1, description="微信支付订单号。")
    customs: str = Field(min_length=1, description="海关。")
    mch_customs_no: Optional[str] = Field(None, description="商户海关备案号。")


class CustomDeclareQueryRequest(V2Request):
    customs: str = Field(min_length=1, description="海关。")
    transaction_id: Optional[str] = Field(None, description="微信支付订单号。")
    out_trade_no: Optional[str] = Field(None, description="商户订单号。")
    sub_order_no: Optional[str] = Field(None, description="商户子订单号。")
    sub_order_id: Optional[str] = Field(None, description="微信子订单号。")


class CustomDeclareOrderResponse(BaseResponse):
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
    cert_check_result: str = Field(description="订购人和支付人身份信息校验结果")
    verify_department: str = Field(description="验核机构")
    verify_department_trade_id: str = Field(description="验核机构交易流水号")


class CustomDeclareQueryResponse(BaseResponse):
    return_code: str = Field(description="返回状态码")
    return_msg: Optional[str] = Field(None, description="返回信息")
    sign: str = Field(description="签名")
    app_id: str = Field(alias="appid", description="公众账号ID")
    mch_id: str = Field(description="商户号")
    result_code: str = Field(description="业务结果")
    err_code: Optional[str] = Field(None, description="错误代码")
    err_code_des: Optional[str] = Field(None, description="错误代码描述")
    transaction_id: str = Field(description="微信支付订单号")
    count: str = Field(description="笔数")
    verify_department: str = Field(description="验核机构")
    verify_department_trade_id: str = Field(description="验核机构交易流水号")
