from typing import Optional

from pydantic import Field

from .....core.models import BaseResponse
from .._request import V2Request


class ReverseRequest(V2Request):
    transaction_id: Optional[str] = Field(None, description="微信订单号。")
    out_trade_no: Optional[str] = Field(None, description="商户订单号。")


class ReverseResponse(BaseResponse):
    return_code: str = Field(description="返回状态码")
    return_msg: str = Field(description="返回信息")
    app_id: str = Field(alias="appid", description="公众账号ID")
    mch_id: str = Field(description="商户号")
    nonce_str: str = Field(description="随机字符串")
    sign: str = Field(description="签名")
    result_code: str = Field(description="业务结果")
    err_code: Optional[str] = Field(None, description="错误代码")
    err_code_des: Optional[str] = Field(None, description="错误描述")
    recall: Optional[str] = Field(None, description="是否重调")
