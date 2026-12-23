# Generated from src/pay/api/marketing/favor/media.py by tools/generate_aio_api.py.
"""微信支付代金券素材接口."""

from .....core.request import validate_request
from .....core.responses import response_parser
from ...._resource import PayResource
from ....models.marketing.favor.media import UploadImageResponse


class MediaAPI(PayResource):
    """微信支付代金券素材接口."""

    @validate_request
    async def upload_image(self, *, filename: str, file: bytes) -> UploadImageResponse:
        """接口英文名：POST /v3/marketing/favor/media/image-upload.

        该接口用于图片上传（营销专用）。

        Args:
            filename (str): 含扩展名的文件名。
            file (bytes): 将媒体图片进行二进制转换，得到的媒体图片二进制内容，在请求body中上传此二进制内容。

        Returns:
            UploadImageResponse: media_url 表示媒体文件URL地址。

        Notes:
            https://pay.weixin.qq.com/doc/v3/merchant/4012557233.md
        """
        return await self.client._upload_image(
            self._url("/v3/marketing/favor/media/image-upload"),
            filename,
            file,
            asynchronous=True,
            result_processor=response_parser(UploadImageResponse),
        )
