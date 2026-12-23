"""小程序云开发云函数的数据模型."""

from typing import Optional

from pydantic import Field

from ....core.models import BaseRequest, BaseResponse
from ....core.models import StatusResponse as StatusResponse


class InvokeCloudFunctionResponse(BaseResponse):
    """触发云函数的响应数据.

    Attributes:
        resp_data: 云函数返回的数据，为 JSON 字符串格式。
    """

    resp_data: Optional[str] = Field(
        None, description="云函数返回的数据，为 JSON 字符串格式"
    )


class AddDelayedFunctionTaskRequest(BaseRequest):
    """延时调用云函数的请求参数.

    Attributes:
        env: 环境ID。
        function_name: 函数名称。
        data: 发送的数据包，格式必须为JSONString。
        delay_time: 延迟时间，单位：秒，合法范围：6秒-30天。
    """

    env: str = Field(description="环境ID。")
    function_name: str = Field(description="函数名称。")
    data: str = Field(description="发送的数据包，格式必须为JSONString。")
    delay_time: int = Field(
        ge=6, le=2592000, description="延迟时间，单位：秒，合法范围：6秒-30天。"
    )


class InvokeCloudFunctionRequest(BaseRequest):
    """触发云函数的请求参数.

    Attributes:
        env: 云开发环境 ID，用于指定要触发云函数的环境。
        name: 云函数名称，即要触发的云函数的函数名。
        req_data: 传递给云函数的输入参数，为 JSON 字符串格式。
    """

    env: str = Field(description="云开发环境 ID，用于指定要触发云函数的环境。")
    name: str = Field(description="云函数名称，即要触发的云函数的函数名。")
    req_data: str = Field(description="传递给云函数的输入参数，为 JSON 字符串格式。")
