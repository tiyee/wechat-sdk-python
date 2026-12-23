"""企业微信硬件的数据模型."""

from typing import Annotated

from pydantic import Field
from typing_extensions import Required, TypedDict

from ...core.models import JSONValue, StatusResponse


class GetDeviceFeatureBody(TypedDict, total=False):
    """获取设备自定义参数的 JSON 业务字段.

    Attributes:
        device_sn: 设备序列号。
    """

    device_sn: str


class GetDeviceFeatureResponse(StatusResponse):
    """获取设备自定义参数的返回字段.

    Attributes:
        device_feature: 设备反馈的自定义标识串（可以由厂商自由扩展）。
    """

    device_feature: JSONValue = Field(
        None, description="设备反馈的自定义标识串（可以由厂商自由扩展）"
    )


class GetHardwareCheckInDataBody(TypedDict, total=False):
    """获取设备打卡数据的 JSON 业务字段.

    Attributes:
        filter_type: 过滤类型。
        start_time: 开始时间。协议字段为 starttime。
        end_time: 结束时间。协议字段为 endtime。
        user_id_list: 用户 ID 列表。协议字段为 useridlist。
    """

    filter_type: int
    start_time: Required[Annotated[int, Field(alias="starttime")]]
    end_time: Required[Annotated[int, Field(alias="endtime")]]
    user_id_list: Required[Annotated[list[str], Field(alias="useridlist")]]


class GetHardwareCheckInDataResponse(StatusResponse):
    """获取设备打卡数据的返回字段.

    Attributes:
        check_in_data: 打卡数据。协议字段为 checkindata。
    """

    check_in_data: JSONValue = Field(
        None, alias="checkindata", description="checkindata"
    )


GetHardwareCheckinDataBody = GetHardwareCheckInDataBody
GetHardwareCheckinDataResponse = GetHardwareCheckInDataResponse
