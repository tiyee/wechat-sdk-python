# Generated from src/work/api/webhook.py by tools/generate_aio_api.py.
from typing_extensions import Unpack

from wechat_sdk.core.models import StatusResponse
from wechat_sdk.core.responses import response_parser
from wechat_sdk.work.aio_api import Upload, WorkAPI
from wechat_sdk.work.models.multipart import MediaUploadResponse
from wechat_sdk.work.models.webhook import SendBody


class WebhookAPI(WorkAPI):
    async def send(self, *, key: str, **fields: Unpack[SendBody]) -> StatusResponse:
        """接口英文名：send

        该接口用于通过群机器人 Webhook 发送消息。

        :type key: str
        :param fields: 消息参数使用蛇形命名，嵌套字典使用微信协议字段名。
        :type fields: Unpack[SendBody]
        :returns: StatusResponse 对象，保留微信返回的业务字段。
        :rtype: StatusResponse

        https://developer.work.weixin.qq.com/document/path/99110
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/webhook/send",
            params={"key": key},
            json=self._checked_body(SendBody, fields),
            credential=None,
            result_processor=response_parser(StatusResponse),
        )

    async def upload_media(
        self, *, key: str, type: str, media: Upload
    ) -> MediaUploadResponse:
        """接口英文名：upload_media

        该接口用于为群机器人上传临时文件或语音素材。

        :type key: str
        :type type: str
        :type media: Upload
        :returns: MediaUploadResponse 对象，保留微信返回的业务字段。
        :rtype: MediaUploadResponse

        https://developer.work.weixin.qq.com/document/path/99110
        """
        return await self._upload(
            "/cgi-bin/webhook/upload_media",
            params={"key": key, "type": type},
            media=media,
            credential=None,
            result_processor=response_parser(MediaUploadResponse),
        )
