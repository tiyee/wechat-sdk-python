from typing import Annotated

from pydantic import Field
from typing_extensions import Required, TypedDict

from ...core.models import JSONValue, StatusResponse


class GetDeviceFeatureBody(TypedDict, total=False):
    """获取设备自定义参数的 JSON 业务字段。"""

    device_sn: str


class GetDeviceFeatureResponse(StatusResponse):
    """获取设备自定义参数的返回字段。"""

    device_feature: JSONValue = Field(
        None, description="设备反馈的自定义标识串（可以由厂商自由扩展）"
    )


class GetHardwareCheckInDataBody(TypedDict, total=False):
    """获取设备打卡数据的 JSON 业务字段。"""

    filter_type: int
    start_time: Required[Annotated[int, Field(alias="starttime")]]
    end_time: Required[Annotated[int, Field(alias="endtime")]]
    user_id_list: Required[Annotated[list[str], Field(alias="useridlist")]]


class GetHardwareCheckInDataResponse(StatusResponse):
    """获取设备打卡数据的返回字段。"""

    check_in_data: JSONValue = Field(
        None, alias="checkindata", description="checkindata"
    )


GetHardwareCheckinDataBody = GetHardwareCheckInDataBody
GetHardwareCheckinDataResponse = GetHardwareCheckInDataResponse
