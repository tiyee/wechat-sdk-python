# Generated from src/official_account/api/open_poc/ocr.py by tools/generate_aio_api.py.
"""微信公众号 open_poc/ocr 接口。"""

from typing import Optional

from ....core.request import (
    File,
    parse_query,
    renamed_keywords,
    validate_request,
)
from ....core.responses import response_parser
from ...models.open_poc.ocr import (
    BankCardOcrResponse,
    BizLicenseOcrResponse,
    CommOcrResponse,
    DrivingLicenseOcrResponse,
    DrivingOcrResponse,
    IdCardOcrParams,
    IdCardOcrResponse,
    ImageUrlParams,
    MenuOcrResponse,
)
from .._base import OfficialAccountAPI


class OCRAPI(OfficialAccountAPI):
    @validate_request
    async def bank_card_ocr(
        self,
        *,
        img_url: Optional[str] = None,
        img: Optional[File] = None,
    ) -> BankCardOcrResponse:
        """接口英文名：bankcardOcr

        该接口用于从银行卡图片中识别卡号等卡面信息。

        :param img_url: 要检测的图片 url，传这个则不用传 img 参数。
        :type img_url: Optional[str]
        :param img: form-data 中媒体文件标识，有filename、filelength、content-type等信息，传这个则不用传 img_url。
        :type img: Optional[File]
        :returns: BankCardOcrResponse 对象中的 number 表示银行卡号。
        :rtype: BankCardOcrResponse

        适用账号：公众号（仅认证）、服务号（仅认证）。
        认证账号基础额度为每日 100 次。
        官方页面：https://developers.weixin.qq.com/doc/subscription/api/openpoc/ocr/api_bankcardocr.html
        Markdown：https://developers.weixin.qq.com/doc/subscription/api/openpoc/ocr/api_bankcardocr.md
        服务号页面：https://developers.weixin.qq.com/doc/service/api/openpoc/ocr/api_bankcardocr.html
        服务号 Markdown：https://developers.weixin.qq.com/doc/service/api/openpoc/ocr/api_bankcardocr.md
        """
        return await self._image_request(
            "/cv/ocr/bankcard",
            img,
            params=parse_query(ImageUrlParams, {"img_url": img_url}),
            result_processor=response_parser(BankCardOcrResponse),
        )

    @validate_request
    async def biz_license_ocr(
        self,
        *,
        img_url: Optional[str] = None,
        img: Optional[File] = None,
    ) -> BizLicenseOcrResponse:
        """接口英文名：bizlicenseOcr

        该接口用于从营业执照图片中识别企业登记信息。

        :param img_url: 要检测的图片 url，传这个则不用传 img 参数。
        :type img_url: Optional[str]
        :param img: form-data 中媒体文件标识，有filename、filelength、content-type等信息，传这个则不用传 img_url。
        :type img: Optional[File]
        :returns: BizLicenseOcrResponse 对象，包含 reg_num、serial、legal_representative、enterprise_name 等字段。
        :rtype: BizLicenseOcrResponse

        适用账号：公众号（仅认证）、服务号（仅认证）。
        认证账号基础额度为每日 100 次。
        官方页面：https://developers.weixin.qq.com/doc/subscription/api/openpoc/ocr/api_bizlicenseocr.html
        Markdown：https://developers.weixin.qq.com/doc/subscription/api/openpoc/ocr/api_bizlicenseocr.md
        服务号页面：https://developers.weixin.qq.com/doc/service/api/openpoc/ocr/api_bizlicenseocr.html
        服务号 Markdown：https://developers.weixin.qq.com/doc/service/api/openpoc/ocr/api_bizlicenseocr.md
        """
        return await self._image_request(
            "/cv/ocr/bizlicense",
            img,
            params=parse_query(ImageUrlParams, {"img_url": img_url}),
            result_processor=response_parser(BizLicenseOcrResponse),
        )

    @validate_request
    async def comm_ocr(
        self,
        *,
        img_url: Optional[str] = None,
        img: Optional[File] = None,
    ) -> CommOcrResponse:
        """接口英文名：commocr

        该接口用于识别图片中的通用印刷体文字。

        :param img_url: 要检测的图片 url，传这个则不用传 img 参数。
        :type img_url: Optional[str]
        :param img: form-data 中媒体文件标识，有filename、filelength、content-type等信息，传这个则不用传 img_url。
        :type img: Optional[File]
        :returns: CommOcrResponse 对象，包含 items、img_size。
        :rtype: CommOcrResponse

        适用账号：公众号（仅认证）、服务号（仅认证）。
        认证账号基础额度为每日 100 次。
        官方页面：https://developers.weixin.qq.com/doc/subscription/api/openpoc/ocr/api_commocr.html
        Markdown：https://developers.weixin.qq.com/doc/subscription/api/openpoc/ocr/api_commocr.md
        服务号页面：https://developers.weixin.qq.com/doc/service/api/openpoc/ocr/api_commocr.html
        服务号 Markdown：https://developers.weixin.qq.com/doc/service/api/openpoc/ocr/api_commocr.md
        """
        return await self._image_request(
            "/cv/ocr/comm",
            img,
            params=parse_query(ImageUrlParams, {"img_url": img_url}),
            result_processor=response_parser(CommOcrResponse),
        )

    @validate_request
    async def driving_license_ocr(
        self,
        *,
        img_url: Optional[str] = None,
        img: Optional[File] = None,
    ) -> DrivingLicenseOcrResponse:
        """接口英文名：drivinglicenseocr

        该接口用于从驾驶证图片中识别驾驶人及证件信息。

        :param img_url: 要检测的图片 url，传这个则不用传 img 参数。
        :type img_url: Optional[str]
        :param img: form-data 中媒体文件标识，有filename、filelength、content-type等信息，传这个则不用传 img_url。
        :type img: Optional[File]
        :returns: DrivingLicenseOcrResponse 对象，包含 id_num、name、sex、address 等字段。
        :rtype: DrivingLicenseOcrResponse

        适用账号：公众号（仅认证）、服务号（仅认证）。
        认证账号基础额度为每日 100 次。
        官方页面：https://developers.weixin.qq.com/doc/subscription/api/openpoc/ocr/api_drivinglicenseocr.html
        Markdown：https://developers.weixin.qq.com/doc/subscription/api/openpoc/ocr/api_drivinglicenseocr.md
        服务号页面：https://developers.weixin.qq.com/doc/service/api/openpoc/ocr/api_drivinglicenseocr.html
        服务号 Markdown：https://developers.weixin.qq.com/doc/service/api/openpoc/ocr/api_drivinglicenseocr.md
        """
        return await self._image_request(
            "/cv/ocr/drivinglicense",
            img,
            params=parse_query(ImageUrlParams, {"img_url": img_url}),
            result_processor=response_parser(DrivingLicenseOcrResponse),
        )

    @validate_request
    async def driving_ocr(
        self,
        *,
        img_url: Optional[str] = None,
        img: Optional[File] = None,
    ) -> DrivingOcrResponse:
        """接口英文名：drivingocr

        该接口用于从机动车行驶证图片中识别车辆及证件信息。

        :param img_url: 要检测的图片 url，传这个则不用传 img 参数。
        :type img_url: Optional[str]
        :param img: form-data 中媒体文件标识，有filename、filelength、content-type等信息，传这个则不用传 img_url。
        :type img: Optional[File]
        :returns: DrivingOcrResponse 对象，包含 plate_num、vehicle_type、owner、addr 等字段。
        :rtype: DrivingOcrResponse

        适用账号：公众号（仅认证）、服务号（仅认证）。
        认证账号基础额度为每日 100 次。
        官方页面：https://developers.weixin.qq.com/doc/subscription/api/openpoc/ocr/api_drivingocr.html
        Markdown：https://developers.weixin.qq.com/doc/subscription/api/openpoc/ocr/api_drivingocr.md
        服务号页面：https://developers.weixin.qq.com/doc/service/api/openpoc/ocr/api_drivingocr.html
        服务号 Markdown：https://developers.weixin.qq.com/doc/service/api/openpoc/ocr/api_drivingocr.md
        """
        return await self._image_request(
            "/cv/ocr/driving",
            img,
            params=parse_query(ImageUrlParams, {"img_url": img_url}),
            result_processor=response_parser(DrivingOcrResponse),
        )

    @renamed_keywords(type="business_type")
    @validate_request
    async def id_card_ocr(
        self,
        *,
        img_url: Optional[str] = None,
        business_type: Optional[str] = None,
        img: Optional[File] = None,
    ) -> IdCardOcrResponse:
        """接口英文名：idcardOcr

        该接口用于识别身份证正面或反面的证件信息。

        :param img_url: 要检测的图片 url，传这个则不用传 img 参数。
        :type img_url: Optional[str]
        :param business_type: 业务类型。
        :type business_type: Optional[str]
        :param img: form-data 中媒体文件标识，有filename、filelength、content-type等信息，传这个则不用传 img_url。
        :type img: Optional[File]
        :returns: IdCardOcrResponse 对象，包含 type、name、id、valid_date 等字段。
        :rtype: IdCardOcrResponse

        适用账号：公众号（仅认证）、服务号（仅认证）。
        认证账号基础额度为每日 100 次。
        官方页面：https://developers.weixin.qq.com/doc/subscription/api/openpoc/ocr/api_idcardocr.html
        Markdown：https://developers.weixin.qq.com/doc/subscription/api/openpoc/ocr/api_idcardocr.md
        服务号页面：https://developers.weixin.qq.com/doc/service/api/openpoc/ocr/api_idcardocr.html
        服务号 Markdown：https://developers.weixin.qq.com/doc/service/api/openpoc/ocr/api_idcardocr.md
        """
        return await self._image_request(
            "/cv/ocr/idcard",
            img,
            params=parse_query(
                IdCardOcrParams, {"img_url": img_url, "type": business_type}
            ),
            result_processor=response_parser(IdCardOcrResponse),
        )

    @validate_request
    async def menu_ocr(
        self,
        *,
        img_url: Optional[str] = None,
        img: Optional[File] = None,
    ) -> MenuOcrResponse:
        """接口英文名：menuOcr

        该接口用于识别纸质菜单图片中的菜品信息。

        :param img_url: 要检测的图片 url，传这个则不用传 img 参数。
        :type img_url: Optional[str]
        :param img: 图片文件，文件大小限制：小于2M。
        :type img: Optional[File]
        :returns: MenuOcrResponse 对象中的 content 表示识别的信息。
        :rtype: MenuOcrResponse

        适用账号：公众号（仅认证）、服务号（仅认证）。
        官方暂不支持购买额外额度。
        官方页面：https://developers.weixin.qq.com/doc/subscription/api/openpoc/ocr/api_menuocr.html
        Markdown：https://developers.weixin.qq.com/doc/subscription/api/openpoc/ocr/api_menuocr.md
        服务号页面：https://developers.weixin.qq.com/doc/service/api/openpoc/ocr/api_menuocr.html
        服务号 Markdown：https://developers.weixin.qq.com/doc/service/api/openpoc/ocr/api_menuocr.md
        """
        return await self._image_request(
            "/cv/ocr/menu",
            img,
            params=parse_query(ImageUrlParams, {"img_url": img_url}),
            result_processor=response_parser(MenuOcrResponse),
        )
