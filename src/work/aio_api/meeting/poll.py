# Generated from src/work/api/meeting/poll.py by tools/generate_aio_api.py.
from typing_extensions import Unpack

from wechat_sdk.core.models import StatusResponse
from wechat_sdk.core.responses import response_parser
from wechat_sdk.work.aio_api import WorkAPI
from wechat_sdk.work.models.meeting.poll import (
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


class PollAPI(WorkAPI):
    async def create_theme(
        self, **fields: Unpack[CreateThemeBody]
    ) -> CreateThemeResponse:
        """接口英文名：create_theme

        该接口用于创建会议投票主题。

        :param fields: 已声明的关键字参数使用蛇形命名，嵌套字典使用微信协议字段名。
        :type fields: Unpack[CreateThemeBody]
        :returns: CreateThemeResponse 对象，保留微信返回的业务字段。
        :rtype: CreateThemeResponse

        https://developer.work.weixin.qq.com/document/path/98834
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/meeting/poll/create_theme",
            json=self._checked_body(CreateThemeBody, fields),
            result_processor=response_parser(CreateThemeResponse),
        )

    async def delete(self, **fields: Unpack[DeleteBody]) -> StatusResponse:
        """接口英文名：delete

        该接口用于删除会议投票。

        :param fields: 已声明的关键字参数使用蛇形命名，嵌套字典使用微信协议字段名。
        :type fields: Unpack[DeleteBody]
        :returns: StatusResponse 对象，保留微信返回的业务字段。
        :rtype: StatusResponse

        https://developer.work.weixin.qq.com/document/path/98839
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/meeting/poll/delete",
            json=self._checked_body(DeleteBody, fields),
            result_processor=response_parser(StatusResponse),
        )

    async def finish(self, **fields: Unpack[FinishBody]) -> StatusResponse:
        """接口英文名：finish

        该接口用于结束会议投票。

        :param fields: 已声明的关键字参数使用蛇形命名，嵌套字典使用微信协议字段名。
        :type fields: Unpack[FinishBody]
        :returns: StatusResponse 对象，保留微信返回的业务字段。
        :rtype: StatusResponse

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
        """接口英文名：get_poll_detail

        该接口用于获取会议投票详情。

        :param fields: 已声明的关键字参数使用蛇形命名，嵌套字典使用微信协议字段名。
        :type fields: Unpack[GetPollDetailBody]
        :returns: GetPollDetailResponse 对象，保留微信返回的业务字段。
        :rtype: GetPollDetailResponse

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
        """接口英文名：get_poll_list

        该接口用于获取会议投票列表。

        :param fields: 已声明的关键字参数使用蛇形命名，嵌套字典使用微信协议字段名。
        :type fields: Unpack[GetPollListBody]
        :returns: GetPollListResponse 对象，保留微信返回的业务字段。
        :rtype: GetPollListResponse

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
        """接口英文名：get_theme_info

        该接口用于获取会议投票主题信息。

        :param fields: 已声明的关键字参数使用蛇形命名，嵌套字典使用微信协议字段名。
        :type fields: Unpack[GetThemeInfoBody]
        :returns: GetThemeInfoResponse 对象，保留微信返回的业务字段。
        :rtype: GetThemeInfoResponse

        https://developer.work.weixin.qq.com/document/path/98837
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/meeting/poll/get_theme_info",
            json=self._checked_body(GetThemeInfoBody, fields),
            result_processor=response_parser(GetThemeInfoResponse),
        )

    async def start(self, **fields: Unpack[StartBody]) -> StartResponse:
        """接口英文名：start

        该接口用于发起会议投票。

        :param fields: 已声明的关键字参数使用蛇形命名，嵌套字典使用微信协议字段名。
        :type fields: Unpack[StartBody]
        :returns: StartResponse 对象，保留微信返回的业务字段。
        :rtype: StartResponse

        https://developer.work.weixin.qq.com/document/path/98840
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/meeting/poll/start",
            json=self._checked_body(StartBody, fields),
            result_processor=response_parser(StartResponse),
        )

    async def update_theme(self, **fields: Unpack[UpdateThemeBody]) -> StatusResponse:
        """接口英文名：update_theme

        该接口用于修改会议投票主题。

        :param fields: 已声明的关键字参数使用蛇形命名，嵌套字典使用微信协议字段名。
        :type fields: Unpack[UpdateThemeBody]
        :returns: StatusResponse 对象，保留微信返回的业务字段。
        :rtype: StatusResponse

        https://developer.work.weixin.qq.com/document/path/98835
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/meeting/poll/update_theme",
            json=self._checked_body(UpdateThemeBody, fields),
            result_processor=response_parser(StatusResponse),
        )
