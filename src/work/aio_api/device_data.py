# Generated from src/work/api/device_data.py by tools/generate_aio_api.py.
from typing_extensions import Unpack

from wechat_sdk.core.models import StatusResponse
from wechat_sdk.core.responses import response_parser
from wechat_sdk.work._field_names import wire_body
from wechat_sdk.work.aio_api import WorkAPI
from wechat_sdk.work.models.device_data import (
    AddAccessControlRuleBody,
    AddAccessControlRuleResponse,
    DelAccessControlRuleBody,
    GetAccessControlDataBody,
    GetAccessControlDataResponse,
    GetAccessControlRuleBody,
    GetAccessControlRuleResponse,
    GetAuthInfoBody,
    GetAuthInfoResponse,
    GetCheckInDataBody,
    GetCheckInDataResponse,
    GetTemperatureDataBody,
    GetTemperatureDataResponse,
    ModAccessControlRuleBody,
    ModAccessControlRuleResponse,
)


class DeviceDataAPI(WorkAPI):
    async def add_access_control_rule(
        self, **fields: Unpack[AddAccessControlRuleBody]
    ) -> AddAccessControlRuleResponse:
        """接口英文名：add_accesscontrol_rule

        该接口用于写入门禁通行规则。

        :param fields: 已声明的关键字参数使用蛇形命名，嵌套字典使用微信协议字段名。
        :type fields: Unpack[AddAccessControlRuleBody]
        :returns: AddAccessControlRuleResponse 对象，保留微信返回的业务字段。
        :rtype: AddAccessControlRuleResponse

        https://developer.work.weixin.qq.com/document/path/96031
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/devicedata/add_accesscontrol_rule",
            json=self._checked_body(AddAccessControlRuleBody, fields),
            result_processor=response_parser(AddAccessControlRuleResponse),
        )

    async def del_access_control_rule(
        self, **fields: Unpack[DelAccessControlRuleBody]
    ) -> StatusResponse:
        """接口英文名：del_accesscontrol_rule

        该接口用于删除门禁通行规则。

        :param fields: 已声明的关键字参数使用蛇形命名，嵌套字典使用微信协议字段名。
        :type fields: Unpack[DelAccessControlRuleBody]
        :returns: StatusResponse 对象，保留微信返回的业务字段。
        :rtype: StatusResponse

        https://developer.work.weixin.qq.com/document/path/96227
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/devicedata/del_accesscontrol_rule",
            json=self._checked_body(DelAccessControlRuleBody, fields),
            result_processor=response_parser(StatusResponse),
        )

    async def get_access_control_data(
        self, **fields: Unpack[GetAccessControlDataBody]
    ) -> GetAccessControlDataResponse:
        """接口英文名：get_accesscontrol_data

        该接口用于获取门禁通行原始数据。

        :param fields: 已声明的关键字参数使用蛇形命名，嵌套字典使用微信协议字段名。
        :type fields: Unpack[GetAccessControlDataBody]
        :returns: GetAccessControlDataResponse 对象，保留微信返回的业务字段。
        :rtype: GetAccessControlDataResponse

        https://developer.work.weixin.qq.com/document/path/96029
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/devicedata/get_accesscontrol_data",
            json=self._checked_body(GetAccessControlDataBody, fields),
            result_processor=response_parser(GetAccessControlDataResponse),
        )

    async def get_access_control_rule(
        self, **fields: Unpack[GetAccessControlRuleBody]
    ) -> GetAccessControlRuleResponse:
        """接口英文名：get_accesscontrol_rule

        该接口用于读取门禁通行规则。

        :param fields: 已声明的关键字参数使用蛇形命名，嵌套字典使用微信协议字段名。
        :type fields: Unpack[GetAccessControlRuleBody]
        :returns: GetAccessControlRuleResponse 对象，保留微信返回的业务字段。
        :rtype: GetAccessControlRuleResponse

        https://developer.work.weixin.qq.com/document/path/96030
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/devicedata/get_accesscontrol_rule",
            json=self._checked_body(GetAccessControlRuleBody, fields),
            result_processor=response_parser(GetAccessControlRuleResponse),
        )

    async def get_auth_info(
        self, **fields: Unpack[GetAuthInfoBody]
    ) -> GetAuthInfoResponse:
        """接口英文名：get_auth_info

        该接口用于获取硬件授权结果。

        :param fields: 已声明的关键字参数使用蛇形命名，嵌套字典使用微信协议字段名。
        :type fields: Unpack[GetAuthInfoBody]
        :returns: GetAuthInfoResponse 对象，保留微信返回的业务字段。
        :rtype: GetAuthInfoResponse

        https://developer.work.weixin.qq.com/document/path/96097
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/devicedata/get_auth_info",
            json=wire_body(GetAuthInfoBody, fields),
            result_processor=response_parser(GetAuthInfoResponse),
        )

    async def get_check_in_data(
        self, **fields: Unpack[GetCheckInDataBody]
    ) -> GetCheckInDataResponse:
        """接口英文名：get_checkin_data

        该接口用于获取考勤打卡原始数据。

        :param fields: 已声明的关键字参数使用蛇形命名，嵌套字典使用微信协议字段名。
        :type fields: Unpack[GetCheckInDataBody]
        :returns: GetCheckInDataResponse 对象，保留微信返回的业务字段。
        :rtype: GetCheckInDataResponse

        https://developer.work.weixin.qq.com/document/path/96027
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/devicedata/get_checkin_data",
            json=self._checked_body(GetCheckInDataBody, fields),
            result_processor=response_parser(GetCheckInDataResponse),
        )

    async def get_temperature_data(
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
        return await self._arequest(
            "POST",
            "/cgi-bin/devicedata/get_temperature_data",
            json=self._checked_body(GetTemperatureDataBody, fields),
            result_processor=response_parser(GetTemperatureDataResponse),
        )

    async def mod_access_control_rule(
        self, **fields: Unpack[ModAccessControlRuleBody]
    ) -> ModAccessControlRuleResponse:
        """接口英文名：mod_accesscontrol_rule

        该接口用于修改门禁通行规则。

        :param fields: 已声明的关键字参数使用蛇形命名，嵌套字典使用微信协议字段名。
        :type fields: Unpack[ModAccessControlRuleBody]
        :returns: ModAccessControlRuleResponse 对象，保留微信返回的业务字段。
        :rtype: ModAccessControlRuleResponse

        https://developer.work.weixin.qq.com/document/path/96221
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/devicedata/mod_accesscontrol_rule",
            json=self._checked_body(ModAccessControlRuleBody, fields),
            result_processor=response_parser(ModAccessControlRuleResponse),
        )

    add_accesscontrol_rule = add_access_control_rule
    del_accesscontrol_rule = del_access_control_rule
    get_accesscontrol_data = get_access_control_data
    get_accesscontrol_rule = get_access_control_rule
    get_checkin_data = get_check_in_data
    mod_accesscontrol_rule = mod_access_control_rule


DevicedataAPI = DeviceDataAPI
