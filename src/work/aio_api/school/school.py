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

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。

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
            **fields (Unpack[GetPaymentResultBody]): GetPaymentResultBody 定义的关键字参数。
                payment_id: 必填。收款项目id，由jssdk的 或者小程序的返回。

        Returns:
            GetPaymentResultResponse: 包含 project_name、amount、payment_result。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。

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

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。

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
            **fields (Unpack[GetTradeBody]): GetTradeBody 定义的关键字参数。
                payment_id: 必填。发起班级收款时返回的收款项目 ID。
                trade_no: 必填。查询学生付款结果时返回的订单号。

        Returns:
            GetTradeResponse: 包含 transaction_id、pay_time。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。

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

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。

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
            **fields (Unpack[SetArchSyncModeBody]): SetArchSyncModeBody 定义的关键字参数。
                arch_sync_mode: 必填。家校通讯录同步模式：1-禁止将标签同步至家校通讯录，2-禁止将家校通讯录同步至标签，
                    3-禁止家校通讯录和标签相互同步。

        Returns:
            StatusResponse: 微信返回的操作状态，包含错误码和状态说明。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。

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
            **fields (Unpack[SetChatCreateModeBody]): SetChatCreateModeBody 定义的关键字参数。
                create_mode: 必填。班级群的创建方式。

        Returns:
            StatusResponse: 微信返回的操作状态，包含错误码和状态说明。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。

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
            **fields (Unpack[SetParentVisibleAgentBody]): SetParentVisibleAgentBody 定义的关键字参数。
                agent_ids: 必填。应用id列表，目前仅支持设置有家校沟通权限的第三方应用。
                    包括小程序应用以及有设置主页的网页应用，协议字段 agentids。
                parent_visible: 必填。true为设置为家长可见，false为取消设置可见。只将agentids列表中的应用加入或者移除可见范围。
                    不在agentids列表中的应用保持原设置。

        Returns:
            SetParentVisibleAgentResponse: 包含 invalid_agent_ids。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。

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
            **fields (Unpack[SetTeacherViewModeBody]): SetTeacherViewModeBody 定义的关键字参数。
                view_mode: 必填。查看模式, 1-全部班级, 2-仅负责范围内的班级。

        Returns:
            StatusResponse: 微信返回的操作状态，包含错误码和状态说明。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。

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
            **fields (Unpack[SetUpgradeInfoBody]): SetUpgradeInfoBody 定义的关键字参数。除必填项和注明条件的字段外均可省略。
                upgrade_time: 自动升年级的时间，该时间戳只有月和日有效，不传则默认为传0，代表的1月1号。
                upgrade_switch: 开启或关闭自动升年级。0：表示关闭，1：表示开启，不传默认关闭，传所有非1的值也视为关闭。

        Returns:
            SetUpgradeInfoResponse: 包含 next_upgrade_time。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。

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
