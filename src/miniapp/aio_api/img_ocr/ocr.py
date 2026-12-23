# Generated from src/miniapp/api/img_ocr/ocr.py by tools/generate_aio_api.py.
"""小程序图像识别文字识别接口."""

from typing import Optional

from ....core.request import File, fields, parse_query, validate_request
from ....core.responses import response_parser
from ...models.img_ocr.ocr import (
    BankCardOcrResponse,
    BizLicenseOcrResponse,
    CommOcrResponse,
    DrivingLicenseOcrResponse,
    DrivingOcrResponse,
    IdCardOcrResponse,
    ImageUrlParams,
)
from .._base import MiniAppAPI


class OcrAPI(MiniAppAPI):
    """小程序图像识别文字识别接口."""

    @validate_request
    async def bank_card_ocr(
        self,
        img: Optional[File] = None,
        *,
        img_url: Optional[str] = None,
    ) -> BankCardOcrResponse:
        """接口英文名：bankcardOcr.

        该接口用于银行卡识别。

        Args:
            img (Optional[File]): form-data 中媒体文件标识，有filename、filelength、content-type等信息，传这个则不用传 img_url。
            img_url (Optional[str]): 要检测的图片 url，传这个则不用传 img 参数。

        Returns:
            BankCardOcrResponse: number 表示银行卡号。

        Notes:
            适用账号：小程序、公众号（仅认证）、服务号（仅认证）。
            调用凭据：access_token 或 authorizer_access_token。
            官方页面：https://developers.weixin.qq.com/miniprogram/dev/server/API/img-ocr/ocr/api_bankcardocr.html
            Markdown：https://developers.weixin.qq.com/miniprogram/dev/server/API/img-ocr/ocr/api_bankcardocr.md
        """
        if img is None and img_url is None:
            raise ValueError("Supply img or img_url")
        return await self._multipart(
            "/cv/ocr/bankcard",
            fields(img=img),
            fields(),
            parse_query(ImageUrlParams, {"img_url": img_url}),
            result_processor=response_parser(BankCardOcrResponse),
        )

    @validate_request
    async def biz_license_ocr(
        self,
        img: Optional[File] = None,
        *,
        img_url: Optional[str] = None,
    ) -> BizLicenseOcrResponse:
        """接口英文名：bizlicenseOcr.

        该接口用于营业执照识别。

        Args:
            img (Optional[File]): form-data 中媒体文件标识，有filename、filelength、content-type等信息，传这个则不用传 img_url。
            img_url (Optional[str]): 要检测的图片 url，传这个则不用传 img 参数。

        Returns:
            BizLicenseOcrResponse: 包含 reg_num、serial、legal_representative、enterprise_name 等字段。

        Notes:
            适用账号：小程序、公众号（仅认证）、服务号（仅认证）。
            调用凭据：access_token 或 authorizer_access_token。
            官方页面：https://developers.weixin.qq.com/miniprogram/dev/server/API/img-ocr/ocr/api_bizlicenseocr.html
            Markdown：https://developers.weixin.qq.com/miniprogram/dev/server/API/img-ocr/ocr/api_bizlicenseocr.md
        """
        if img is None and img_url is None:
            raise ValueError("Supply img or img_url")
        return await self._multipart(
            "/cv/ocr/bizlicense",
            fields(img=img),
            fields(),
            parse_query(ImageUrlParams, {"img_url": img_url}),
            result_processor=response_parser(BizLicenseOcrResponse),
        )

    @validate_request
    async def comm_ocr(
        self,
        *,
        img_url: Optional[str] = None,
        img: Optional[File] = None,
    ) -> CommOcrResponse:
        """接口英文名：commocr.

        该接口用于通用印刷体识别。

        Args:
            img_url (Optional[str]): 要检测的图片 url，传这个则不用传 img 参数。
            img (Optional[File]): form-data 中媒体文件标识，有filename、filelength、content-type等信息，传这个则不用传 img_url。

        Returns:
            CommOcrResponse: 包含 items、img_size。

        Notes:
            适用账号：小程序、公众号（仅认证）、服务号（仅认证）。
            调用凭据：access_token 或 authorizer_access_token。
            官方页面：https://developers.weixin.qq.com/miniprogram/dev/server/API/img-ocr/ocr/api_commocr.html
            Markdown：https://developers.weixin.qq.com/miniprogram/dev/server/API/img-ocr/ocr/api_commocr.md
        """
        if img is None and img_url is None:
            raise ValueError("Supply img or img_url")
        return await self._multipart(
            "/cv/ocr/comm",
            fields(img=img),
            fields(),
            parse_query(ImageUrlParams, {"img_url": img_url}),
            result_processor=response_parser(CommOcrResponse),
        )

    @validate_request
    async def driving_license_ocr(
        self,
        img: Optional[File] = None,
        *,
        img_url: Optional[str] = None,
    ) -> DrivingLicenseOcrResponse:
        """接口英文名：drivinglicenseocr.

        该接口用于驾驶证识别。

        Args:
            img (Optional[File]): form-data 中媒体文件标识，有filename、filelength、content-type等信息，传这个则不用传 img_url。
            img_url (Optional[str]): 要检测的图片 url，传这个则不用传 img 参数。

        Returns:
            DrivingLicenseOcrResponse: 包含 id_num、name、sex、address 等字段。

        Notes:
            适用账号：小程序、公众号（仅认证）、服务号（仅认证）。
            调用凭据：access_token 或 authorizer_access_token。
            官方页面：https://developers.weixin.qq.com/miniprogram/dev/server/API/img-ocr/ocr/api_drivinglicenseocr.html
            Markdown：https://developers.weixin.qq.com/miniprogram/dev/server/API/img-ocr/ocr/api_drivinglicenseocr.md
        """
        if img is None and img_url is None:
            raise ValueError("Supply img or img_url")
        return await self._multipart(
            "/cv/ocr/drivinglicense",
            fields(img=img),
            fields(),
            parse_query(ImageUrlParams, {"img_url": img_url}),
            result_processor=response_parser(DrivingLicenseOcrResponse),
        )

    @validate_request
    async def driving_ocr(
        self,
        img: Optional[File] = None,
        *,
        img_url: Optional[str] = None,
    ) -> DrivingOcrResponse:
        """接口英文名：drivingocr.

        该接口用于行驶证识别。

        Args:
            img (Optional[File]): form-data 中媒体文件标识，有filename、filelength、content-type等信息，传这个则不用传 img_url。
            img_url (Optional[str]): 要检测的图片 url，传这个则不用传 img 参数。

        Returns:
            DrivingOcrResponse: 包含 plate_num、vehicle_type、owner、addr 等字段。

        Notes:
            适用账号：小程序、公众号（仅认证）、服务号（仅认证）。
            调用凭据：access_token 或 authorizer_access_token。
            官方页面：https://developers.weixin.qq.com/miniprogram/dev/server/API/img-ocr/ocr/api_drivingocr.html
            Markdown：https://developers.weixin.qq.com/miniprogram/dev/server/API/img-ocr/ocr/api_drivingocr.md
        """
        if img is None and img_url is None:
            raise ValueError("Supply img or img_url")
        return await self._multipart(
            "/cv/ocr/driving",
            fields(img=img),
            fields(),
            parse_query(ImageUrlParams, {"img_url": img_url}),
            result_processor=response_parser(DrivingOcrResponse),
        )

    @validate_request
    async def id_card_ocr(
        self,
        *,
        img_url: Optional[str] = None,
        img: Optional[File] = None,
    ) -> IdCardOcrResponse:
        """接口英文名：idcardOcr.

        该接口用于身份证识别。

        Args:
            img_url (Optional[str]): 要检测的图片 url，传这个则不用传 img 参数。
            img (Optional[File]): form-data 中媒体文件标识，有filename、filelength、content-type等信息，传这个则不用传 img_url。

        Returns:
            IdCardOcrResponse: 包含 type、name、id、valid_date 等字段。

        Notes:
            适用账号：小程序、公众号（仅认证）、服务号（仅认证）。
            调用凭据：access_token 或 authorizer_access_token。
            官方页面：https://developers.weixin.qq.com/miniprogram/dev/server/API/img-ocr/ocr/api_idcardocr.html
            Markdown：https://developers.weixin.qq.com/miniprogram/dev/server/API/img-ocr/ocr/api_idcardocr.md
        """
        if img is None and img_url is None:
            raise ValueError("Supply img or img_url")
        return await self._multipart(
            "/cv/ocr/idcard",
            fields(img=img),
            fields(),
            parse_query(ImageUrlParams, {"img_url": img_url}),
            result_processor=response_parser(IdCardOcrResponse),
        )
