"""微信支付 V2 支付保障的数据模型."""

from typing import Union

from pydantic import Field

from ....core.models import BaseResponse, JSONObject
from ._request import V2Request


class ReportRequest(V2Request):
    """交易保障上报的请求参数.

    Attributes:
        interface_url: 接口URL。
        user_ip: 访问接口IP。
        trades: 上报数据包。
    """

    interface_url: str = Field(min_length=1, description="接口URL。")
    user_ip: str = Field(min_length=1, description="访问接口IP。")
    trades: Union[str, list[JSONObject]] = Field(description="上报数据包。")


class ReportResponse(BaseResponse):
    """交易保障上报的响应数据.

    Attributes:
        return_code: 返回状态码。
        return_msg: 返回信息。
        result_code: 业务结果。
    """

    return_code: str = Field(description="返回状态码")
    return_msg: str = Field(description="返回信息")
    result_code: str = Field(description="业务结果")
