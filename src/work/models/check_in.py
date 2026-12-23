"""企业微信打卡的数据模型."""

from typing import Annotated, Optional

from pydantic import Field
from typing_extensions import Required, TypedDict

from ...core.models import JSONObject, JSONValue
from ...core.models import StatusResponse as StatusResponse


class AddCheckInOptionBody(TypedDict, total=False):
    """创建打卡规则的 JSON 业务字段.

    Attributes:
        effective_now: 是否立即生效。
        group: 分组。
    """

    effective_now: bool
    group: JSONObject


class AddCheckInRecordBody(TypedDict, total=False):
    """添加打卡记录的 JSON 业务字段.

    Attributes:
        records: 记录列表。
    """

    records: Required[list[JSONObject]]


class AddCheckInUserFaceBody(TypedDict, total=False):
    """录入打卡人员人脸信息的 JSON 业务字段.

    Attributes:
        user_id: 用户 ID。协议字段为 userid。
        user_face: 用户人脸信息。协议字段为 userface。
    """

    user_id: Annotated[str, Field(alias="userid")]
    user_face: Annotated[str, Field(alias="userface")]


class ClearCheckInOptionArrayFieldBody(TypedDict, total=False):
    """清空打卡规则数组元素的 JSON 业务字段.

    Attributes:
        group_id: 分组 ID。协议字段为 groupid。
        clear_field: 要清除的字段。
        effective_now: 是否立即生效。
    """

    group_id: Required[Annotated[int, Field(alias="groupid")]]
    clear_field: Required[list[int]]
    effective_now: bool


class DelCheckInOptionBody(TypedDict, total=False):
    """删除打卡规则的 JSON 业务字段.

    Attributes:
        group_id: 分组 ID。协议字段为 groupid。
        effective_now: 是否立即生效。
    """

    group_id: Required[Annotated[int, Field(alias="groupid")]]
    effective_now: bool


class GetCheckInDayDataBody(TypedDict, total=False):
    """获取打卡日报数据的 JSON 业务字段.

    Attributes:
        start_time: 开始时间。协议字段为 starttime。
        end_time: 结束时间。协议字段为 endtime。
        user_id_list: 用户 ID 列表。协议字段为 useridlist。
    """

    start_time: Required[Annotated[int, Field(alias="starttime")]]
    end_time: Required[Annotated[int, Field(alias="endtime")]]
    user_id_list: Required[Annotated[list[str], Field(alias="useridlist")]]


class GetCheckInDayDataResponse(StatusResponse):
    """获取打卡日报数据的返回字段.

    Attributes:
        datas: 日报数据列表。
    """

    datas: Optional[list[JSONObject]] = Field(None, description="日报数据列表")


class GetCheckInMonthDataBody(TypedDict, total=False):
    """获取打卡月报数据的 JSON 业务字段.

    Attributes:
        start_time: 开始时间。协议字段为 starttime。
        end_time: 结束时间。协议字段为 endtime。
        user_id_list: 用户 ID 列表。协议字段为 useridlist。
    """

    start_time: Required[Annotated[int, Field(alias="starttime")]]
    end_time: Required[Annotated[int, Field(alias="endtime")]]
    user_id_list: Required[Annotated[list[str], Field(alias="useridlist")]]


class GetCheckInMonthDataResponse(StatusResponse):
    """获取打卡月报数据的返回字段.

    Attributes:
        datas: 月报数据列表。
    """

    datas: Optional[list[JSONObject]] = Field(None, description="月报数据列表")


class GetCheckInDataBody(TypedDict, total=False):
    """获取打卡记录数据的 JSON 业务字段.

    Attributes:
        open_check_in_data_type: 打卡数据类型。协议字段为 opencheckindatatype。
        start_time: 开始时间。协议字段为 starttime。
        end_time: 结束时间。协议字段为 endtime。
        user_id_list: 用户 ID 列表。协议字段为 useridlist。
    """

    open_check_in_data_type: Required[
        Annotated[int, Field(alias="opencheckindatatype")]
    ]
    start_time: Required[Annotated[int, Field(alias="starttime")]]
    end_time: Required[Annotated[int, Field(alias="endtime")]]
    user_id_list: Required[Annotated[list[str], Field(alias="useridlist")]]


class GetCheckInDataResponse(StatusResponse):
    """获取打卡记录数据的返回字段.

    Attributes:
        check_in_data: 打卡数据。协议字段为 checkindata。
    """

    check_in_data: JSONValue = Field(
        None, alias="checkindata", description="checkindata"
    )


class GetCheckInOptionBody(TypedDict, total=False):
    """获取员工打卡规则的 JSON 业务字段.

    Attributes:
        datetime: 日期时间。
        user_id_list: 用户 ID 列表。协议字段为 useridlist。
    """

    datetime: Required[int]
    user_id_list: Required[Annotated[list[str], Field(alias="useridlist")]]


class GetCheckInOptionResponse(StatusResponse):
    """获取员工打卡规则的返回字段.

    Attributes:
        info: 返回的打卡规则列表。
    """

    info: Optional[list[JSONObject]] = Field(None, description="返回的打卡规则列表")


class GetCheckInScheduleListBody(TypedDict, total=False):
    """获取打卡人员排班信息的 JSON 业务字段.

    Attributes:
        start_time: 开始时间。协议字段为 starttime。
        end_time: 结束时间。协议字段为 endtime。
        user_id_list: 用户 ID 列表。协议字段为 useridlist。
    """

    start_time: Required[Annotated[int, Field(alias="starttime")]]
    end_time: Required[Annotated[int, Field(alias="endtime")]]
    user_id_list: Required[Annotated[list[str], Field(alias="useridlist")]]


class GetCheckInScheduleListResponse(StatusResponse):
    """获取打卡人员排班信息的返回字段.

    Attributes:
        schedule_list: 排班表信息。
    """

    schedule_list: Optional[list[JSONObject]] = Field(None, description="排班表信息")


class GetCorpCheckInOptionResponse(StatusResponse):
    """获取企业所有打卡规则的返回字段.

    Attributes:
        group: 企业规则信息列表。
    """

    group: Optional[list[JSONObject]] = Field(None, description="企业规则信息列表")


class PunchCorrectionBody(TypedDict, total=False):
    """为打卡人员补卡的 JSON 业务字段.

    Attributes:
        user_id: 用户 ID。协议字段为 userid。
        schedule_date_time: 日程日期时间。
        schedule_check_in_time: 计划打卡时间。协议字段为 schedule_checkin_time。
        check_in_time: 打卡时间。协议字段为 checkin_time。
        remark: 备注。
    """

    user_id: Required[Annotated[str, Field(alias="userid")]]
    schedule_date_time: Required[int]
    schedule_check_in_time: Annotated[int, Field(alias="schedule_checkin_time")]
    check_in_time: Required[Annotated[int, Field(alias="checkin_time")]]
    remark: str


class SetCheckInScheduleListBody(TypedDict, total=False):
    """为打卡人员排班的 JSON 业务字段.

    Attributes:
        group_id: 分组 ID。协议字段为 groupid。
        items: 条目列表。
        year_month: 年月。协议字段为 yearmonth。
    """

    group_id: Required[Annotated[int, Field(alias="groupid")]]
    items: Required[list[JSONObject]]
    year_month: Required[Annotated[int, Field(alias="yearmonth")]]


class UpdateCheckInOptionBody(TypedDict, total=False):
    """修改打卡规则的 JSON 业务字段.

    Attributes:
        effective_now: 是否立即生效。
        group: 分组。
    """

    effective_now: bool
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
