# Generated from src/work/api/device_data.py by tools/generate_aio_api.py.
"""企业微信设备数据接口."""

from typing_extensions import Unpack

from ...core.models import StatusResponse
from ...core.responses import response_parser
from .._field_names import wire_body
from ..models.device_data import (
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
from . import WorkAPI


class DeviceDataAPI(WorkAPI):
    """企业微信设备数据接口."""

    async def add_access_control_rule(
        self, **fields: Unpack[AddAccessControlRuleBody]
    ) -> AddAccessControlRuleResponse:
        """接口英文名：add_accesscontrol_rule.

        该接口用于写入门禁通行规则。

        Args:
            **fields (Unpack[AddAccessControlRuleBody]): 必填参数为 device_sn_list、rule_name。按 AddAccessControlRuleBody 的 Python 字段名传参，嵌套字典使用微信协议字段名。

        Returns:
            AddAccessControlRuleResponse: 包含 rule_id、invalid_list。

        Notes:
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
        """接口英文名：del_accesscontrol_rule.

        该接口用于删除门禁通行规则。

        Args:
            **fields (Unpack[DelAccessControlRuleBody]): 必填参数为 rule_id。按 DelAccessControlRuleBody 的 Python 字段名传参，嵌套字典使用微信协议字段名。

        Returns:
            StatusResponse: 微信返回的操作状态，包含错误码和状态说明。

        Notes:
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
        """接口英文名：get_accesscontrol_data.

        该接口用于获取门禁通行原始数据。

        Args:
            **fields (Unpack[GetAccessControlDataBody]): 必填参数为 user_type、begin_time、end_time、data_filter_type。按 GetAccessControlDataBody 的 Python 字段名传参，嵌套字典使用微信协议字段名。

        Returns:
            GetAccessControlDataResponse: 包含 access_control_data、next_cursor。

        Notes:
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
        """接口英文名：get_accesscontrol_rule.

        该接口用于读取门禁通行规则。

        Args:
            **fields (Unpack[GetAccessControlRuleBody]): 必填参数为 device_sn。按 GetAccessControlRuleBody 的 Python 字段名传参，嵌套字典使用微信协议字段名。

        Returns:
            GetAccessControlRuleResponse: 包含 pass_rule、remote_pass_rule。

        Notes:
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
        """接口英文名：get_auth_info.

        该接口用于获取硬件授权结果。

        Args:
            **fields (Unpack[GetAuthInfoBody]): 按 GetAuthInfoBody 的 Python 字段名传参，嵌套字典使用微信协议字段名。

        Returns:
            GetAuthInfoResponse: 包含 device_list。

        Notes:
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
        """接口英文名：get_checkin_data.

        该接口用于获取考勤打卡原始数据。

        Args:
            **fields (Unpack[GetCheckInDataBody]): 必填参数为 user_type、begin_time、end_time、data_filter_type。按 GetCheckInDataBody 的 Python 字段名传参，嵌套字典使用微信协议字段名。

        Returns:
            GetCheckInDataResponse: 包含 check_in_data、next_cursor。

        Notes:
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
        """接口英文名：get_temperature_data.

        该接口用于获取温度检测原始数据。

        Args:
            **fields (Unpack[GetTemperatureDataBody]): 必填参数为 user_type、begin_time、end_time、data_filter_type。按 GetTemperatureDataBody 的 Python 字段名传参，嵌套字典使用微信协议字段名。

        Returns:
            GetTemperatureDataResponse: 包含 temperature_data、next_cursor。

        Notes:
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
        """接口英文名：mod_accesscontrol_rule.

        该接口用于修改门禁通行规则。

        Args:
            **fields (Unpack[ModAccessControlRuleBody]): 必填参数为 rule_id、device_sn_list、rule_name。按 ModAccessControlRuleBody 的 Python 字段名传参，嵌套字典使用微信协议字段名。

        Returns:
            ModAccessControlRuleResponse: 包含 invalid_list。

        Notes:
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
