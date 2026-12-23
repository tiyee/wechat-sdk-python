# Generated from src/official_account/api/open_poc/image.py by tools/generate_aio_api.py.
"""公众号开放能力图片接口."""

from typing import Optional

from ....core.request import File, parse_query, validate_request
from ....core.responses import response_parser
from ...models.open_poc.image import (
    ImageUrlParams,
    ImgAiCropResponse,
    ImgQrCodeResponse,
)
from .._base import OfficialAccountAPI


class ImageAPI(OfficialAccountAPI):
    """公众号开放能力图片接口."""

    @validate_request
    async def img_ai_crop(
        self,
        *,
        img_url: Optional[str] = None,
        img: Optional[File] = None,
        ratios: Optional[str] = None,
    ) -> ImgAiCropResponse:
        """接口英文名：imgAiCrop.

        该接口用于识别图片主体并获取建议的裁剪区域。

        Args:
            img_url (Optional[str]): 要检测的图片 url，传这个则不用传 img 参数。
            img (Optional[File]): 图片文件，小于2M。
            ratios (Optional[str]): 宽高比。

        Returns:
            ImgAiCropResponse: 包含 results、img_size。

        Notes:
            适用账号：公众号（仅认证）、服务号（仅认证）。
            官方页面：https://developers.weixin.qq.com/doc/subscription/api/openpoc/image/api_imgaicrop.html
            Markdown：https://developers.weixin.qq.com/doc/subscription/api/openpoc/image/api_imgaicrop.md
            服务号页面：https://developers.weixin.qq.com/doc/service/api/openpoc/image/api_imgaicrop.html
            服务号 Markdown：https://developers.weixin.qq.com/doc/service/api/openpoc/image/api_imgaicrop.md
        """
        return await self._image_request(
            "/cv/img/aicrop",
            img,
            params=parse_query(ImageUrlParams, {"img_url": img_url}),
            ratios=ratios,
            result_processor=response_parser(ImgAiCropResponse),
        )

    @validate_request
    async def img_qr_code(
        self,
        *,
        img_url: Optional[str] = None,
        img: Optional[File] = None,
    ) -> ImgQrCodeResponse:
        """接口英文名：imgQrcode.

        该接口用于识别图片中的二维码、条形码等编码并读取其内容。

        Args:
            img_url (Optional[str]): 图片URL地址。
            img (Optional[File]): 图片文件，限制小于 2 M。

        Returns:
            ImgQrCodeResponse: 包含 code_results、img_size。

        Notes:
            适用账号：公众号（仅认证）、服务号（仅认证）。
            官方页面：https://developers.weixin.qq.com/doc/subscription/api/openpoc/image/api_imgqrcode.html
            Markdown：https://developers.weixin.qq.com/doc/subscription/api/openpoc/image/api_imgqrcode.md
            服务号页面：https://developers.weixin.qq.com/doc/service/api/openpoc/image/api_imgqrcode.html
            服务号 Markdown：https://developers.weixin.qq.com/doc/service/api/openpoc/image/api_imgqrcode.md
        """
        return await self._image_request(
            "/cv/img/qrcode",
            img,
            params=parse_query(ImageUrlParams, {"img_url": img_url}),
            result_processor=response_parser(ImgQrCodeResponse),
        )
