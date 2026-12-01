from typing_extensions import Unpack

from wechat_sdk.core.models import JSONValue, StatusResponse
from wechat_sdk.core.responses import response_parser
from wechat_sdk.work._field_names import wire_body
from wechat_sdk.work.api import WorkAPI
from wechat_sdk.work.models.checkin import (
    AddCheckinOptionBody,
    AddCheckinRecordBody,
    AddcheckinuserfaceBody,
    ClearCheckinOptionArrayFieldBody,
    DelCheckinOptionBody,
    GetcheckindataBody,
    GetcheckindataResponse,
    GetcheckinDaydataBody,
    GetcheckinDaydataResponse,
    GetcheckinMonthdataBody,
    GetcheckinMonthdataResponse,
    GetcheckinoptionBody,
    GetcheckinoptionResponse,
    GetcheckinschedulistBody,
    GetcheckinschedulistResponse,
    GetcorpcheckinoptionResponse,
    PunchCorrectionBody,
    SetcheckinschedulistBody,
    UpdateCheckinOptionBody,
)


class CheckinAPI(WorkAPI):
    def add_check_in_option(
        self, **fields: Unpack[AddCheckinOptionBody]
    ) -> StatusResponse:
        """接口英文名：add_checkin_option

        该接口用于创建打卡规则。

        第三方应用暂不支持此接口。

        :param fields: 已声明的关键字参数使用蛇形命名，嵌套字典使用微信协议字段名。
        :type fields: Unpack[AddCheckinOptionBody]
        :returns: StatusResponse 对象，保留微信返回的业务字段。
        :rtype: StatusResponse

        https://developer.work.weixin.qq.com/document/path/98041
        """
        return self._request(
            "POST",
            "/cgi-bin/checkin/add_checkin_option",
            json=wire_body(AddCheckinOptionBody, fields),
            unsupported=("third-party",),
            result_processor=response_parser(StatusResponse),
        )

    def add_check_in_record(
        self, **fields: Unpack[AddCheckinRecordBody]
    ) -> StatusResponse:
        """接口英文名：add_checkin_record

        该接口用于添加打卡记录。

        代开发应用、第三方应用暂不支持此接口。

        :param fields: 已声明的关键字参数使用蛇形命名，嵌套字典使用微信协议字段名。
        :type fields: Unpack[AddCheckinRecordBody]
        :returns: StatusResponse 对象，保留微信返回的业务字段。
        :rtype: StatusResponse

        https://developer.work.weixin.qq.com/document/path/99647
        """
        return self._request(
            "POST",
            "/cgi-bin/checkin/add_checkin_record",
            json=self._checked_body(AddCheckinRecordBody, fields),
            unsupported=("customized", "third-party"),
            result_processor=response_parser(StatusResponse),
        )

    def add_check_in_user_face(
        self, **fields: Unpack[AddcheckinuserfaceBody]
    ) -> StatusResponse:
        """接口英文名：addcheckinuserface

        该接口用于录入打卡人员人脸信息。

        代开发应用、第三方应用暂不支持此接口。

        :param fields: 已声明的关键字参数使用蛇形命名，嵌套字典使用微信协议字段名。
        :type fields: Unpack[AddcheckinuserfaceBody]
        :returns: StatusResponse 对象，保留微信返回的业务字段。
        :rtype: StatusResponse

        https://developer.work.weixin.qq.com/document/path/93378
        """
        return self._request(
            "POST",
            "/cgi-bin/checkin/addcheckinuserface",
            json=wire_body(AddcheckinuserfaceBody, fields),
            unsupported=("customized", "third-party"),
            result_processor=response_parser(StatusResponse),
        )

    def clear_check_in_option_array_field(
        self, **fields: Unpack[ClearCheckinOptionArrayFieldBody]
    ) -> StatusResponse:
        """接口英文名：clear_checkin_option_array_field

        该接口用于清空打卡规则数组元素。

        第三方应用暂不支持此接口。

        :param fields: 已声明的关键字参数使用蛇形命名，嵌套字典使用微信协议字段名。
        :type fields: Unpack[ClearCheckinOptionArrayFieldBody]
        :returns: StatusResponse 对象，保留微信返回的业务字段。
        :rtype: StatusResponse

        https://developer.work.weixin.qq.com/document/path/98041
        """
        return self._request(
            "POST",
            "/cgi-bin/checkin/clear_checkin_option_array_field",
            json=self._checked_body(ClearCheckinOptionArrayFieldBody, fields),
            unsupported=("third-party",),
            result_processor=response_parser(StatusResponse),
        )

    def del_check_in_option(
        self, **fields: Unpack[DelCheckinOptionBody]
    ) -> StatusResponse:
        """接口英文名：del_checkin_option

        该接口用于删除打卡规则。

        第三方应用暂不支持此接口。

        :param fields: 已声明的关键字参数使用蛇形命名，嵌套字典使用微信协议字段名。
        :type fields: Unpack[DelCheckinOptionBody]
        :returns: StatusResponse 对象，保留微信返回的业务字段。
        :rtype: StatusResponse

        https://developer.work.weixin.qq.com/document/path/98041
        """
        return self._request(
            "POST",
            "/cgi-bin/checkin/del_checkin_option",
            json=self._checked_body(DelCheckinOptionBody, fields),
            unsupported=("third-party",),
            result_processor=response_parser(StatusResponse),
        )

    def get_check_in_day_data(
        self, **fields: Unpack[GetcheckinDaydataBody]
    ) -> GetcheckinDaydataResponse:
        """接口英文名：getcheckin_daydata

        该接口用于获取打卡日报数据。

        :param fields: 已声明的关键字参数使用蛇形命名，嵌套字典使用微信协议字段名。
        :type fields: Unpack[GetcheckinDaydataBody]
        :returns: GetcheckinDaydataResponse 对象，保留微信返回的业务字段。
        :rtype: GetcheckinDaydataResponse

        https://developer.work.weixin.qq.com/document/path/93374
        """
        return self._request(
            "POST",
            "/cgi-bin/checkin/getcheckin_daydata",
            json=self._checked_body(GetcheckinDaydataBody, fields),
            result_processor=response_parser(GetcheckinDaydataResponse),
        )

    def get_check_in_month_data(
        self, **fields: Unpack[GetcheckinMonthdataBody]
    ) -> GetcheckinMonthdataResponse:
        """接口英文名：getcheckin_monthdata

        该接口用于获取打卡月报数据。

        :param fields: 已声明的关键字参数使用蛇形命名，嵌套字典使用微信协议字段名。
        :type fields: Unpack[GetcheckinMonthdataBody]
        :returns: GetcheckinMonthdataResponse 对象，保留微信返回的业务字段。
        :rtype: GetcheckinMonthdataResponse

        https://developer.work.weixin.qq.com/document/path/93387
        """
        return self._request(
            "POST",
            "/cgi-bin/checkin/getcheckin_monthdata",
            json=self._checked_body(GetcheckinMonthdataBody, fields),
            result_processor=response_parser(GetcheckinMonthdataResponse),
        )

    def get_check_in_data(
        self, **fields: Unpack[GetcheckindataBody]
    ) -> GetcheckindataResponse:
        """接口英文名：getcheckindata

        该接口用于获取打卡记录数据。

        :param fields: 已声明的关键字参数使用蛇形命名，嵌套字典使用微信协议字段名。
        :type fields: Unpack[GetcheckindataBody]
        :returns: GetcheckindataResponse 对象，保留微信返回的业务字段。
        :rtype: GetcheckindataResponse

        https://developer.work.weixin.qq.com/document/path/90262
        """
        return self._request(
            "POST",
            "/cgi-bin/checkin/getcheckindata",
            json=self._checked_body(GetcheckindataBody, fields),
            result_processor=response_parser(GetcheckindataResponse),
        )

    def get_check_in_option(
        self, **fields: Unpack[GetcheckinoptionBody]
    ) -> GetcheckinoptionResponse:
        """接口英文名：getcheckinoption

        该接口用于获取员工打卡规则。

        :param fields: 已声明的关键字参数使用蛇形命名，嵌套字典使用微信协议字段名。
        :type fields: Unpack[GetcheckinoptionBody]
        :returns: GetcheckinoptionResponse 对象，保留微信返回的业务字段。
        :rtype: GetcheckinoptionResponse

        https://developer.work.weixin.qq.com/document/path/90263
        """
        return self._request(
            "POST",
            "/cgi-bin/checkin/getcheckinoption",
            json=self._checked_body(GetcheckinoptionBody, fields),
            result_processor=response_parser(GetcheckinoptionResponse),
        )

    def get_check_in_schedule_list(
        self, **fields: Unpack[GetcheckinschedulistBody]
    ) -> GetcheckinschedulistResponse:
        """接口英文名：getcheckinschedulist

        该接口用于获取打卡人员排班信息。

        :param fields: 已声明的关键字参数使用蛇形命名，嵌套字典使用微信协议字段名。
        :type fields: Unpack[GetcheckinschedulistBody]
        :returns: GetcheckinschedulistResponse 对象，保留微信返回的业务字段。
        :rtype: GetcheckinschedulistResponse

        https://developer.work.weixin.qq.com/document/path/93380
        """
        return self._request(
            "POST",
            "/cgi-bin/checkin/getcheckinschedulist",
            json=self._checked_body(GetcheckinschedulistBody, fields),
            result_processor=response_parser(GetcheckinschedulistResponse),
        )

    def get_corp_check_in_option(
        self, **fields: JSONValue
    ) -> GetcorpcheckinoptionResponse:
        """接口英文名：getcorpcheckinoption

        该接口用于获取企业所有打卡规则。

        第三方应用暂不支持此接口。

        :param fields: 按微信字段名传入 JSON 请求体，嵌套对象使用字典。
        :type fields: JSONValue
        :returns: GetcorpcheckinoptionResponse 对象，保留微信返回的业务字段。
        :rtype: GetcorpcheckinoptionResponse

        https://developer.work.weixin.qq.com/document/path/93384
        """
        return self._request(
            "POST",
            "/cgi-bin/checkin/getcorpcheckinoption",
            json=fields,
            unsupported=("third-party",),
            result_processor=response_parser(GetcorpcheckinoptionResponse),
        )

    def punch_correction(self, **fields: Unpack[PunchCorrectionBody]) -> StatusResponse:
        """接口英文名：punch_correction

        该接口用于为打卡人员补卡。

        代开发应用、第三方应用暂不支持此接口。

        :param fields: 已声明的关键字参数使用蛇形命名，嵌套字典使用微信协议字段名。
        :type fields: Unpack[PunchCorrectionBody]
        :returns: StatusResponse 对象，保留微信返回的业务字段。
        :rtype: StatusResponse

        https://developer.work.weixin.qq.com/document/path/95803
        """
        return self._request(
            "POST",
            "/cgi-bin/checkin/punch_correction",
            json=self._checked_body(PunchCorrectionBody, fields),
            unsupported=("customized", "third-party"),
            result_processor=response_parser(StatusResponse),
        )

    def set_check_in_schedule_list(
        self, **fields: Unpack[SetcheckinschedulistBody]
    ) -> StatusResponse:
        """接口英文名：setcheckinschedulist

        该接口用于为打卡人员排班。

        :param fields: 已声明的关键字参数使用蛇形命名，嵌套字典使用微信协议字段名。
        :type fields: Unpack[SetcheckinschedulistBody]
        :returns: StatusResponse 对象，保留微信返回的业务字段。
        :rtype: StatusResponse

        https://developer.work.weixin.qq.com/document/path/93385
        """
        return self._request(
            "POST",
            "/cgi-bin/checkin/setcheckinschedulist",
            json=self._checked_body(SetcheckinschedulistBody, fields),
            result_processor=response_parser(StatusResponse),
        )

    def update_check_in_option(
        self, **fields: Unpack[UpdateCheckinOptionBody]
    ) -> StatusResponse:
        """接口英文名：update_checkin_option

        该接口用于修改打卡规则。

        第三方应用暂不支持此接口。

        :param fields: 已声明的关键字参数使用蛇形命名，嵌套字典使用微信协议字段名。
        :type fields: Unpack[UpdateCheckinOptionBody]
        :returns: StatusResponse 对象，保留微信返回的业务字段。
        :rtype: StatusResponse

        https://developer.work.weixin.qq.com/document/path/98041
        """
        return self._request(
            "POST",
            "/cgi-bin/checkin/update_checkin_option",
            json=wire_body(UpdateCheckinOptionBody, fields),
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
