from typing import Union

from pydantic import Field

from ....core.models import BaseResponse, JSONObject
from ._request import V2Request


class ReportRequest(V2Request):
    interface_url: str = Field(min_length=1, description="接口URL。")
    user_ip: str = Field(min_length=1, description="访问接口IP。")
    trades: Union[str, list[JSONObject]] = Field(description="上报数据包。")


class ReportResponse(BaseResponse):
    return_code: str = Field(description="返回状态码")
    return_msg: str = Field(description="返回信息")
    result_code: str = Field(description="业务结果")
