"""微信公众号 openpoc/ocr 接口。"""

from typing import Optional

from wechat_sdk.core.request import parse_query, validate_request
from wechat_sdk.core.responses import (
    AccountResponse,
    account_response_parser,
)
from wechat_sdk.official_account.models.openpoc.ocr import (
    BankCardOcrResponse,
    BizLicenseOcrResponse,
    CommocrResponse,
    DrivinglicenseocrResponse,
    DrivingocrResponse,
    IdcardOcrParams,
    IdCardOcrResponse,
    ImageUrlParams,
    MenuOcrResponse,
)

from ....core.request import File
from ...base_api import OfficialAccountAPI


class OCRAPI(OfficialAccountAPI):
    @validate_request
    def bankcardocr(
        self,
        *,
        img_url: Optional[str] = None,
        img: Optional[File] = None,
    ) -> AccountResponse[BankCardOcrResponse]:
        """接口英文名：bankcardOcr

        该接口用于从银行卡图片中识别卡号等卡面信息。

        :param img_url: 要检测的图片 url，传这个则不用传 img 参数。
        :type img_url: Optional[str]
        :param img: form-data 中媒体文件标识，有filename、filelength、content-type等信息，传这个则不用传 img_url。
        :type img: Optional[File]
        :returns: BankCardOcrResponse 对象中的 number 表示银行卡号。仅返回操作状态时为 StatusResponse。
        :rtype: AccountResponse[BankCardOcrResponse]

        适用账号：公众号（仅认证）、服务号（仅认证）。
        认证账号基础额度为每日 100 次。
        官方页面：https://developers.weixin.qq.com/doc/subscription/api/openpoc/ocr/api_bankcardocr.html
        Markdown：https://developers.weixin.qq.com/doc/subscription/api/openpoc/ocr/api_bankcardocr.md
        服务号页面：https://developers.weixin.qq.com/doc/service/api/openpoc/ocr/api_bankcardocr.html
        服务号 Markdown：https://developers.weixin.qq.com/doc/service/api/openpoc/ocr/api_bankcardocr.md
        """
        return self._image_request(
            "/cv/ocr/bankcard",
            img,
            params=parse_query(ImageUrlParams, {"img_url": img_url}),
            result_processor=account_response_parser(BankCardOcrResponse),
        )

    @validate_request
    def bizlicenseocr(
        self,
        *,
        img_url: Optional[str] = None,
        img: Optional[File] = None,
    ) -> AccountResponse[BizLicenseOcrResponse]:
        """接口英文名：bizlicenseOcr

        该接口用于从营业执照图片中识别企业登记信息。

        :param img_url: 要检测的图片 url，传这个则不用传 img 参数。
        :type img_url: Optional[str]
        :param img: form-data 中媒体文件标识，有filename、filelength、content-type等信息，传这个则不用传 img_url。
        :type img: Optional[File]
        :returns: BizLicenseOcrResponse 对象，包含 reg_num、serial、legal_representative、enterprise_name 等字段。仅返回操作状态时为 StatusResponse。
        :rtype: AccountResponse[BizLicenseOcrResponse]

        适用账号：公众号（仅认证）、服务号（仅认证）。
        认证账号基础额度为每日 100 次。
        官方页面：https://developers.weixin.qq.com/doc/subscription/api/openpoc/ocr/api_bizlicenseocr.html
        Markdown：https://developers.weixin.qq.com/doc/subscription/api/openpoc/ocr/api_bizlicenseocr.md
        服务号页面：https://developers.weixin.qq.com/doc/service/api/openpoc/ocr/api_bizlicenseocr.html
        服务号 Markdown：https://developers.weixin.qq.com/doc/service/api/openpoc/ocr/api_bizlicenseocr.md
        """
        return self._image_request(
            "/cv/ocr/bizlicense",
            img,
            params=parse_query(ImageUrlParams, {"img_url": img_url}),
            result_processor=account_response_parser(BizLicenseOcrResponse),
        )

    @validate_request
    def commocr(
        self,
        *,
        img_url: Optional[str] = None,
        img: Optional[File] = None,
    ) -> AccountResponse[CommocrResponse]:
        """接口英文名：commocr

        该接口用于识别图片中的通用印刷体文字。

        :param img_url: 要检测的图片 url，传这个则不用传 img 参数。
        :type img_url: Optional[str]
        :param img: form-data 中媒体文件标识，有filename、filelength、content-type等信息，传这个则不用传 img_url。
        :type img: Optional[File]
        :returns: CommocrResponse 对象，包含 items、img_size。仅返回操作状态时为 StatusResponse。
        :rtype: AccountResponse[CommocrResponse]

        适用账号：公众号（仅认证）、服务号（仅认证）。
        认证账号基础额度为每日 100 次。
        官方页面：https://developers.weixin.qq.com/doc/subscription/api/openpoc/ocr/api_commocr.html
        Markdown：https://developers.weixin.qq.com/doc/subscription/api/openpoc/ocr/api_commocr.md
        服务号页面：https://developers.weixin.qq.com/doc/service/api/openpoc/ocr/api_commocr.html
        服务号 Markdown：https://developers.weixin.qq.com/doc/service/api/openpoc/ocr/api_commocr.md
        """
        return self._image_request(
            "/cv/ocr/comm",
            img,
            params=parse_query(ImageUrlParams, {"img_url": img_url}),
            result_processor=account_response_parser(CommocrResponse),
        )

    @validate_request
    def drivinglicenseocr(
        self,
        *,
        img_url: Optional[str] = None,
        img: Optional[File] = None,
    ) -> AccountResponse[DrivinglicenseocrResponse]:
        """接口英文名：drivinglicenseocr

        该接口用于从驾驶证图片中识别驾驶人及证件信息。

        :param img_url: 要检测的图片 url，传这个则不用传 img 参数。
        :type img_url: Optional[str]
        :param img: form-data 中媒体文件标识，有filename、filelength、content-type等信息，传这个则不用传 img_url。
        :type img: Optional[File]
        :returns: DrivinglicenseocrResponse 对象，包含 id_num、name、sex、address 等字段。仅返回操作状态时为 StatusResponse。
        :rtype: AccountResponse[DrivinglicenseocrResponse]

        适用账号：公众号（仅认证）、服务号（仅认证）。
        认证账号基础额度为每日 100 次。
        官方页面：https://developers.weixin.qq.com/doc/subscription/api/openpoc/ocr/api_drivinglicenseocr.html
        Markdown：https://developers.weixin.qq.com/doc/subscription/api/openpoc/ocr/api_drivinglicenseocr.md
        服务号页面：https://developers.weixin.qq.com/doc/service/api/openpoc/ocr/api_drivinglicenseocr.html
        服务号 Markdown：https://developers.weixin.qq.com/doc/service/api/openpoc/ocr/api_drivinglicenseocr.md
        """
        return self._image_request(
            "/cv/ocr/drivinglicense",
            img,
            params=parse_query(ImageUrlParams, {"img_url": img_url}),
            result_processor=account_response_parser(DrivinglicenseocrResponse),
        )

    @validate_request
    def drivingocr(
        self,
        *,
        img_url: Optional[str] = None,
        img: Optional[File] = None,
    ) -> AccountResponse[DrivingocrResponse]:
        """接口英文名：drivingocr

        该接口用于从机动车行驶证图片中识别车辆及证件信息。

        :param img_url: 要检测的图片 url，传这个则不用传 img 参数。
        :type img_url: Optional[str]
        :param img: form-data 中媒体文件标识，有filename、filelength、content-type等信息，传这个则不用传 img_url。
        :type img: Optional[File]
        :returns: DrivingocrResponse 对象，包含 plate_num、vehicle_type、owner、addr 等字段。仅返回操作状态时为 StatusResponse。
        :rtype: AccountResponse[DrivingocrResponse]

        适用账号：公众号（仅认证）、服务号（仅认证）。
        认证账号基础额度为每日 100 次。
        官方页面：https://developers.weixin.qq.com/doc/subscription/api/openpoc/ocr/api_drivingocr.html
        Markdown：https://developers.weixin.qq.com/doc/subscription/api/openpoc/ocr/api_drivingocr.md
        服务号页面：https://developers.weixin.qq.com/doc/service/api/openpoc/ocr/api_drivingocr.html
        服务号 Markdown：https://developers.weixin.qq.com/doc/service/api/openpoc/ocr/api_drivingocr.md
        """
        return self._image_request(
            "/cv/ocr/driving",
            img,
            params=parse_query(ImageUrlParams, {"img_url": img_url}),
            result_processor=account_response_parser(DrivingocrResponse),
        )

    @validate_request
    def idcardocr(
        self,
        *,
        img_url: Optional[str] = None,
        type: Optional[str] = None,
        img: Optional[File] = None,
    ) -> AccountResponse[IdCardOcrResponse]:
        """接口英文名：idcardOcr

        该接口用于识别身份证正面或反面的证件信息。

        :param img_url: 要检测的图片 url，传这个则不用传 img 参数。
        :type img_url: Optional[str]
        :param type: 业务类型。
        :type type: Optional[str]
        :param img: form-data 中媒体文件标识，有filename、filelength、content-type等信息，传这个则不用传 img_url。
        :type img: Optional[File]
        :returns: IdCardOcrResponse 对象，包含 type、name、id、valid_date 等字段。仅返回操作状态时为 StatusResponse。
        :rtype: AccountResponse[IdCardOcrResponse]

        适用账号：公众号（仅认证）、服务号（仅认证）。
        认证账号基础额度为每日 100 次。
        官方页面：https://developers.weixin.qq.com/doc/subscription/api/openpoc/ocr/api_idcardocr.html
        Markdown：https://developers.weixin.qq.com/doc/subscription/api/openpoc/ocr/api_idcardocr.md
        服务号页面：https://developers.weixin.qq.com/doc/service/api/openpoc/ocr/api_idcardocr.html
        服务号 Markdown：https://developers.weixin.qq.com/doc/service/api/openpoc/ocr/api_idcardocr.md
        """
        return self._image_request(
            "/cv/ocr/idcard",
            img,
            params=parse_query(IdcardOcrParams, {"img_url": img_url, "type": type}),
            result_processor=account_response_parser(IdCardOcrResponse),
        )

    @validate_request
    def menuocr(
        self,
        *,
        img_url: Optional[str] = None,
        img: Optional[File] = None,
    ) -> AccountResponse[MenuOcrResponse]:
        """接口英文名：menuOcr

        该接口用于识别纸质菜单图片中的菜品信息。

        :param img_url: 要检测的图片 url，传这个则不用传 img 参数。
        :type img_url: Optional[str]
        :param img: 图片文件，文件大小限制：小于2M。
        :type img: Optional[File]
        :returns: MenuOcrResponse 对象中的 content 表示识别的信息。仅返回操作状态时为 StatusResponse。
        :rtype: AccountResponse[MenuOcrResponse]

        适用账号：公众号（仅认证）、服务号（仅认证）。
        官方暂不支持购买额外额度。
        官方页面：https://developers.weixin.qq.com/doc/subscription/api/openpoc/ocr/api_menuocr.html
        Markdown：https://developers.weixin.qq.com/doc/subscription/api/openpoc/ocr/api_menuocr.md
        服务号页面：https://developers.weixin.qq.com/doc/service/api/openpoc/ocr/api_menuocr.html
        服务号 Markdown：https://developers.weixin.qq.com/doc/service/api/openpoc/ocr/api_menuocr.md
        """
        return self._image_request(
            "/cv/ocr/menu",
            img,
            params=parse_query(ImageUrlParams, {"img_url": img_url}),
            result_processor=account_response_parser(MenuOcrResponse),
        )
