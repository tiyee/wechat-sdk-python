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
            **fields (Unpack[CreateThemeBody]): CreateThemeBody 定义的关键字参数。除必填项和注明条件的字段外均可省略。
                operator_user_id: 必填。操作者的openid，协议字段 operator_userid。
                instance_id: 必填。操作者入会所用的设备id。
                meeting_id: 必填。会议ID，协议字段 meetingid。
                poll_topic: 必填。投票主题，最多50个字符。
                poll_desc: 必填。投票主题描述，最多100个字符。
                poll_questions: 必填。投票问题数组，每个投票支持添加10个问题。
                    每项须含 question_type、question_desc、poll_option。
                is_anony: 投票是否匿名，0 实名（默认），1 匿名。

        Returns:
            CreateThemeResponse: 包含 poll_theme_id。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。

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
            **fields (Unpack[DeleteBody]): DeleteBody 定义的关键字参数。除必填项和注明条件的字段外均可省略。
                operator_user_id: 必填。操作者的openid，协议字段 operator_userid。
                instance_id: 必填。操作者入会的设备id。
                meeting_id: 必填。会议ID，协议字段 meetingid。
                poll_theme_id: 投票主题 ID，传入则代表删除投票主题，删除投票主题不影响投票实例。
                    投票主题 ID 和投票 ID 二选一，如果都传入，会使用投票 ID。
                poll_id: 投票 ID，传入则代表删除投票实例。当主题下所有主题实例被删，则投票主题也被删除。
                    投票主题 ID 和投票 ID 二选一，如果都传入，会使用投票 ID。

        Returns:
            StatusResponse: 微信返回的操作状态，包含错误码和状态说明。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。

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
            **fields (Unpack[FinishBody]): FinishBody 定义的关键字参数。
                operator_user_id: 必填。操作者openid，协议字段 operator_userid。
                instance_id: 必填。操作者入会设备id。
                meeting_id: 必填。会议ID，协议字段 meetingid。
                poll_theme_id: 必填。投票主题ID。
                poll_id: 必填。投票 ID。

        Returns:
            StatusResponse: 微信返回的操作状态，包含错误码和状态说明。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。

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
            **fields (Unpack[GetPollDetailBody]): GetPollDetailBody 定义的关键字参数。
                operator_user_id: 必填。操作者openid，协议字段 operator_userid。
                instance_id: 必填。操作者入会设备对应的id。
                meeting_id: 必填。会议ID，协议字段 meetingid。
                poll_id: 必填。投票ID。

        Returns:
            GetPollDetailResponse: 包含 poll_theme_id、poll_topic、poll_desc、is_anony 等业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。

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
            **fields (Unpack[GetPollListBody]): GetPollListBody 定义的关键字参数。
                operator_user_id: 必填。操作者openid，协议字段 operator_userid。
                instance_id: 必填。操作者入会设备对应的id。
                meeting_id: 必填。会议ID，协议字段 meetingid。

        Returns:
            GetPollListResponse: 包含 polls_theme_info。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。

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
            **fields (Unpack[GetThemeInfoBody]): GetThemeInfoBody 定义的关键字参数。除必填项和注明条件的字段外均可省略。
                operator_user_id: 必填。操作者openid，协议字段 operator_userid。
                instance_id: 必填。操作者入会设备对应的id。
                poll_theme_id: 必填。投票主题id。
                meeting_id: 会议ID，协议字段 meetingid。

        Returns:
            GetThemeInfoResponse: 包含 poll_topic、poll_desc、is_anony、poll_question_data。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。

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
            **fields (Unpack[StartBody]): StartBody 定义的关键字参数。
                operator_user_id: 必填。操作者openid，协议字段 operator_userid。
                instance_id: 必填。操作者入会的设备id。
                meeting_id: 必填。会议ID，协议字段 meetingid。
                poll_theme_id: 必填。投票主题 ID。

        Returns:
            StartResponse: 包含 poll_id。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。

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
            **fields (Unpack[UpdateThemeBody]): UpdateThemeBody 定义的关键字参数。除必填项和注明条件的字段外均可省略。
                operator_user_id: 必填。操作者openid，协议字段 operator_userid。
                instance_id: 必填。操作者入会设备对应的id。
                meeting_id: 必填。会议ID，协议字段 meetingid。
                poll_theme_id: 必填。投票主题id。
                poll_topic: 必填。投票主题，最多50个字符。
                poll_desc: 必填。投票主题描述，最多100个字符。
                poll_questions: 必填。投票问题数组，每个投票支持添加10个问题。
                    每项须含 question_type、question_desc、poll_option。
                is_anony: 投票是否匿名，0 实名（默认），1 匿名。

        Returns:
            StatusResponse: 微信返回的操作状态，包含错误码和状态说明。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。

        Notes:
            https://developer.work.weixin.qq.com/document/path/98835
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/meeting/poll/update_theme",
            json=self._checked_body(UpdateThemeBody, fields),
            result_processor=response_parser(StatusResponse),
        )
