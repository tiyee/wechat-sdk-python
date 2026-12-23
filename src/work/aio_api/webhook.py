# Generated from src/work/api/webhook.py by tools/generate_aio_api.py.
"""企业微信群机器人接口."""

from typing_extensions import Unpack

from ...core.models import StatusResponse
from ...core.request import renamed_keywords, validate_request
from ...core.responses import response_parser
from ..models.multipart import MediaUploadResponse
from ..models.query import WebhookKeyParams, WebhookUploadParams
from ..models.webhook import SendBody
from . import Upload, WorkAPI


class WebhookAPI(WorkAPI):
    """企业微信群机器人接口."""

    async def send(self, *, key: str, **fields: Unpack[SendBody]) -> StatusResponse:
        """接口英文名：send.

        该接口用于通过群机器人 Webhook 发送消息。

        Args:
            key (str): Webhook 地址中的 key，用于标识目标群机器人。
            **fields (Unpack[SendBody]): 消息参数使用蛇形命名，嵌套字典使用微信协议字段名。

        Returns:
            StatusResponse: 微信返回的操作状态，包含错误码和状态说明。

        Notes:
            https://developer.work.weixin.qq.com/document/path/99110
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/webhook/send",
            params=WebhookKeyParams(key=key).to_payload(),
            json=self._checked_body(SendBody, fields),
            credential=None,
            result_processor=response_parser(StatusResponse),
        )

    @renamed_keywords(type="media_type")
    @validate_request
    async def upload_media(
        self, *, key: str, media_type: str, media: Upload
    ) -> MediaUploadResponse:
        """接口英文名：upload_media.

        该接口用于为群机器人上传临时文件或语音素材。

        Args:
            key (str): Webhook 地址中的 key，用于标识目标群机器人。
            media_type (str): 上传素材的类型，按此接口支持的微信素材类型填写。
            media (Upload): 要上传的文件，可传字节、二进制文件对象或含文件名的元组。

        Returns:
            MediaUploadResponse: 保留微信返回的业务字段。

        Notes:
            https://developer.work.weixin.qq.com/document/path/99110
        """
        return await self._upload(
            "/cgi-bin/webhook/upload_media",
            params=WebhookUploadParams(key=key, media_type=media_type).to_payload(),
            media=media,
            credential=None,
            result_processor=response_parser(MediaUploadResponse),
        )
