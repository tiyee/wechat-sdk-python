from typing_extensions import Unpack

from wechat_sdk.core.models import StatusResponse
from wechat_sdk.core.responses import response_parser
from wechat_sdk.work._field_names import wire_body
from wechat_sdk.work.api import WorkAPI
from wechat_sdk.work.models.devicedata import (
    AddAccesscontrolRuleBody,
    AddAccesscontrolRuleResponse,
    DelAccesscontrolRuleBody,
    GetAccesscontrolDataBody,
    GetAccesscontrolDataResponse,
    GetAccesscontrolRuleBody,
    GetAccesscontrolRuleResponse,
    GetAuthInfoBody,
    GetAuthInfoResponse,
    GetCheckinDataBody,
    GetCheckinDataResponse,
    GetTemperatureDataBody,
    GetTemperatureDataResponse,
    ModAccesscontrolRuleBody,
    ModAccesscontrolRuleResponse,
)


class DevicedataAPI(WorkAPI):
    def add_access_control_rule(
        self, **fields: Unpack[AddAccesscontrolRuleBody]
    ) -> AddAccesscontrolRuleResponse:
        """接口英文名：add_accesscontrol_rule

        该接口用于写入门禁通行规则。

        :param fields: 已声明的关键字参数使用蛇形命名，嵌套字典使用微信协议字段名。
        :type fields: Unpack[AddAccesscontrolRuleBody]
        :returns: AddAccesscontrolRuleResponse 对象，保留微信返回的业务字段。
        :rtype: AddAccesscontrolRuleResponse

        https://developer.work.weixin.qq.com/document/path/96031
        """
        return self._request(
            "POST",
            "/cgi-bin/devicedata/add_accesscontrol_rule",
            json=self._checked_body(AddAccesscontrolRuleBody, fields),
            result_processor=response_parser(AddAccesscontrolRuleResponse),
        )

    def del_access_control_rule(
        self, **fields: Unpack[DelAccesscontrolRuleBody]
    ) -> StatusResponse:
        """接口英文名：del_accesscontrol_rule

        该接口用于删除门禁通行规则。

        :param fields: 已声明的关键字参数使用蛇形命名，嵌套字典使用微信协议字段名。
        :type fields: Unpack[DelAccesscontrolRuleBody]
        :returns: StatusResponse 对象，保留微信返回的业务字段。
        :rtype: StatusResponse

        https://developer.work.weixin.qq.com/document/path/96227
        """
        return self._request(
            "POST",
            "/cgi-bin/devicedata/del_accesscontrol_rule",
            json=self._checked_body(DelAccesscontrolRuleBody, fields),
            result_processor=response_parser(StatusResponse),
        )

    def get_access_control_data(
        self, **fields: Unpack[GetAccesscontrolDataBody]
    ) -> GetAccesscontrolDataResponse:
        """接口英文名：get_accesscontrol_data

        该接口用于获取门禁通行原始数据。

        :param fields: 已声明的关键字参数使用蛇形命名，嵌套字典使用微信协议字段名。
        :type fields: Unpack[GetAccesscontrolDataBody]
        :returns: GetAccesscontrolDataResponse 对象，保留微信返回的业务字段。
        :rtype: GetAccesscontrolDataResponse

        https://developer.work.weixin.qq.com/document/path/96029
        """
        return self._request(
            "POST",
            "/cgi-bin/devicedata/get_accesscontrol_data",
            json=self._checked_body(GetAccesscontrolDataBody, fields),
            result_processor=response_parser(GetAccesscontrolDataResponse),
        )

    def get_access_control_rule(
        self, **fields: Unpack[GetAccesscontrolRuleBody]
    ) -> GetAccesscontrolRuleResponse:
        """接口英文名：get_accesscontrol_rule

        该接口用于读取门禁通行规则。

        :param fields: 已声明的关键字参数使用蛇形命名，嵌套字典使用微信协议字段名。
        :type fields: Unpack[GetAccesscontrolRuleBody]
        :returns: GetAccesscontrolRuleResponse 对象，保留微信返回的业务字段。
        :rtype: GetAccesscontrolRuleResponse

        https://developer.work.weixin.qq.com/document/path/96030
        """
        return self._request(
            "POST",
            "/cgi-bin/devicedata/get_accesscontrol_rule",
            json=self._checked_body(GetAccesscontrolRuleBody, fields),
            result_processor=response_parser(GetAccesscontrolRuleResponse),
        )

    def get_auth_info(self, **fields: Unpack[GetAuthInfoBody]) -> GetAuthInfoResponse:
        """接口英文名：get_auth_info

        该接口用于获取硬件授权结果。

        :param fields: 已声明的关键字参数使用蛇形命名，嵌套字典使用微信协议字段名。
        :type fields: Unpack[GetAuthInfoBody]
        :returns: GetAuthInfoResponse 对象，保留微信返回的业务字段。
        :rtype: GetAuthInfoResponse

        https://developer.work.weixin.qq.com/document/path/96097
        """
        return self._request(
            "POST",
            "/cgi-bin/devicedata/get_auth_info",
            json=wire_body(GetAuthInfoBody, fields),
            result_processor=response_parser(GetAuthInfoResponse),
        )

    def get_check_in_data(
        self, **fields: Unpack[GetCheckinDataBody]
    ) -> GetCheckinDataResponse:
        """接口英文名：get_checkin_data

        该接口用于获取考勤打卡原始数据。

        :param fields: 已声明的关键字参数使用蛇形命名，嵌套字典使用微信协议字段名。
        :type fields: Unpack[GetCheckinDataBody]
        :returns: GetCheckinDataResponse 对象，保留微信返回的业务字段。
        :rtype: GetCheckinDataResponse

        https://developer.work.weixin.qq.com/document/path/96027
        """
        return self._request(
            "POST",
            "/cgi-bin/devicedata/get_checkin_data",
            json=self._checked_body(GetCheckinDataBody, fields),
            result_processor=response_parser(GetCheckinDataResponse),
        )

    def get_temperature_data(
        self, **fields: Unpack[GetTemperatureDataBody]
    ) -> GetTemperatureDataResponse:
        """接口英文名：get_temperature_data

        该接口用于获取温度检测原始数据。

        :param fields: 已声明的关键字参数使用蛇形命名，嵌套字典使用微信协议字段名。
        :type fields: Unpack[GetTemperatureDataBody]
        :returns: GetTemperatureDataResponse 对象，保留微信返回的业务字段。
        :rtype: GetTemperatureDataResponse

        https://developer.work.weixin.qq.com/document/path/96028
        """
        return self._request(
            "POST",
            "/cgi-bin/devicedata/get_temperature_data",
            json=self._checked_body(GetTemperatureDataBody, fields),
            result_processor=response_parser(GetTemperatureDataResponse),
        )

    def mod_access_control_rule(
        self, **fields: Unpack[ModAccesscontrolRuleBody]
    ) -> ModAccesscontrolRuleResponse:
        """接口英文名：mod_accesscontrol_rule

        该接口用于修改门禁通行规则。

        :param fields: 已声明的关键字参数使用蛇形命名，嵌套字典使用微信协议字段名。
        :type fields: Unpack[ModAccesscontrolRuleBody]
        :returns: ModAccesscontrolRuleResponse 对象，保留微信返回的业务字段。
        :rtype: ModAccesscontrolRuleResponse

        https://developer.work.weixin.qq.com/document/path/96221
        """
        return self._request(
            "POST",
            "/cgi-bin/devicedata/mod_accesscontrol_rule",
            json=self._checked_body(ModAccesscontrolRuleBody, fields),
            result_processor=response_parser(ModAccesscontrolRuleResponse),
        )

    add_accesscontrol_rule = add_access_control_rule
    del_accesscontrol_rule = del_access_control_rule
    get_accesscontrol_data = get_access_control_data
    get_accesscontrol_rule = get_access_control_rule
    get_checkin_data = get_check_in_data
    mod_accesscontrol_rule = mod_access_control_rule
