from typing import Annotated, Optional

from pydantic import Field
from typing_extensions import Required, TypedDict

from wechat_sdk.core.models import JSONObject, JSONValue
from wechat_sdk.core.models import StatusResponse as StatusResponse


class AddCheckInOptionBody(TypedDict, total=False):
    """创建打卡规则的 JSON 业务字段。"""

    effective_now: JSONValue
    group: JSONObject


class AddCheckInRecordBody(TypedDict, total=False):
    """添加打卡记录的 JSON 业务字段。"""

    records: Required[list[JSONValue]]


class AddCheckInUserFaceBody(TypedDict, total=False):
    """录入打卡人员人脸信息的 JSON 业务字段。"""

    user_id: Annotated[str, Field(alias="userid")]
    user_face: Annotated[str, Field(alias="userface")]


class ClearCheckInOptionArrayFieldBody(TypedDict, total=False):
    """清空打卡规则数组元素的 JSON 业务字段。"""

    group_id: Required[Annotated[JSONValue, Field(alias="groupid")]]
    clear_field: Required[list[JSONValue]]
    effective_now: JSONValue


class DelCheckInOptionBody(TypedDict, total=False):
    """删除打卡规则的 JSON 业务字段。"""

    group_id: Required[Annotated[JSONValue, Field(alias="groupid")]]
    effective_now: JSONValue


class GetCheckInDayDataBody(TypedDict, total=False):
    """获取打卡日报数据的 JSON 业务字段。"""

    start_time: Required[Annotated[int, Field(alias="starttime")]]
    end_time: Required[Annotated[int, Field(alias="endtime")]]
    user_id_list: Required[Annotated[list[str], Field(alias="useridlist")]]


class GetCheckInDayDataResponse(StatusResponse):
    """获取打卡日报数据的返回字段。"""

    datas: Optional[list[JSONObject]] = Field(None, description="日报数据列表")


class GetCheckInMonthDataBody(TypedDict, total=False):
    """获取打卡月报数据的 JSON 业务字段。"""

    start_time: Required[Annotated[int, Field(alias="starttime")]]
    end_time: Required[Annotated[int, Field(alias="endtime")]]
    user_id_list: Required[Annotated[list[str], Field(alias="useridlist")]]


class GetCheckInMonthDataResponse(StatusResponse):
    """获取打卡月报数据的返回字段。"""

    datas: Optional[list[JSONObject]] = Field(None, description="月报数据列表")


class GetCheckInDataBody(TypedDict, total=False):
    """获取打卡记录数据的 JSON 业务字段。"""

    open_check_in_data_type: Required[
        Annotated[JSONValue, Field(alias="opencheckindatatype")]
    ]
    start_time: Required[Annotated[JSONValue, Field(alias="starttime")]]
    end_time: Required[Annotated[JSONValue, Field(alias="endtime")]]
    user_id_list: Required[Annotated[list[JSONValue], Field(alias="useridlist")]]


class GetCheckInDataResponse(StatusResponse):
    """获取打卡记录数据的返回字段。"""

    check_in_data: JSONValue = Field(
        None, alias="checkindata", description="checkindata"
    )


class GetCheckInOptionBody(TypedDict, total=False):
    """获取员工打卡规则的 JSON 业务字段。"""

    datetime: Required[JSONValue]
    user_id_list: Required[Annotated[list[JSONValue], Field(alias="useridlist")]]


class GetCheckInOptionResponse(StatusResponse):
    """获取员工打卡规则的返回字段。"""

    info: Optional[list[JSONObject]] = Field(None, description="返回的打卡规则列表")


class GetCheckInScheduleListBody(TypedDict, total=False):
    """获取打卡人员排班信息的 JSON 业务字段。"""

    start_time: Required[Annotated[int, Field(alias="starttime")]]
    end_time: Required[Annotated[int, Field(alias="endtime")]]
    user_id_list: Required[Annotated[list[str], Field(alias="useridlist")]]


class GetCheckInScheduleListResponse(StatusResponse):
    """获取打卡人员排班信息的返回字段。"""

    schedule_list: Optional[list[JSONObject]] = Field(None, description="排班表信息")


class GetCorpCheckInOptionResponse(StatusResponse):
    """获取企业所有打卡规则的返回字段。"""

    group: Optional[list[JSONObject]] = Field(None, description="企业规则信息列表")


class PunchCorrectionBody(TypedDict, total=False):
    """为打卡人员补卡的 JSON 业务字段。"""

    user_id: Required[Annotated[str, Field(alias="userid")]]
    schedule_date_time: Required[int]
    schedule_check_in_time: Annotated[int, Field(alias="schedule_checkin_time")]
    check_in_time: Required[Annotated[int, Field(alias="checkin_time")]]
    remark: str


class SetCheckInScheduleListBody(TypedDict, total=False):
    """为打卡人员排班的 JSON 业务字段。"""

    group_id: Required[Annotated[JSONValue, Field(alias="groupid")]]
    items: Required[list[JSONValue]]
    year_month: Required[Annotated[JSONValue, Field(alias="yearmonth")]]


class UpdateCheckInOptionBody(TypedDict, total=False):
    """修改打卡规则的 JSON 业务字段。"""

    effective_now: JSONValue
    group: JSONObject


AddCheckinOptionBody = AddCheckInOptionBody
AddCheckinRecordBody = AddCheckInRecordBody
AddcheckinuserfaceBody = AddCheckInUserFaceBody
ClearCheckinOptionArrayFieldBody = ClearCheckInOptionArrayFieldBody
DelCheckinOptionBody = DelCheckInOptionBody
GetcheckinDaydataBody = GetCheckInDayDataBody
GetcheckinDaydataResponse = GetCheckInDayDataResponse
GetcheckinMonthdataBody = GetCheckInMonthDataBody
GetcheckinMonthdataResponse = GetCheckInMonthDataResponse
GetcheckindataBody = GetCheckInDataBody
GetcheckindataResponse = GetCheckInDataResponse
GetcheckinoptionBody = GetCheckInOptionBody
GetcheckinoptionResponse = GetCheckInOptionResponse
GetcheckinschedulistBody = GetCheckInScheduleListBody
GetcheckinschedulistResponse = GetCheckInScheduleListResponse
GetcorpcheckinoptionResponse = GetCorpCheckInOptionResponse
SetcheckinschedulistBody = SetCheckInScheduleListBody
UpdateCheckinOptionBody = UpdateCheckInOptionBody
