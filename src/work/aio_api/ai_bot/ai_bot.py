# Generated from src/work/api/ai_bot/ai_bot.py by tools/generate_aio_api.py.
from typing_extensions import Unpack

from wechat_sdk.core.models import StatusResponse
from wechat_sdk.core.responses import response_parser
from wechat_sdk.work.aio_api import WorkAPI
from wechat_sdk.work.aio_api.ai_bot.topic import TopicAPI
from wechat_sdk.work.models.ai_bot.ai_bot import (
    GetCompatSyncResponse,
    ResponseBody,
    SetCompatSyncBody,
    UploadMediaChunkBody,
    UploadMediaFinishBody,
    UploadMediaFinishResponse,
    UploadMediaInitBody,
    UploadMediaInitResponse,
)
from wechat_sdk.work.models.credentials import BotTokenResponse


class AiBotAPI(WorkAPI):
    def __init__(self, client):
        super().__init__(client)
        self.topic = TopicAPI(client)

    async def get_compat_sync(self) -> GetCompatSyncResponse:
        """接口英文名：get_compat_sync

        该接口用于查询群聊同步开关。

        :returns: GetCompatSyncResponse 对象，保留微信返回的业务字段。
        :rtype: GetCompatSyncResponse

        https://developer.work.weixin.qq.com/document/path/101948
        """
        return await self._arequest(
            "GET",
            "/cgi-bin/aibot/get_compat_sync",
            credential="bot",
            result_processor=response_parser(GetCompatSyncResponse),
        )

    async def get_token(self) -> BotTokenResponse:
        """接口英文名：get_token

        该接口用于获取调用凭证。

        :returns: BotTokenResponse 对象，保留微信返回的业务字段。
        :rtype: BotTokenResponse

        https://developer.work.weixin.qq.com/document/path/101910
        """
        self.client._require_role("bot")
        return await self._arequest(
            "POST",
            "/cgi-bin/aibot/get_token",
            json=self.client._bot_signature(),
            credential=None,
            result_processor=response_parser(BotTokenResponse),
        )

    async def response(
        self, *, response_code: str, **fields: Unpack[ResponseBody]
    ) -> StatusResponse:
        """接口英文名：response

        该接口用于使用响应码主动回复机器人消息。

        :type response_code: str
        :param fields: 消息参数使用蛇形命名，嵌套字典使用微信协议字段名。
        :type fields: Unpack[ResponseBody]
        :returns: StatusResponse 对象，保留微信返回的业务字段。
        :rtype: StatusResponse

        https://developer.work.weixin.qq.com/document/path/101138
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/aibot/response",
            params={"response_code": response_code},
            json=self._checked_body(ResponseBody, fields),
            credential=None,
            result_processor=response_parser(StatusResponse),
        )

    async def set_compat_sync(
        self, **fields: Unpack[SetCompatSyncBody]
    ) -> StatusResponse:
        """接口英文名：set_compat_sync

        该接口用于修改群聊同步开关。

        :param fields: 已声明的关键字参数使用蛇形命名，嵌套字典使用微信协议字段名。
        :type fields: Unpack[SetCompatSyncBody]
        :returns: StatusResponse 对象，保留微信返回的业务字段。
        :rtype: StatusResponse

        https://developer.work.weixin.qq.com/document/path/101948
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/aibot/set_compat_sync",
            json=self._checked_body(SetCompatSyncBody, fields),
            credential="bot",
            result_processor=response_parser(StatusResponse),
        )

    async def upload_media_chunk(
        self, **fields: Unpack[UploadMediaChunkBody]
    ) -> StatusResponse:
        """接口英文名：upload_media_chunk

        该接口用于上传分片。

        :param fields: 已声明的关键字参数使用蛇形命名，嵌套字典使用微信协议字段名。
        :type fields: Unpack[UploadMediaChunkBody]
        :returns: StatusResponse 对象，保留微信返回的业务字段。
        :rtype: StatusResponse

        https://developer.work.weixin.qq.com/document/path/101917
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/aibot/upload_media_chunk",
            json=self._checked_body(UploadMediaChunkBody, fields),
            credential="bot",
            result_processor=response_parser(StatusResponse),
        )

    async def upload_media_finish(
        self, **fields: Unpack[UploadMediaFinishBody]
    ) -> UploadMediaFinishResponse:
        """接口英文名：upload_media_finish

        该接口用于完成上传。

        :param fields: 已声明的关键字参数使用蛇形命名，嵌套字典使用微信协议字段名。
        :type fields: Unpack[UploadMediaFinishBody]
        :returns: UploadMediaFinishResponse 对象，保留微信返回的业务字段。
        :rtype: UploadMediaFinishResponse

        https://developer.work.weixin.qq.com/document/path/101917
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/aibot/upload_media_finish",
            json=self._checked_body(UploadMediaFinishBody, fields),
            credential="bot",
            result_processor=response_parser(UploadMediaFinishResponse),
        )

    async def upload_media_init(
        self, **fields: Unpack[UploadMediaInitBody]
    ) -> UploadMediaInitResponse:
        """接口英文名：upload_media_init

        该接口用于上传初始化。

        :param fields: 已声明的关键字参数使用蛇形命名，嵌套字典使用微信协议字段名。
        :type fields: Unpack[UploadMediaInitBody]
        :returns: UploadMediaInitResponse 对象，保留微信返回的业务字段。
        :rtype: UploadMediaInitResponse

        https://developer.work.weixin.qq.com/document/path/101917
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/aibot/upload_media_init",
            json=self._checked_body(UploadMediaInitBody, fields),
            credential="bot",
            result_processor=response_parser(UploadMediaInitResponse),
        )


AibotAPI = AiBotAPI
