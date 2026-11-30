from typing import Optional

from pydantic import Field

from wechat_sdk.core.models import BaseRequest, BaseResponse
from wechat_sdk.core.models import StatusResponse as StatusResponse


class InvokeCloudFunctionResponse(BaseResponse):
    resp_data: Optional[str] = Field(
        None, description="云函数返回的数据，为 JSON 字符串格式"
    )


class AddDelayedFunctionTaskRequest(BaseRequest):
    env: str = Field(description="环境ID。")
    function_name: str = Field(description="函数名称。")
    data: str = Field(description="发送的数据包，格式必须为JSONString。")
    delay_time: int = Field(
        ge=6, le=2592000, description="延迟时间，单位：秒，合法范围：6秒-30天。"
    )


class InvokeCloudFunctionRequest(BaseRequest):
    env: str = Field(description="云开发环境 ID，用于指定要触发云函数的环境。")
    name: str = Field(description="云函数名称，即要触发的云函数的函数名。")
    req_data: str = Field(description="传递给云函数的输入参数，为 JSON 字符串格式。")
