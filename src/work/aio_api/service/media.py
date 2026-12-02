# Generated from src/work/api/service/media.py by tools/generate_aio_api.py.
from typing import Optional

from wechat_sdk.core.responses import response_parser
from wechat_sdk.work.aio_api import Upload, WorkAPI
from wechat_sdk.work.models.multipart import MediaUploadResponse


class MediaAPI(WorkAPI):
    async def upload(
        self, *, type: str, attachment_type: Optional[int] = None, media: Upload
    ) -> MediaUploadResponse:
        """接口英文名：upload

        该接口用于服务商上传临时素材。

        :type type: str
        :type attachment_type: Optional[int]
        :type media: Upload
        :returns: MediaUploadResponse 对象，保留微信返回的业务字段。
        :rtype: MediaUploadResponse

        https://developer.work.weixin.qq.com/document/path/99310
        """
        return await self._upload(
            "/cgi-bin/service/media/upload",
            params={"type": type, "attachment_type": attachment_type},
            media=media,
            credential="provider",
            result_processor=response_parser(MediaUploadResponse),
        )
