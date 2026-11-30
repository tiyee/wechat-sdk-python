"""微信公众号 openpoc/image 接口。"""

from typing import Optional

from wechat_sdk.core.request import parse_query, validate_request
from wechat_sdk.core.responses import (
    AccountResponse,
    account_response_parser,
)
from wechat_sdk.official_account.models.openpoc.image import (
    ImageUrlParams,
    ImgAiCropResponse,
    ImgQrCodeResponse,
)

from ....core.request import File
from ...base_api import OfficialAccountAPI


class ImageAPI(OfficialAccountAPI):
    @validate_request
    def imgaicrop(
        self,
        *,
        img_url: Optional[str] = None,
        img: Optional[File] = None,
        ratios: Optional[str] = None,
    ) -> AccountResponse[ImgAiCropResponse]:
        """接口英文名：imgAiCrop

        该接口用于识别图片主体并获取建议的裁剪区域。

        :param img_url: 要检测的图片 url，传这个则不用传 img 参数。
        :type img_url: Optional[str]
        :param img: 图片文件，小于2M。
        :type img: Optional[File]
        :param ratios: 宽高比。
        :type ratios: Optional[str]
        :returns: ImgAiCropResponse 对象，包含 results、img_size。仅返回操作状态时为 StatusResponse。
        :rtype: AccountResponse[ImgAiCropResponse]

        适用账号：公众号（仅认证）、服务号（仅认证）。
        官方页面：https://developers.weixin.qq.com/doc/subscription/api/openpoc/image/api_imgaicrop.html
        Markdown：https://developers.weixin.qq.com/doc/subscription/api/openpoc/image/api_imgaicrop.md
        服务号页面：https://developers.weixin.qq.com/doc/service/api/openpoc/image/api_imgaicrop.html
        服务号 Markdown：https://developers.weixin.qq.com/doc/service/api/openpoc/image/api_imgaicrop.md
        """
        return self._image_request(
            "/cv/img/aicrop",
            img,
            params=parse_query(ImageUrlParams, {"img_url": img_url}),
            ratios=ratios,
            result_processor=account_response_parser(ImgAiCropResponse),
        )

    @validate_request
    def imgqrcode(
        self,
        *,
        img_url: Optional[str] = None,
        img: Optional[File] = None,
    ) -> AccountResponse[ImgQrCodeResponse]:
        """接口英文名：imgQrcode

        该接口用于识别图片中的二维码、条形码等编码并读取其内容。

        :param img_url: 图片URL地址。
        :type img_url: Optional[str]
        :param img: 图片文件，限制小于 2 M。
        :type img: Optional[File]
        :returns: ImgQrCodeResponse 对象，包含 code_results、img_size。仅返回操作状态时为 StatusResponse。
        :rtype: AccountResponse[ImgQrCodeResponse]

        适用账号：公众号（仅认证）、服务号（仅认证）。
        官方页面：https://developers.weixin.qq.com/doc/subscription/api/openpoc/image/api_imgqrcode.html
        Markdown：https://developers.weixin.qq.com/doc/subscription/api/openpoc/image/api_imgqrcode.md
        服务号页面：https://developers.weixin.qq.com/doc/service/api/openpoc/image/api_imgqrcode.html
        服务号 Markdown：https://developers.weixin.qq.com/doc/service/api/openpoc/image/api_imgqrcode.md
        """
        return self._image_request(
            "/cv/img/qrcode",
            img,
            params=parse_query(ImageUrlParams, {"img_url": img_url}),
            result_processor=account_response_parser(ImgQrCodeResponse),
        )
