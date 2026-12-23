# Generated from src/work/api/ai_bot/ai_bot.py by tools/generate_aio_api.py.
"""企业微信智能机器人接口."""

from typing_extensions import Unpack

from ....core.models import StatusResponse
from ....core.responses import response_parser
from ...models.ai_bot.ai_bot import (
    GetCompatSyncResponse,
    ResponseBody,
    SetCompatSyncBody,
    UploadMediaChunkBody,
    UploadMediaFinishBody,
    UploadMediaFinishResponse,
    UploadMediaInitBody,
    UploadMediaInitResponse,
)
from ...models.credentials import BotTokenResponse
from ...models.query import ResponseCodeParams
from .. import WorkAPI


class AiBotAPI(WorkAPI):
    """企业微信智能机器人接口."""

    async def get_compat_sync(self) -> GetCompatSyncResponse:
        """接口英文名：get_compat_sync.

        该接口用于查询群聊同步开关。

        Returns:
            GetCompatSyncResponse: 包含 stop_compat_from_channel。

        Notes:
            https://developer.work.weixin.qq.com/document/path/101948
        """
        return await self._arequest(
            "GET",
            "/cgi-bin/aibot/get_compat_sync",
            credential="bot",
            result_processor=response_parser(GetCompatSyncResponse),
        )

    async def get_token(self) -> BotTokenResponse:
        """接口英文名：get_token.

        该接口用于获取调用凭证。

        Returns:
            BotTokenResponse: 保留微信返回的业务字段。

        Notes:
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
        """接口英文名：response.

        该接口用于使用响应码主动回复机器人消息。

        Args:
            response_code (str): 机器人收到消息时取得的响应码，用于回复该消息。
            **fields (Unpack[ResponseBody]): 消息参数使用蛇形命名，嵌套字典使用微信协议字段名。

        Returns:
            StatusResponse: 微信返回的操作状态，包含错误码和状态说明。

        Notes:
            https://developer.work.weixin.qq.com/document/path/101138
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/aibot/response",
            params=ResponseCodeParams(response_code=response_code).to_payload(),
            json=self._checked_body(ResponseBody, fields),
            credential=None,
            result_processor=response_parser(StatusResponse),
        )

    async def set_compat_sync(
        self, **fields: Unpack[SetCompatSyncBody]
    ) -> StatusResponse:
        """接口英文名：set_compat_sync.

        该接口用于修改群聊同步开关。

        Args:
            **fields (Unpack[SetCompatSyncBody]): 必填参数为 stop_compat_from_channel。按 SetCompatSyncBody 的 Python 字段名传参，嵌套字典使用微信协议字段名。

        Returns:
            StatusResponse: 微信返回的操作状态，包含错误码和状态说明。

        Notes:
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
        """接口英文名：upload_media_chunk.

        该接口用于上传分片。

        Args:
            **fields (Unpack[UploadMediaChunkBody]): 必填参数为 upload_id、chunk_index、base64_data。按 UploadMediaChunkBody 的 Python 字段名传参，嵌套字典使用微信协议字段名。

        Returns:
            StatusResponse: 微信返回的操作状态，包含错误码和状态说明。

        Notes:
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
        """接口英文名：upload_media_finish.

        该接口用于完成上传。

        Args:
            **fields (Unpack[UploadMediaFinishBody]): 必填参数为 upload_id。按 UploadMediaFinishBody 的 Python 字段名传参，嵌套字典使用微信协议字段名。

        Returns:
            UploadMediaFinishResponse: 包含 type、media_id、created_at。

        Notes:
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
        """接口英文名：upload_media_init.

        该接口用于上传初始化。

        Args:
            **fields (Unpack[UploadMediaInitBody]): 必填参数为 type、file_name、total_size、total_chunks。按 UploadMediaInitBody 的 Python 字段名传参，嵌套字典使用微信协议字段名。

        Returns:
            UploadMediaInitResponse: 包含 upload_id。

        Notes:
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
