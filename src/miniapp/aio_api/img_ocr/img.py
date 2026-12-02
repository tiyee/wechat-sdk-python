# Generated from src/miniapp/api/img_ocr/img.py by tools/generate_aio_api.py.
from typing import Optional

from wechat_sdk.core.request import File, fields, parse_query, validate_request
from wechat_sdk.core.responses import response_parser
from wechat_sdk.miniapp.aio_api._base import MiniAppAPI
from wechat_sdk.miniapp.models.img_ocr.img import (
    ImageUrlParams,
    ImgAiCropResponse,
    ImgQrCodeResponse,
    ImgSuperResolutionResponse,
)


class ImgAPI(MiniAppAPI):
    @validate_request
    async def img_ai_crop(
        self,
        *,
        img_url: Optional[str] = None,
        img: Optional[File] = None,
        ratios: Optional[str] = None,
    ) -> ImgAiCropResponse:
        """接口英文名：imgAiCrop

        该接口用于图片智能裁剪。

        :param img_url: 要检测的图片 url，传这个则不用传 img 参数。
        :type img_url: Optional[str]
        :param img: 图片文件，小于2M。
        :type img: Optional[File]
        :param ratios: 宽高比。
        :type ratios: Optional[str]
        :returns: ImgAiCropResponse 对象，包含 results、img_size。
        :rtype: ImgAiCropResponse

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
        """接口英文名：imgQrcode

        该接口用于二维码/条码识别。

        :param img_url: 图片URL地址。
        :type img_url: Optional[str]
        :param img: 图片文件，限制小于 2 M。
        :type img: Optional[File]
        :returns: ImgQrCodeResponse 对象，包含 code_results、img_size。
        :rtype: ImgQrCodeResponse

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
        """接口英文名：imgsuperresolution

        该接口用于提高图片分辨率。

        :param img_url: 图片链接。
        :type img_url: Optional[str]
        :param img: 图片文件。
        :type img: Optional[File]
        :returns: 包含 media_id 的 ImgSuperResolutionResponse 对象。
        :rtype: ImgSuperResolutionResponse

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
