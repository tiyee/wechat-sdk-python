# Generated from src/work/api/check_in.py by tools/generate_aio_api.py.
from typing_extensions import Unpack

from wechat_sdk.core.models import JSONValue, StatusResponse
from wechat_sdk.core.responses import response_parser
from wechat_sdk.work._field_names import wire_body
from wechat_sdk.work.aio_api import WorkAPI
from wechat_sdk.work.models.check_in import (
    AddCheckInOptionBody,
    AddCheckInRecordBody,
    AddCheckInUserFaceBody,
    ClearCheckInOptionArrayFieldBody,
    DelCheckInOptionBody,
    GetCheckInDataBody,
    GetCheckInDataResponse,
    GetCheckInDayDataBody,
    GetCheckInDayDataResponse,
    GetCheckInMonthDataBody,
    GetCheckInMonthDataResponse,
    GetCheckInOptionBody,
    GetCheckInOptionResponse,
    GetCheckInScheduleListBody,
    GetCheckInScheduleListResponse,
    GetCorpCheckInOptionResponse,
    PunchCorrectionBody,
    SetCheckInScheduleListBody,
    UpdateCheckInOptionBody,
)


class CheckInAPI(WorkAPI):
    async def add_check_in_option(
        self, **fields: Unpack[AddCheckInOptionBody]
    ) -> StatusResponse:
        """接口英文名：add_checkin_option

        该接口用于创建打卡规则。

        第三方应用暂不支持此接口。

        :param fields: 已声明的关键字参数使用蛇形命名，嵌套字典使用微信协议字段名。
        :type fields: Unpack[AddCheckInOptionBody]
        :returns: StatusResponse 对象，保留微信返回的业务字段。
        :rtype: StatusResponse

        https://developer.work.weixin.qq.com/document/path/98041
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/checkin/add_checkin_option",
            json=wire_body(AddCheckInOptionBody, fields),
            unsupported=("third-party",),
            result_processor=response_parser(StatusResponse),
        )

    async def add_check_in_record(
        self, **fields: Unpack[AddCheckInRecordBody]
    ) -> StatusResponse:
        """接口英文名：add_checkin_record

        该接口用于添加打卡记录。

        代开发应用、第三方应用暂不支持此接口。

        :param fields: 已声明的关键字参数使用蛇形命名，嵌套字典使用微信协议字段名。
        :type fields: Unpack[AddCheckInRecordBody]
        :returns: StatusResponse 对象，保留微信返回的业务字段。
        :rtype: StatusResponse

        https://developer.work.weixin.qq.com/document/path/99647
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/checkin/add_checkin_record",
            json=self._checked_body(AddCheckInRecordBody, fields),
            unsupported=("customized", "third-party"),
            result_processor=response_parser(StatusResponse),
        )

    async def add_check_in_user_face(
        self, **fields: Unpack[AddCheckInUserFaceBody]
    ) -> StatusResponse:
        """接口英文名：addcheckinuserface

        该接口用于录入打卡人员人脸信息。

        代开发应用、第三方应用暂不支持此接口。

        :param fields: 已声明的关键字参数使用蛇形命名，嵌套字典使用微信协议字段名。
        :type fields: Unpack[AddCheckInUserFaceBody]
        :returns: StatusResponse 对象，保留微信返回的业务字段。
        :rtype: StatusResponse

        https://developer.work.weixin.qq.com/document/path/93378
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/checkin/addcheckinuserface",
            json=wire_body(AddCheckInUserFaceBody, fields),
            unsupported=("customized", "third-party"),
            result_processor=response_parser(StatusResponse),
        )

    async def clear_check_in_option_array_field(
        self, **fields: Unpack[ClearCheckInOptionArrayFieldBody]
    ) -> StatusResponse:
        """接口英文名：clear_checkin_option_array_field

        该接口用于清空打卡规则数组元素。

        第三方应用暂不支持此接口。

        :param fields: 已声明的关键字参数使用蛇形命名，嵌套字典使用微信协议字段名。
        :type fields: Unpack[ClearCheckInOptionArrayFieldBody]
        :returns: StatusResponse 对象，保留微信返回的业务字段。
        :rtype: StatusResponse

        https://developer.work.weixin.qq.com/document/path/98041
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/checkin/clear_checkin_option_array_field",
            json=self._checked_body(ClearCheckInOptionArrayFieldBody, fields),
            unsupported=("third-party",),
            result_processor=response_parser(StatusResponse),
        )

    async def del_check_in_option(
        self, **fields: Unpack[DelCheckInOptionBody]
    ) -> StatusResponse:
        """接口英文名：del_checkin_option

        该接口用于删除打卡规则。

        第三方应用暂不支持此接口。

        :param fields: 已声明的关键字参数使用蛇形命名，嵌套字典使用微信协议字段名。
        :type fields: Unpack[DelCheckInOptionBody]
        :returns: StatusResponse 对象，保留微信返回的业务字段。
        :rtype: StatusResponse

        https://developer.work.weixin.qq.com/document/path/98041
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/checkin/del_checkin_option",
            json=self._checked_body(DelCheckInOptionBody, fields),
            unsupported=("third-party",),
            result_processor=response_parser(StatusResponse),
        )

    async def get_check_in_day_data(
        self, **fields: Unpack[GetCheckInDayDataBody]
    ) -> GetCheckInDayDataResponse:
        """接口英文名：getcheckin_daydata

        该接口用于获取打卡日报数据。

        :param fields: 已声明的关键字参数使用蛇形命名，嵌套字典使用微信协议字段名。
        :type fields: Unpack[GetCheckInDayDataBody]
        :returns: GetCheckInDayDataResponse 对象，保留微信返回的业务字段。
        :rtype: GetCheckInDayDataResponse

        https://developer.work.weixin.qq.com/document/path/93374
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/checkin/getcheckin_daydata",
            json=self._checked_body(GetCheckInDayDataBody, fields),
            result_processor=response_parser(GetCheckInDayDataResponse),
        )

    async def get_check_in_month_data(
        self, **fields: Unpack[GetCheckInMonthDataBody]
    ) -> GetCheckInMonthDataResponse:
        """接口英文名：getcheckin_monthdata

        该接口用于获取打卡月报数据。

        :param fields: 已声明的关键字参数使用蛇形命名，嵌套字典使用微信协议字段名。
        :type fields: Unpack[GetCheckInMonthDataBody]
        :returns: GetCheckInMonthDataResponse 对象，保留微信返回的业务字段。
        :rtype: GetCheckInMonthDataResponse

        https://developer.work.weixin.qq.com/document/path/93387
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/checkin/getcheckin_monthdata",
            json=self._checked_body(GetCheckInMonthDataBody, fields),
            result_processor=response_parser(GetCheckInMonthDataResponse),
        )

    async def get_check_in_data(
        self, **fields: Unpack[GetCheckInDataBody]
    ) -> GetCheckInDataResponse:
        """接口英文名：getcheckindata

        该接口用于获取打卡记录数据。

        :param fields: 已声明的关键字参数使用蛇形命名，嵌套字典使用微信协议字段名。
        :type fields: Unpack[GetCheckInDataBody]
        :returns: GetCheckInDataResponse 对象，保留微信返回的业务字段。
        :rtype: GetCheckInDataResponse

        https://developer.work.weixin.qq.com/document/path/90262
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/checkin/getcheckindata",
            json=self._checked_body(GetCheckInDataBody, fields),
            result_processor=response_parser(GetCheckInDataResponse),
        )

    async def get_check_in_option(
        self, **fields: Unpack[GetCheckInOptionBody]
    ) -> GetCheckInOptionResponse:
        """接口英文名：getcheckinoption

        该接口用于获取员工打卡规则。

        :param fields: 已声明的关键字参数使用蛇形命名，嵌套字典使用微信协议字段名。
        :type fields: Unpack[GetCheckInOptionBody]
        :returns: GetCheckInOptionResponse 对象，保留微信返回的业务字段。
        :rtype: GetCheckInOptionResponse

        https://developer.work.weixin.qq.com/document/path/90263
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/checkin/getcheckinoption",
            json=self._checked_body(GetCheckInOptionBody, fields),
            result_processor=response_parser(GetCheckInOptionResponse),
        )

    async def get_check_in_schedule_list(
        self, **fields: Unpack[GetCheckInScheduleListBody]
    ) -> GetCheckInScheduleListResponse:
        """接口英文名：getcheckinschedulist

        该接口用于获取打卡人员排班信息。

        :param fields: 已声明的关键字参数使用蛇形命名，嵌套字典使用微信协议字段名。
        :type fields: Unpack[GetCheckInScheduleListBody]
        :returns: GetCheckInScheduleListResponse 对象，保留微信返回的业务字段。
        :rtype: GetCheckInScheduleListResponse

        https://developer.work.weixin.qq.com/document/path/93380
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/checkin/getcheckinschedulist",
            json=self._checked_body(GetCheckInScheduleListBody, fields),
            result_processor=response_parser(GetCheckInScheduleListResponse),
        )

    async def get_corp_check_in_option(
        self, **fields: JSONValue
    ) -> GetCorpCheckInOptionResponse:
        """接口英文名：getcorpcheckinoption

        该接口用于获取企业所有打卡规则。

        第三方应用暂不支持此接口。

        :param fields: 按微信字段名传入 JSON 请求体，嵌套对象使用字典。
        :type fields: JSONValue
        :returns: GetCorpCheckInOptionResponse 对象，保留微信返回的业务字段。
        :rtype: GetCorpCheckInOptionResponse

        https://developer.work.weixin.qq.com/document/path/93384
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/checkin/getcorpcheckinoption",
            json=fields,
            unsupported=("third-party",),
            result_processor=response_parser(GetCorpCheckInOptionResponse),
        )

    async def punch_correction(
        self, **fields: Unpack[PunchCorrectionBody]
    ) -> StatusResponse:
        """接口英文名：punch_correction

        该接口用于为打卡人员补卡。

        代开发应用、第三方应用暂不支持此接口。

        :param fields: 已声明的关键字参数使用蛇形命名，嵌套字典使用微信协议字段名。
        :type fields: Unpack[PunchCorrectionBody]
        :returns: StatusResponse 对象，保留微信返回的业务字段。
        :rtype: StatusResponse

        https://developer.work.weixin.qq.com/document/path/95803
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/checkin/punch_correction",
            json=self._checked_body(PunchCorrectionBody, fields),
            unsupported=("customized", "third-party"),
            result_processor=response_parser(StatusResponse),
        )

    async def set_check_in_schedule_list(
        self, **fields: Unpack[SetCheckInScheduleListBody]
    ) -> StatusResponse:
        """接口英文名：setcheckinschedulist

        该接口用于为打卡人员排班。

        :param fields: 已声明的关键字参数使用蛇形命名，嵌套字典使用微信协议字段名。
        :type fields: Unpack[SetCheckInScheduleListBody]
        :returns: StatusResponse 对象，保留微信返回的业务字段。
        :rtype: StatusResponse

        https://developer.work.weixin.qq.com/document/path/93385
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/checkin/setcheckinschedulist",
            json=self._checked_body(SetCheckInScheduleListBody, fields),
            result_processor=response_parser(StatusResponse),
        )

    async def update_check_in_option(
        self, **fields: Unpack[UpdateCheckInOptionBody]
    ) -> StatusResponse:
        """接口英文名：update_checkin_option

        该接口用于修改打卡规则。

        第三方应用暂不支持此接口。

        :param fields: 已声明的关键字参数使用蛇形命名，嵌套字典使用微信协议字段名。
        :type fields: Unpack[UpdateCheckInOptionBody]
        :returns: StatusResponse 对象，保留微信返回的业务字段。
        :rtype: StatusResponse

        https://developer.work.weixin.qq.com/document/path/98041
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/checkin/update_checkin_option",
            json=wire_body(UpdateCheckInOptionBody, fields),
            unsupported=("third-party",),
            result_processor=response_parser(StatusResponse),
        )

    add_checkin_option = add_check_in_option
    add_checkin_record = add_check_in_record
    addcheckinuserface = add_check_in_user_face
    clear_checkin_option_array_field = clear_check_in_option_array_field
    del_checkin_option = del_check_in_option
    getcheckin_daydata = get_check_in_day_data
    getcheckin_monthdata = get_check_in_month_data
    getcheckindata = get_check_in_data
    getcheckinoption = get_check_in_option
    getcheckinschedulist = get_check_in_schedule_list
    getcorpcheckinoption = get_corp_check_in_option
    setcheckinschedulist = set_check_in_schedule_list
    update_checkin_option = update_check_in_option


CheckinAPI = CheckInAPI
