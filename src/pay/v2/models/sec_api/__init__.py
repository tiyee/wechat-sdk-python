"""微信支付 V2 证书认证的数据模型."""

from typing import Optional

from pydantic import Field

from .....core.models import BaseResponse
from .._request import V2Request


class ReverseRequest(V2Request):
    """撤销订单的请求参数.

    Attributes:
        transaction_id: 微信订单号。
        out_trade_no: 商户订单号。
    """

    transaction_id: Optional[str] = Field(None, description="微信订单号。")
    out_trade_no: Optional[str] = Field(None, description="商户订单号。")


class ReverseResponse(BaseResponse):
    """撤销订单的响应数据.

    Attributes:
        return_code: 返回状态码。
        return_msg: 返回信息。
        app_id: 公众账号ID。协议字段为 appid。
        mch_id: 商户号。
        nonce_str: 随机字符串。
        sign: 签名。
        result_code: 业务结果。
        err_code: 错误代码。
        err_code_des: 错误描述。
        recall: 是否重调。
    """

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
