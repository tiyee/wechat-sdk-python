# Generated from src/work/api/school/school.py by tools/generate_aio_api.py.
"""企业微信学校接口."""

from typing_extensions import Unpack

from ....core.models import StatusResponse
from ....core.responses import response_parser
from ..._field_names import wire_body
from ...models.query import CodeParams
from ...models.school.school import (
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
from .. import WorkAPI


class SchoolAPI(WorkAPI):
    """企业微信学校接口."""

    async def get_chat_create_mode(self) -> GetChatCreateModeResponse:
        """接口英文名：get_chat_create_mode.

        该接口用于获取创建方式。

        Returns:
            GetChatCreateModeResponse: 包含 create_mode。

        Notes:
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
        """接口英文名：get_payment_result.

        该接口用于获取学生付款结果。

        Args:
            **fields (Unpack[GetPaymentResultBody]): 必填参数为 payment_id。按 GetPaymentResultBody 的 Python 字段名传参，嵌套字典使用微信协议字段名。

        Returns:
            GetPaymentResultResponse: 包含 project_name、amount、payment_result。

        Notes:
            https://developer.work.weixin.qq.com/document/path/94470
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/school/get_payment_result",
            json=self._checked_body(GetPaymentResultBody, fields),
            result_processor=response_parser(GetPaymentResultResponse),
        )

    async def get_teacher_view_mode(self) -> GetTeacherViewModeResponse:
        """接口英文名：get_teacher_view_mode.

        该接口用于获取「老师可查看班级」的模式。

        Returns:
            GetTeacherViewModeResponse: 包含 view_mode。

        Notes:
            https://developer.work.weixin.qq.com/document/path/92652
        """
        return await self._arequest(
            "GET",
            "/cgi-bin/school/get_teacher_view_mode",
            result_processor=response_parser(GetTeacherViewModeResponse),
        )

    async def get_trade(self, **fields: Unpack[GetTradeBody]) -> GetTradeResponse:
        """接口英文名：get_trade.

        该接口用于获取订单详情。

        Args:
            **fields (Unpack[GetTradeBody]): 必填参数为 payment_id、trade_no。按 GetTradeBody 的 Python 字段名传参，嵌套字典使用微信协议字段名。

        Returns:
            GetTradeResponse: 包含 transaction_id、pay_time。

        Notes:
            https://developer.work.weixin.qq.com/document/path/94471
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/school/get_trade",
            json=self._checked_body(GetTradeBody, fields),
            result_processor=response_parser(GetTradeResponse),
        )

    async def get_user_info(self, *, code: str) -> GetUserInfoResponse:
        """接口英文名：getuserinfo.

        该接口用于获取家校访问用户身份。

        Args:
            code (str): 用户完成网页授权后取得的临时授权码。

        Returns:
            GetUserInfoResponse: 包含 device_id、parent_user_id、student_user_id。

        Notes:
            https://developer.work.weixin.qq.com/document/path/95791
        """
        return await self._arequest(
            "GET",
            "/cgi-bin/school/getuserinfo",
            params=CodeParams(code=code).to_payload(),
            allow_retry=False,
            result_processor=response_parser(GetUserInfoResponse),
        )

    async def set_arch_sync_mode(
        self, **fields: Unpack[SetArchSyncModeBody]
    ) -> StatusResponse:
        """接口英文名：set_arch_sync_mode.

        该接口用于设置家校通讯录自动同步模式。

        Args:
            **fields (Unpack[SetArchSyncModeBody]): 必填参数为 arch_sync_mode。按 SetArchSyncModeBody 的 Python 字段名传参，嵌套字典使用微信协议字段名。

        Returns:
            StatusResponse: 微信返回的操作状态，包含错误码和状态说明。

        Notes:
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
        """接口英文名：set_chat_create_mode.

        该接口用于设置创建方式。

        Args:
            **fields (Unpack[SetChatCreateModeBody]): 必填参数为 create_mode。按 SetChatCreateModeBody 的 Python 字段名传参，嵌套字典使用微信协议字段名。

        Returns:
            StatusResponse: 微信返回的操作状态，包含错误码和状态说明。

        Notes:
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
        """接口英文名：set_parent_visible_agent.

        该接口用于设置家长可使用的应用。

        Args:
            **fields (Unpack[SetParentVisibleAgentBody]): 必填参数为 agent_ids、parent_visible。按 SetParentVisibleAgentBody 的 Python 字段名传参，嵌套字典使用微信协议字段名。

        Returns:
            SetParentVisibleAgentResponse: 包含 invalid_agent_ids。

        Notes:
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
        """接口英文名：set_teacher_view_mode.

        该接口用于设置「老师可查看班级」的模式。

        Args:
            **fields (Unpack[SetTeacherViewModeBody]): 必填参数为 view_mode。按 SetTeacherViewModeBody 的 Python 字段名传参，嵌套字典使用微信协议字段名。

        Returns:
            StatusResponse: 微信返回的操作状态，包含错误码和状态说明。

        Notes:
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
        """接口英文名：set_upgrade_info.

        该接口用于修改自动升年级的配置。

        Args:
            **fields (Unpack[SetUpgradeInfoBody]): 按 SetUpgradeInfoBody 的 Python 字段名传参，嵌套字典使用微信协议字段名。

        Returns:
            SetUpgradeInfoResponse: 包含 next_upgrade_time。

        Notes:
            https://developer.work.weixin.qq.com/document/path/92949
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/school/set_upgrade_info",
            json=wire_body(SetUpgradeInfoBody, fields),
            result_processor=response_parser(SetUpgradeInfoResponse),
        )

    getuserinfo = get_user_info
