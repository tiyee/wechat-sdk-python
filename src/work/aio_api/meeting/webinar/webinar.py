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
            **fields (Unpack[CancelBody]): CancelBody 定义的关键字参数。
                meeting_id: 必填。网络研讨会ID，协议字段 meetingid。

        Returns:
            StatusResponse: 微信返回的操作状态，包含错误码和状态说明。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。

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
            **fields (Unpack[CreateBody]): CreateBody 定义的关键字参数。除必填项和注明条件的字段外均可省略。
                admin_user_id: 必填。网络研讨会管理员userid，协议字段 admin_userid。
                title: 必填。网络研讨会主题（1~255位字符长度）。
                start_time: 必填。会议开始时间戳（单位秒），不能少于当前时间戳半小时以上。
                end_time: 必填。会议结束时间戳（单位秒）。
                admission_type: 必填。观众观看条件，0 公开，1 须报名，2 须输入密码。
                sponsor: 主办方名称（1~40位字符长度）。
                hosts: 主持人的成员 ID，默认为网络研讨会管理员admin_userid。 注意：修改时传入，则会覆盖原有设置。每项须含 userid。
                password: 观众观看密码（4~6位数字），当 admission_type = 2 时必传，
                    且仅当 admission_type = 2 时才生效。
                cover_url: 网络研讨会封面地址。
                description: 网络研讨会描述详情，仅支持纯文本，1~5000位字符长度。该参数需要开启活动页配置（activity_page）。
                enable_guest_invite_link: 是否允许通过邀请链接自动成为嘉宾，默认 False。
                media_setting: 媒体参数配置。
                    可传 enable_enter_mute、allow_unmute_self、allow_enter_before_host 等。
                enable_qa: 是否开启问答，默认 True。
                sensitive_words: 聊天敏感词，包含敏感词的观众公共聊天将不会出现在您的会议中，最多可添加50个敏感词，
                    单个敏感词限制10个中文字符长度。
                enable_manual_check: 是否开启人工审核，默认 False。
                activity_page: 是否开启活动页，默认 True。
                display_number_of_attendees: 启用 activity_page 后，传 1 显示已报名或已预约人数（默认），
                    传 0 隐藏。
                playback_for_audience: 是否允许观众观看回放，默认 False。
                    开启时须将 auto_record_type 设为 "cloud"。
                preparation_mode: 是否开启准备模式。

        Returns:
            CreateResponse: 包含 title、meeting_id、meeting_code、start_time 等业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。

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

        meeting_id 和 meeting_code 至少提供一项。

        仅已配置在会议可调用列表中的自建应用可调用。

        Args:
            **fields (Unpack[GetBody]): GetBody 定义的关键字参数。除必填项和注明条件的字段外均可省略。
                meeting_id: 研讨会 ID，和会议号至少提供一项，同时传入时优先使用此 ID，协议字段 meetingid。
                meeting_code: 研讨会会议号。未传 meeting_id 时必填。

        Returns:
            GetResponse: 包含 meeting_id、title、sponsor、start_time 等业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。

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

        meeting_id 和 meeting_code 至少提供一项。

        仅已配置在会议可调用列表中的自建应用可调用。

        Args:
            **fields (Unpack[ListGuestBody]): ListGuestBody 定义的关键字参数。除必填项和注明条件的字段外均可省略。
                meeting_id: 研讨会 ID，和会议号至少提供一项，同时传入时优先使用此 ID，协议字段 meetingid。
                meeting_code: 研讨会会议号。未传 meeting_id 时必填。

        Returns:
            ListGuestResponse: 包含 guests。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。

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
            **fields (Unpack[UpdateBody]): UpdateBody 定义的关键字参数。除必填项和注明条件的字段外均可省略。
                meeting_id: 必填。网络研讨会ID，协议字段 meetingid。
                title: 必填。网络研讨会主题（1~255位字符长度）。
                start_time: 必填。会议开始时间戳（单位秒），不能少于当前时间戳半小时以上。
                end_time: 必填。会议结束时间戳（单位秒）。
                admission_type: 必填。观众观看条件，0 公开，1 须报名，2 须输入密码。
                sponsor: 主办方名称（1~40位字符长度）。
                hosts: 主持人的成员 ID，默认为网络研讨会管理员admin_userid。 注意：修改时传入，则会覆盖原有设置。每项须含 userid。
                password: 观众观看密码（4~6位数字），当 admission_type = 2 时必传，
                    且仅当 admission_type = 2 时才生效。
                cover_url: 网络研讨会封面地址。
                description: 网络研讨会描述详情，仅支持纯文本，1~5000位字符长度。该参数需要开启活动页配置（activity_page）。
                enable_guest_invite_link: 是否允许通过邀请链接自动成为嘉宾，默认 False。
                media_setting: 媒体参数配置。
                    可传 enable_enter_mute、allow_unmute_self、allow_enter_before_host 等。
                enable_qa: 是否开启问答，默认 True。
                sensitive_words: 聊天敏感词，包含敏感词的观众公共聊天将不会出现在您的会议中，最多可添加50个敏感词，
                    单个敏感词限制10个中文字符长度。
                enable_manual_check: 是否开启人工审核，默认 False。
                activity_page: 是否开启活动页，默认 True。
                display_number_of_attendees: 启用 activity_page 后，传 1 显示已报名或已预约人数（默认），
                    传 0 隐藏。
                playback_for_audience: 是否允许观众观看回放，默认 False。
                    开启时须将 auto_record_type 设为 "cloud"。
                preparation_mode: 是否开启准备模式。

        Returns:
            StatusResponse: 微信返回的操作状态，包含错误码和状态说明。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。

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
            **fields (Unpack[UpdateGuestListBody]): UpdateGuestListBody 定义的关键字参数。
                meeting_id: 必填。网络研讨会ID，协议字段 meetingid。
                guests: 必填。网络研讨会嘉宾列表。每项须含 guest_type。

        Returns:
            StatusResponse: 微信返回的操作状态，包含错误码和状态说明。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。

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
            **fields (Unpack[UpdateWarmUpBody]): UpdateWarmUpBody 定义的关键字参数。除必填项和注明条件的字段外均可省略。
                meeting_id: 必填。网络研讨会ID，协议字段 meetingid。
                warm_up_picture: 会前预热图片。
                warm_up_video: 会前预热视频。
                allow_attendees_invite_others: 是否允许参会者在暖场中邀请其他人，默认 True。

        Returns:
            StatusResponse: 微信返回的操作状态，包含错误码和状态说明。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。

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
