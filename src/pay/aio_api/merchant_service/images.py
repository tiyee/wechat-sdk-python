# Generated from src/pay/api/merchant_service/images.py by tools/generate_aio_api.py.
"""微信支付商户服务图片接口."""

from ....core.request import validate_request
from ....core.responses import response_parser
from ..._resource import PayResource, segment
from ...models.merchant_service.images import UploadResponse


class ImagesAPI(PayResource):
    """微信支付商户服务图片接口."""

    @validate_request
    async def upload(self, *, filename: str, file: bytes) -> UploadResponse:
        """接口英文名：POST /v3/merchant-service/images/upload.

        该接口用于上传投诉反馈图片并获取媒体标识。

        Args:
            filename (str): 含扩展名的文件名。
            file (bytes): 图片文件。

        Returns:
            UploadResponse: media_id 表示媒体文件标识Id。

        Notes:
            https://pay.weixin.qq.com/doc/v3/merchant/4012467250.md
        """
        return await self.client._upload_image(
            self._url("/v3/merchant-service/images/upload"),
            filename,
            file,
            asynchronous=True,
            result_processor=response_parser(UploadResponse),
        )

    @validate_request
    async def get_image(self, *, media_id: str) -> bytes:
        """接口英文名：GET /v3/merchant-service/images/{media_id}.

        该接口用于按媒体标识下载投诉图片。

        Args:
            media_id (str): 媒体文件标识ID。

        Returns:
            bytes: 投诉图片的原始字节。

        Notes:
            https://pay.weixin.qq.com/doc/v3/merchant/4012467251.md
        """
        return await self._arequest(
            "GET",
            f"/v3/merchant-service/images/{segment(media_id)}",
            headers={"Accept": "*/*"},
            response_decoder=self.client.response_decoder.image,
        )
