# Generated from src/work/api/meeting/webinar/webinar.py by tools/generate_aio_api.py.
from typing_extensions import Unpack

from wechat_sdk.core.models import StatusResponse
from wechat_sdk.core.responses import response_parser
from wechat_sdk.work.aio_api import WorkAPI
from wechat_sdk.work.aio_api.meeting.webinar.enroll import EnrollAPI
from wechat_sdk.work.models.meeting.webinar.webinar import (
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


class WebinarAPI(WorkAPI):
    def __init__(self, client):
        super().__init__(client)
        self.enroll = EnrollAPI(client)

    async def cancel(self, **fields: Unpack[CancelBody]) -> StatusResponse:
        """接口英文名：cancel

        该接口用于取消网络研讨会。

        仅已配置在会议可调用列表中的自建应用可调用。

        :param fields: 已声明的关键字参数使用蛇形命名，嵌套字典使用微信协议字段名。
        :type fields: Unpack[CancelBody]
        :returns: StatusResponse 对象，保留微信返回的业务字段。
        :rtype: StatusResponse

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
        """接口英文名：create

        该接口用于创建网络研讨会。

        仅已配置在会议可调用列表中的自建应用可调用。

        :param fields: 已声明的关键字参数使用蛇形命名，嵌套字典使用微信协议字段名。
        :type fields: Unpack[CreateBody]
        :returns: CreateResponse 对象，保留微信返回的业务字段。
        :rtype: CreateResponse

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
        """接口英文名：get

        该接口用于获取网络研讨会详情。

        仅已配置在会议可调用列表中的自建应用可调用。

        :param fields: 已声明的关键字参数使用蛇形命名，嵌套字典使用微信协议字段名。
        :type fields: Unpack[GetBody]
        :returns: GetResponse 对象，保留微信返回的业务字段。
        :rtype: GetResponse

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
        """接口英文名：list_guest

        该接口用于获取网络研讨会嘉宾列表。

        仅已配置在会议可调用列表中的自建应用可调用。

        :param fields: 已声明的关键字参数使用蛇形命名，嵌套字典使用微信协议字段名。
        :type fields: Unpack[ListGuestBody]
        :returns: ListGuestResponse 对象，保留微信返回的业务字段。
        :rtype: ListGuestResponse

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
        """接口英文名：update

        该接口用于修改网络研讨会。

        仅已配置在会议可调用列表中的自建应用可调用。

        :param fields: 已声明的关键字参数使用蛇形命名，嵌套字典使用微信协议字段名。
        :type fields: Unpack[UpdateBody]
        :returns: StatusResponse 对象，保留微信返回的业务字段。
        :rtype: StatusResponse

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
        """接口英文名：update_guest_list

        该接口用于更新网络研讨会嘉宾列表。

        仅已配置在会议可调用列表中的自建应用可调用。

        :param fields: 已声明的关键字参数使用蛇形命名，嵌套字典使用微信协议字段名。
        :type fields: Unpack[UpdateGuestListBody]
        :returns: StatusResponse 对象，保留微信返回的业务字段。
        :rtype: StatusResponse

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
        """接口英文名：update_warm_up

        该接口用于管理网络研讨会暖场配置。

        仅已配置在会议可调用列表中的自建应用可调用。

        :param fields: 已声明的关键字参数使用蛇形命名，嵌套字典使用微信协议字段名。
        :type fields: Unpack[UpdateWarmUpBody]
        :returns: StatusResponse 对象，保留微信返回的业务字段。
        :rtype: StatusResponse

        https://developer.work.weixin.qq.com/document/path/98882
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/meeting/webinar/update_warm_up",
            json=self._checked_body(UpdateWarmUpBody, fields),
            unsupported=("customized", "third-party"),
            result_processor=response_parser(StatusResponse),
        )
