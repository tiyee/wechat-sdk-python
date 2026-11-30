from pydantic import Field

from wechat_sdk.core.models import BaseResponse


class ReportResponse(BaseResponse):
    return_code: str = Field(description="返回状态码")
    return_msg: str = Field(description="返回信息")
    result_code: str = Field(description="业务结果")
