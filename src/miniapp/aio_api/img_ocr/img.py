# Generated from src/miniapp/api/img_ocr/img.py by tools/generate_aio_api.py.
"""小程序图像识别图片处理接口."""

from typing import Optional

from ....core.request import File, fields, parse_query, validate_request
from ....core.responses import response_parser
from ...models.img_ocr.img import (
    ImageUrlParams,
    ImgAiCropResponse,
    ImgQrCodeResponse,
    ImgSuperResolutionResponse,
)
from .._base import MiniAppAPI


class ImgAPI(MiniAppAPI):
    """小程序图像识别图片处理接口."""

    @validate_request
    async def img_ai_crop(
        self,
        *,
        img_url: Optional[str] = None,
        img: Optional[File] = None,
        ratios: Optional[str] = None,
    ) -> ImgAiCropResponse:
        """接口英文名：imgAiCrop.

        该接口用于图片智能裁剪。

        Args:
            img_url (Optional[str]): 要检测的图片 url，传这个则不用传 img 参数。
            img (Optional[File]): 图片文件，小于2M。
            ratios (Optional[str]): 宽高比。

        Returns:
            ImgAiCropResponse: 包含 results、img_size。

        Notes:
            适用账号：小程序、公众号（仅认证）、服务号（仅认证）。
            调用凭据：access_token 或 authorizer_access_token。
            官方页面：https://developers.weixin.qq.com/miniprogram/dev/server/API/img-ocr/img/api_imgaicrop.html
            Markdown：https://developers.weixin.qq.com/miniprogram/dev/server/API/img-ocr/img/api_imgaicrop.md
        """
        if img is None and img_url is None:
            raise ValueError("Supply img or img_url")
        return await self._multipart(
            "/cv/img/aicrop",
            fields(img=img),
            fields(ratios=ratios),
            parse_query(ImageUrlParams, {"img_url": img_url}),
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

        该接口用于二维码/条码识别。

        Args:
            img_url (Optional[str]): 图片URL地址。
            img (Optional[File]): 图片文件，限制小于 2 M。

        Returns:
            ImgQrCodeResponse: 包含 code_results、img_size。

        Notes:
            适用账号：小程序、公众号（仅认证）、服务号（仅认证）。
            调用凭据：access_token 或 authorizer_access_token。
            官方页面：https://developers.weixin.qq.com/miniprogram/dev/server/API/img-ocr/img/api_imgqrcode.html
            Markdown：https://developers.weixin.qq.com/miniprogram/dev/server/API/img-ocr/img/api_imgqrcode.md
        """
        if img is None and img_url is None:
            raise ValueError("Supply img or img_url")
        return await self._multipart(
            "/cv/img/qrcode",
            fields(img=img),
            fields(),
            parse_query(ImageUrlParams, {"img_url": img_url}),
            result_processor=response_parser(ImgQrCodeResponse),
        )

    @validate_request
    async def img_super_resolution(
        self,
        *,
        img_url: Optional[str] = None,
        img: Optional[File] = None,
    ) -> ImgSuperResolutionResponse:
        """接口英文名：imgsuperresolution.

        该接口用于提高图片分辨率。

        Args:
            img_url (Optional[str]): 图片链接。
            img (Optional[File]): 图片文件。

        Returns:
            ImgSuperResolutionResponse: 包含 media_id 的 ImgSuperResolutionResponse 对象。

        Notes:
            适用账号：小程序、公众号（仅认证）、服务号（仅认证）。
            调用凭据：access_token 或 authorizer_access_token。
            官方页面：https://developers.weixin.qq.com/miniprogram/dev/server/API/img-ocr/img/api_imgsuperresolution.html
            Markdown：https://developers.weixin.qq.com/miniprogram/dev/server/API/img-ocr/img/api_imgsuperresolution.md
        """
        if img is None and img_url is None:
            raise ValueError("Supply img or img_url")
        return await self._multipart(
            "/cv/img/superresolution",
            fields(img=img),
            fields(),
            parse_query(ImageUrlParams, {"img_url": img_url}),
            result_processor=response_parser(ImgSuperResolutionResponse),
        )
