from pydantic import Field
from typing_extensions import Required, TypedDict

from wechat_sdk.core.models import JSONValue, StatusResponse


class GetDeviceFeatureBody(TypedDict, total=False):
    """获取设备自定义参数的 JSON 业务字段。"""

    device_sn: JSONValue


class GetDeviceFeatureResponse(StatusResponse):
    """获取设备自定义参数的返回字段。"""

    device_feature: JSONValue = Field(
        None, description="设备反馈的自定义标识串（可以由厂商自由扩展）"
    )


class GetHardwareCheckinDataBody(TypedDict, total=False):
    """获取设备打卡数据的 JSON 业务字段。"""

    filter_type: JSONValue
    starttime: Required[JSONValue]
    endtime: Required[JSONValue]
    useridlist: Required[list[JSONValue]]


class GetHardwareCheckinDataResponse(StatusResponse):
    """获取设备打卡数据的返回字段。"""

    checkindata: JSONValue = Field(None, description="checkindata")
