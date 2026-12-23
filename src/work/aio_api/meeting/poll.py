# Generated from src/work/api/meeting/poll.py by tools/generate_aio_api.py.
"""企业微信会议投票接口."""

from typing_extensions import Unpack

from ....core.models import StatusResponse
from ....core.responses import response_parser
from ...models.meeting.poll import (
    CreateThemeBody,
    CreateThemeResponse,
    DeleteBody,
    FinishBody,
    GetPollDetailBody,
    GetPollDetailResponse,
    GetPollListBody,
    GetPollListResponse,
    GetThemeInfoBody,
    GetThemeInfoResponse,
    StartBody,
    StartResponse,
    UpdateThemeBody,
)
from .. import WorkAPI


class PollAPI(WorkAPI):
    """企业微信会议投票接口."""

    async def create_theme(
        self, **fields: Unpack[CreateThemeBody]
    ) -> CreateThemeResponse:
        """接口英文名：create_theme.

        该接口用于创建会议投票主题。

        Args:
            **fields (Unpack[CreateThemeBody]): 必填参数为 operator_user_id、instance_id、meeting_id、poll_topic、poll_desc、poll_questions。按 CreateThemeBody 的 Python 字段名传参，嵌套字典使用微信协议字段名。

        Returns:
            CreateThemeResponse: 包含 poll_theme_id。

        Notes:
            https://developer.work.weixin.qq.com/document/path/98834
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/meeting/poll/create_theme",
            json=self._checked_body(CreateThemeBody, fields),
            result_processor=response_parser(CreateThemeResponse),
        )

    async def delete(self, **fields: Unpack[DeleteBody]) -> StatusResponse:
        """接口英文名：delete.

        该接口用于删除会议投票。

        Args:
            **fields (Unpack[DeleteBody]): 必填参数为 operator_user_id、instance_id、meeting_id。按 DeleteBody 的 Python 字段名传参，嵌套字典使用微信协议字段名。

        Returns:
            StatusResponse: 微信返回的操作状态，包含错误码和状态说明。

        Notes:
            https://developer.work.weixin.qq.com/document/path/98839
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/meeting/poll/delete",
            json=self._checked_body(DeleteBody, fields),
            result_processor=response_parser(StatusResponse),
        )

    async def finish(self, **fields: Unpack[FinishBody]) -> StatusResponse:
        """接口英文名：finish.

        该接口用于结束会议投票。

        Args:
            **fields (Unpack[FinishBody]): 必填参数为 operator_user_id、instance_id、meeting_id、poll_theme_id、poll_id。按 FinishBody 的 Python 字段名传参，嵌套字典使用微信协议字段名。

        Returns:
            StatusResponse: 微信返回的操作状态，包含错误码和状态说明。

        Notes:
            https://developer.work.weixin.qq.com/document/path/98841
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/meeting/poll/finish",
            json=self._checked_body(FinishBody, fields),
            result_processor=response_parser(StatusResponse),
        )

    async def get_poll_detail(
        self, **fields: Unpack[GetPollDetailBody]
    ) -> GetPollDetailResponse:
        """接口英文名：get_poll_detail.

        该接口用于获取会议投票详情。

        Args:
            **fields (Unpack[GetPollDetailBody]): 必填参数为 operator_user_id、instance_id、meeting_id、poll_id。按 GetPollDetailBody 的 Python 字段名传参，嵌套字典使用微信协议字段名。

        Returns:
            GetPollDetailResponse: 包含 poll_theme_id、poll_topic、poll_desc、is_anony 等业务字段。

        Notes:
            https://developer.work.weixin.qq.com/document/path/98838
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/meeting/poll/get_poll_detail",
            json=self._checked_body(GetPollDetailBody, fields),
            result_processor=response_parser(GetPollDetailResponse),
        )

    async def get_poll_list(
        self, **fields: Unpack[GetPollListBody]
    ) -> GetPollListResponse:
        """接口英文名：get_poll_list.

        该接口用于获取会议投票列表。

        Args:
            **fields (Unpack[GetPollListBody]): 必填参数为 operator_user_id、instance_id、meeting_id。按 GetPollListBody 的 Python 字段名传参，嵌套字典使用微信协议字段名。

        Returns:
            GetPollListResponse: 包含 polls_theme_info。

        Notes:
            https://developer.work.weixin.qq.com/document/path/98836
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/meeting/poll/get_poll_list",
            json=self._checked_body(GetPollListBody, fields),
            result_processor=response_parser(GetPollListResponse),
        )

    async def get_theme_info(
        self, **fields: Unpack[GetThemeInfoBody]
    ) -> GetThemeInfoResponse:
        """接口英文名：get_theme_info.

        该接口用于获取会议投票主题信息。

        Args:
            **fields (Unpack[GetThemeInfoBody]): 必填参数为 operator_user_id、instance_id、poll_theme_id。按 GetThemeInfoBody 的 Python 字段名传参，嵌套字典使用微信协议字段名。

        Returns:
            GetThemeInfoResponse: 包含 poll_topic、poll_desc、is_anony、poll_question_data。

        Notes:
            https://developer.work.weixin.qq.com/document/path/98837
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/meeting/poll/get_theme_info",
            json=self._checked_body(GetThemeInfoBody, fields),
            result_processor=response_parser(GetThemeInfoResponse),
        )

    async def start(self, **fields: Unpack[StartBody]) -> StartResponse:
        """接口英文名：start.

        该接口用于发起会议投票。

        Args:
            **fields (Unpack[StartBody]): 必填参数为 operator_user_id、instance_id、meeting_id、poll_theme_id。按 StartBody 的 Python 字段名传参，嵌套字典使用微信协议字段名。

        Returns:
            StartResponse: 包含 poll_id。

        Notes:
            https://developer.work.weixin.qq.com/document/path/98840
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/meeting/poll/start",
            json=self._checked_body(StartBody, fields),
            result_processor=response_parser(StartResponse),
        )

    async def update_theme(self, **fields: Unpack[UpdateThemeBody]) -> StatusResponse:
        """接口英文名：update_theme.

        该接口用于修改会议投票主题。

        Args:
            **fields (Unpack[UpdateThemeBody]): 必填参数为 operator_user_id、instance_id、meeting_id、poll_theme_id、poll_topic、poll_desc、poll_questions。按 UpdateThemeBody 的 Python 字段名传参，嵌套字典使用微信协议字段名。

        Returns:
            StatusResponse: 微信返回的操作状态，包含错误码和状态说明。

        Notes:
            https://developer.work.weixin.qq.com/document/path/98835
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/meeting/poll/update_theme",
            json=self._checked_body(UpdateThemeBody, fields),
            result_processor=response_parser(StatusResponse),
        )
