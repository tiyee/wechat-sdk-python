# Generated from src/work/api/school/school.py by tools/generate_aio_api.py.
from typing_extensions import Unpack

from wechat_sdk.core.models import StatusResponse
from wechat_sdk.core.responses import response_parser
from wechat_sdk.work._field_names import wire_body
from wechat_sdk.work.aio_api import WorkAPI
from wechat_sdk.work.aio_api.school.agent import AgentAPI
from wechat_sdk.work.aio_api.school.department import DepartmentAPI
from wechat_sdk.work.aio_api.school.living import LivingAPI
from wechat_sdk.work.aio_api.school.user import UserAPI
from wechat_sdk.work.models.school.school import (
    GetChatCreateModeResponse,
    GetPaymentResultBody,
    GetPaymentResultResponse,
    GetTeacherViewModeResponse,
    GetTradeBody,
    GetTradeResponse,
    GetUserInfoResponse,
    SetArchSyncModeBody,
    SetChatCreateModeBody,
    SetParentVisibleAgentBody,
    SetParentVisibleAgentResponse,
    SetTeacherViewModeBody,
    SetUpgradeInfoBody,
    SetUpgradeInfoResponse,
)


class SchoolAPI(WorkAPI):
    def __init__(self, client):
        super().__init__(client)
        self.agent = AgentAPI(client)
        self.department = DepartmentAPI(client)
        self.living = LivingAPI(client)
        self.user = UserAPI(client)

    async def get_chat_create_mode(self) -> GetChatCreateModeResponse:
        """接口英文名：get_chat_create_mode

        该接口用于获取创建方式。

        :returns: GetChatCreateModeResponse 对象，保留微信返回的业务字段。
        :rtype: GetChatCreateModeResponse

        https://developer.work.weixin.qq.com/document/path/92430
        """
        return await self._arequest(
            "GET",
            "/cgi-bin/school/get_chat_create_mode",
            result_processor=response_parser(GetChatCreateModeResponse),
        )

    async def get_payment_result(
        self, **fields: Unpack[GetPaymentResultBody]
    ) -> GetPaymentResultResponse:
        """接口英文名：get_payment_result

        该接口用于获取学生付款结果。

        :param fields: 已声明的关键字参数使用蛇形命名，嵌套字典使用微信协议字段名。
        :type fields: Unpack[GetPaymentResultBody]
        :returns: GetPaymentResultResponse 对象，保留微信返回的业务字段。
        :rtype: GetPaymentResultResponse

        https://developer.work.weixin.qq.com/document/path/94470
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/school/get_payment_result",
            json=self._checked_body(GetPaymentResultBody, fields),
            result_processor=response_parser(GetPaymentResultResponse),
        )

    async def get_teacher_view_mode(self) -> GetTeacherViewModeResponse:
        """接口英文名：get_teacher_view_mode

        该接口用于获取「老师可查看班级」的模式。

        :returns: GetTeacherViewModeResponse 对象，保留微信返回的业务字段。
        :rtype: GetTeacherViewModeResponse

        https://developer.work.weixin.qq.com/document/path/92652
        """
        return await self._arequest(
            "GET",
            "/cgi-bin/school/get_teacher_view_mode",
            result_processor=response_parser(GetTeacherViewModeResponse),
        )

    async def get_trade(self, **fields: Unpack[GetTradeBody]) -> GetTradeResponse:
        """接口英文名：get_trade

        该接口用于获取订单详情。

        :param fields: 已声明的关键字参数使用蛇形命名，嵌套字典使用微信协议字段名。
        :type fields: Unpack[GetTradeBody]
        :returns: GetTradeResponse 对象，保留微信返回的业务字段。
        :rtype: GetTradeResponse

        https://developer.work.weixin.qq.com/document/path/94471
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/school/get_trade",
            json=self._checked_body(GetTradeBody, fields),
            result_processor=response_parser(GetTradeResponse),
        )

    async def get_user_info(self, *, code: str) -> GetUserInfoResponse:
        """接口英文名：getuserinfo

        该接口用于获取家校访问用户身份。

        :type code: str
        :returns: GetUserInfoResponse 对象，保留微信返回的业务字段。
        :rtype: GetUserInfoResponse

        https://developer.work.weixin.qq.com/document/path/95791
        """
        return await self._arequest(
            "GET",
            "/cgi-bin/school/getuserinfo",
            params={"code": code},
            allow_retry=False,
            result_processor=response_parser(GetUserInfoResponse),
        )

    async def set_arch_sync_mode(
        self, **fields: Unpack[SetArchSyncModeBody]
    ) -> StatusResponse:
        """接口英文名：set_arch_sync_mode

        该接口用于设置家校通讯录自动同步模式。

        :param fields: 已声明的关键字参数使用蛇形命名，嵌套字典使用微信协议字段名。
        :type fields: Unpack[SetArchSyncModeBody]
        :returns: StatusResponse 对象，保留微信返回的业务字段。
        :rtype: StatusResponse

        https://developer.work.weixin.qq.com/document/path/92345
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/school/set_arch_sync_mode",
            json=self._checked_body(SetArchSyncModeBody, fields),
            result_processor=response_parser(StatusResponse),
        )

    async def set_chat_create_mode(
        self, **fields: Unpack[SetChatCreateModeBody]
    ) -> StatusResponse:
        """接口英文名：set_chat_create_mode

        该接口用于设置创建方式。

        :param fields: 已声明的关键字参数使用蛇形命名，嵌套字典使用微信协议字段名。
        :type fields: Unpack[SetChatCreateModeBody]
        :returns: StatusResponse 对象，保留微信返回的业务字段。
        :rtype: StatusResponse

        https://developer.work.weixin.qq.com/document/path/92430
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/school/set_chat_create_mode",
            json=self._checked_body(SetChatCreateModeBody, fields),
            result_processor=response_parser(StatusResponse),
        )

    async def set_parent_visible_agent(
        self, **fields: Unpack[SetParentVisibleAgentBody]
    ) -> SetParentVisibleAgentResponse:
        """接口英文名：set_parent_visible_agent

        该接口用于设置家长可使用的应用。

        :param fields: 已声明的关键字参数使用蛇形命名，嵌套字典使用微信协议字段名。
        :type fields: Unpack[SetParentVisibleAgentBody]
        :returns: SetParentVisibleAgentResponse 对象，保留微信返回的业务字段。
        :rtype: SetParentVisibleAgentResponse

        https://developer.work.weixin.qq.com/document/path/92822
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/school/set_parent_visible_agent",
            json=self._checked_body(SetParentVisibleAgentBody, fields),
            result_processor=response_parser(SetParentVisibleAgentResponse),
        )

    async def set_teacher_view_mode(
        self, **fields: Unpack[SetTeacherViewModeBody]
    ) -> StatusResponse:
        """接口英文名：set_teacher_view_mode

        该接口用于设置「老师可查看班级」的模式。

        :param fields: 已声明的关键字参数使用蛇形命名，嵌套字典使用微信协议字段名。
        :type fields: Unpack[SetTeacherViewModeBody]
        :returns: StatusResponse 对象，保留微信返回的业务字段。
        :rtype: StatusResponse

        https://developer.work.weixin.qq.com/document/path/92652
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/school/set_teacher_view_mode",
            json=self._checked_body(SetTeacherViewModeBody, fields),
            result_processor=response_parser(StatusResponse),
        )

    async def set_upgrade_info(
        self, **fields: Unpack[SetUpgradeInfoBody]
    ) -> SetUpgradeInfoResponse:
        """接口英文名：set_upgrade_info

        该接口用于修改自动升年级的配置。

        :param fields: 已声明的关键字参数使用蛇形命名，嵌套字典使用微信协议字段名。
        :type fields: Unpack[SetUpgradeInfoBody]
        :returns: SetUpgradeInfoResponse 对象，保留微信返回的业务字段。
        :rtype: SetUpgradeInfoResponse

        https://developer.work.weixin.qq.com/document/path/92949
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/school/set_upgrade_info",
            json=wire_body(SetUpgradeInfoBody, fields),
            result_processor=response_parser(SetUpgradeInfoResponse),
        )

    getuserinfo = get_user_info
