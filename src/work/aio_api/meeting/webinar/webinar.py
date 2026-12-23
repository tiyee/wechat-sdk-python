# Generated from src/work/api/meeting/webinar/webinar.py by tools/generate_aio_api.py.
"""企业微信会议网络研讨会接口."""

from typing_extensions import Unpack

from .....core.models import StatusResponse
from .....core.responses import response_parser
from ....models.meeting.webinar.webinar import (
    CancelBody,
    CreateBody,
    CreateResponse,
    GetBody,
    GetResponse,
    ListGuestBody,
    ListGuestResponse,
    UpdateBody,
    UpdateGuestListBody,
    UpdateWarmUpBody,
)
from ... import WorkAPI


class WebinarAPI(WorkAPI):
    """企业微信会议网络研讨会接口."""

    async def cancel(self, **fields: Unpack[CancelBody]) -> StatusResponse:
        """接口英文名：cancel.

        该接口用于取消网络研讨会。

        仅已配置在会议可调用列表中的自建应用可调用。

        Args:
            **fields (Unpack[CancelBody]): 必填参数为 meeting_id。按 CancelBody 的 Python 字段名传参，嵌套字典使用微信协议字段名。

        Returns:
            StatusResponse: 微信返回的操作状态，包含错误码和状态说明。

        Notes:
            https://developer.work.weixin.qq.com/document/path/98870
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/meeting/webinar/cancel",
            json=self._checked_body(CancelBody, fields),
            unsupported=("customized", "third-party"),
            result_processor=response_parser(StatusResponse),
        )

    async def create(self, **fields: Unpack[CreateBody]) -> CreateResponse:
        """接口英文名：create.

        该接口用于创建网络研讨会。

        仅已配置在会议可调用列表中的自建应用可调用。

        Args:
            **fields (Unpack[CreateBody]): 必填参数为 admin_user_id、title、start_time、end_time、admission_type。按 CreateBody 的 Python 字段名传参，嵌套字典使用微信协议字段名。

        Returns:
            CreateResponse: 包含 title、meeting_id、meeting_code、start_time 等业务字段。

        Notes:
            https://developer.work.weixin.qq.com/document/path/98842
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/meeting/webinar/create",
            json=self._checked_body(CreateBody, fields),
            unsupported=("customized", "third-party"),
            result_processor=response_parser(CreateResponse),
        )

    async def get(self, **fields: Unpack[GetBody]) -> GetResponse:
        """接口英文名：get.

        该接口用于获取网络研讨会详情。

        仅已配置在会议可调用列表中的自建应用可调用。

        Args:
            **fields (Unpack[GetBody]): 按 GetBody 的 Python 字段名传参，嵌套字典使用微信协议字段名。

        Returns:
            GetResponse: 包含 meeting_id、title、sponsor、start_time 等业务字段。

        Notes:
            https://developer.work.weixin.qq.com/document/path/98860
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/meeting/webinar/get",
            json=self._checked_body(
                GetBody, fields, any_of=("meeting_id", "meeting_code")
            ),
            unsupported=("customized", "third-party"),
            result_processor=response_parser(GetResponse),
        )

    async def list_guest(self, **fields: Unpack[ListGuestBody]) -> ListGuestResponse:
        """接口英文名：list_guest.

        该接口用于获取网络研讨会嘉宾列表。

        仅已配置在会议可调用列表中的自建应用可调用。

        Args:
            **fields (Unpack[ListGuestBody]): 按 ListGuestBody 的 Python 字段名传参，嵌套字典使用微信协议字段名。

        Returns:
            ListGuestResponse: 包含 guests。

        Notes:
            https://developer.work.weixin.qq.com/document/path/98871
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/meeting/webinar/list_guest",
            json=self._checked_body(
                ListGuestBody, fields, any_of=("meeting_id", "meeting_code")
            ),
            unsupported=("customized", "third-party"),
            result_processor=response_parser(ListGuestResponse),
        )

    async def update(self, **fields: Unpack[UpdateBody]) -> StatusResponse:
        """接口英文名：update.

        该接口用于修改网络研讨会。

        仅已配置在会议可调用列表中的自建应用可调用。

        Args:
            **fields (Unpack[UpdateBody]): 必填参数为 meeting_id、title、start_time、end_time、admission_type。按 UpdateBody 的 Python 字段名传参，嵌套字典使用微信协议字段名。

        Returns:
            StatusResponse: 微信返回的操作状态，包含错误码和状态说明。

        Notes:
            https://developer.work.weixin.qq.com/document/path/98843
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/meeting/webinar/update",
            json=self._checked_body(UpdateBody, fields),
            unsupported=("customized", "third-party"),
            result_processor=response_parser(StatusResponse),
        )

    async def update_guest_list(
        self, **fields: Unpack[UpdateGuestListBody]
    ) -> StatusResponse:
        """接口英文名：update_guest_list.

        该接口用于更新网络研讨会嘉宾列表。

        仅已配置在会议可调用列表中的自建应用可调用。

        Args:
            **fields (Unpack[UpdateGuestListBody]): 必填参数为 meeting_id、guests。按 UpdateGuestListBody 的 Python 字段名传参，嵌套字典使用微信协议字段名。

        Returns:
            StatusResponse: 微信返回的操作状态，包含错误码和状态说明。

        Notes:
            https://developer.work.weixin.qq.com/document/path/98872
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/meeting/webinar/update_guest_list",
            json=self._checked_body(UpdateGuestListBody, fields),
            unsupported=("customized", "third-party"),
            result_processor=response_parser(StatusResponse),
        )

    async def update_warm_up(
        self, **fields: Unpack[UpdateWarmUpBody]
    ) -> StatusResponse:
        """接口英文名：update_warm_up.

        该接口用于管理网络研讨会暖场配置。

        仅已配置在会议可调用列表中的自建应用可调用。

        Args:
            **fields (Unpack[UpdateWarmUpBody]): 必填参数为 meeting_id。按 UpdateWarmUpBody 的 Python 字段名传参，嵌套字典使用微信协议字段名。

        Returns:
            StatusResponse: 微信返回的操作状态，包含错误码和状态说明。

        Notes:
            https://developer.work.weixin.qq.com/document/path/98882
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/meeting/webinar/update_warm_up",
            json=self._checked_body(UpdateWarmUpBody, fields),
            unsupported=("customized", "third-party"),
            result_processor=response_parser(StatusResponse),
        )
