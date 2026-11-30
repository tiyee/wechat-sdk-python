from typing import Optional

from wechat_sdk.core.request import File, fields, parse_query, validate_request
from wechat_sdk.core.responses import (
    AccountResponse,
    account_response_parser,
)
from wechat_sdk.miniapp.base_api import MiniAppAPI
from wechat_sdk.miniapp.models.img_ocr.ocr import (
    BankCardOcrResponse,
    BizLicenseOcrResponse,
    CommocrResponse,
    DrivinglicenseocrResponse,
    DrivingocrResponse,
    IdCardOcrResponse,
    ImageUrlParams,
)


class OcrAPI(MiniAppAPI):
    @validate_request
    def bankcardocr(
        self,
        img: File,
        *,
        img_url: Optional[str] = None,
    ) -> AccountResponse[BankCardOcrResponse]:
        """接口英文名：bankcardOcr

        该接口用于银行卡识别。

        :param img: form-data 中媒体文件标识，有filename、filelength、content-type等信息，传这个则不用传 img_url。
        :type img: File
        :param img_url: 要检测的图片 url，传这个则不用传 img 参数。
        :type img_url: Optional[str]
        :returns: BankCardOcrResponse 对象中的 number 表示银行卡号。仅返回操作状态时为 StatusResponse。
        :rtype: AccountResponse[BankCardOcrResponse]

        适用账号：小程序、公众号（仅认证）、服务号（仅认证）。
        调用凭据：access_token 或 authorizer_access_token。
        官方页面：https://developers.weixin.qq.com/miniprogram/dev/server/API/img-ocr/ocr/api_bankcardocr.html
        Markdown：https://developers.weixin.qq.com/miniprogram/dev/server/API/img-ocr/ocr/api_bankcardocr.md
        """
        if img is None and img_url is None:
            raise ValueError("Supply img or img_url")
        return self._multipart(
            "/cv/ocr/bankcard",
            fields(img=img),
            fields(),
            parse_query(ImageUrlParams, {"img_url": img_url}),
            result_processor=account_response_parser(BankCardOcrResponse),
        )

    @validate_request
    def bizlicenseocr(
        self,
        img: File,
        *,
        img_url: Optional[str] = None,
    ) -> AccountResponse[BizLicenseOcrResponse]:
        """接口英文名：bizlicenseOcr

        该接口用于营业执照识别。

        :param img: form-data 中媒体文件标识，有filename、filelength、content-type等信息，传这个则不用传 img_url。
        :type img: File
        :param img_url: 要检测的图片 url，传这个则不用传 img 参数。
        :type img_url: Optional[str]
        :returns: BizLicenseOcrResponse 对象，包含 reg_num、serial、legal_representative、enterprise_name 等字段。仅返回操作状态时为 StatusResponse。
        :rtype: AccountResponse[BizLicenseOcrResponse]

        适用账号：小程序、公众号（仅认证）、服务号（仅认证）。
        调用凭据：access_token 或 authorizer_access_token。
        官方页面：https://developers.weixin.qq.com/miniprogram/dev/server/API/img-ocr/ocr/api_bizlicenseocr.html
        Markdown：https://developers.weixin.qq.com/miniprogram/dev/server/API/img-ocr/ocr/api_bizlicenseocr.md
        """
        if img is None and img_url is None:
            raise ValueError("Supply img or img_url")
        return self._multipart(
            "/cv/ocr/bizlicense",
            fields(img=img),
            fields(),
            parse_query(ImageUrlParams, {"img_url": img_url}),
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

        该接口用于通用印刷体识别。

        :param img_url: 要检测的图片 url，传这个则不用传 img 参数。
        :type img_url: Optional[str]
        :param img: form-data 中媒体文件标识，有filename、filelength、content-type等信息，传这个则不用传 img_url。
        :type img: Optional[File]
        :returns: CommocrResponse 对象，包含 items、img_size。仅返回操作状态时为 StatusResponse。
        :rtype: AccountResponse[CommocrResponse]

        适用账号：小程序、公众号（仅认证）、服务号（仅认证）。
        调用凭据：access_token 或 authorizer_access_token。
        官方页面：https://developers.weixin.qq.com/miniprogram/dev/server/API/img-ocr/ocr/api_commocr.html
        Markdown：https://developers.weixin.qq.com/miniprogram/dev/server/API/img-ocr/ocr/api_commocr.md
        """
        if img is None and img_url is None:
            raise ValueError("Supply img or img_url")
        return self._multipart(
            "/cv/ocr/comm",
            fields(img=img),
            fields(),
            parse_query(ImageUrlParams, {"img_url": img_url}),
            result_processor=account_response_parser(CommocrResponse),
        )

    @validate_request
    def drivinglicenseocr(
        self,
        img: File,
        *,
        img_url: Optional[str] = None,
    ) -> AccountResponse[DrivinglicenseocrResponse]:
        """接口英文名：drivinglicenseocr

        该接口用于驾驶证识别。

        :param img: form-data 中媒体文件标识，有filename、filelength、content-type等信息，传这个则不用传 img_url。
        :type img: File
        :param img_url: 要检测的图片 url，传这个则不用传 img 参数。
        :type img_url: Optional[str]
        :returns: DrivinglicenseocrResponse 对象，包含 id_num、name、sex、address 等字段。仅返回操作状态时为 StatusResponse。
        :rtype: AccountResponse[DrivinglicenseocrResponse]

        适用账号：小程序、公众号（仅认证）、服务号（仅认证）。
        调用凭据：access_token 或 authorizer_access_token。
        官方页面：https://developers.weixin.qq.com/miniprogram/dev/server/API/img-ocr/ocr/api_drivinglicenseocr.html
        Markdown：https://developers.weixin.qq.com/miniprogram/dev/server/API/img-ocr/ocr/api_drivinglicenseocr.md
        """
        if img is None and img_url is None:
            raise ValueError("Supply img or img_url")
        return self._multipart(
            "/cv/ocr/drivinglicense",
            fields(img=img),
            fields(),
            parse_query(ImageUrlParams, {"img_url": img_url}),
            result_processor=account_response_parser(DrivinglicenseocrResponse),
        )

    @validate_request
    def drivingocr(
        self,
        img: File,
        *,
        img_url: Optional[str] = None,
    ) -> AccountResponse[DrivingocrResponse]:
        """接口英文名：drivingocr

        该接口用于行驶证识别。

        :param img: form-data 中媒体文件标识，有filename、filelength、content-type等信息，传这个则不用传 img_url。
        :type img: File
        :param img_url: 要检测的图片 url，传这个则不用传 img 参数。
        :type img_url: Optional[str]
        :returns: DrivingocrResponse 对象，包含 plate_num、vehicle_type、owner、addr 等字段。仅返回操作状态时为 StatusResponse。
        :rtype: AccountResponse[DrivingocrResponse]

        适用账号：小程序、公众号（仅认证）、服务号（仅认证）。
        调用凭据：access_token 或 authorizer_access_token。
        官方页面：https://developers.weixin.qq.com/miniprogram/dev/server/API/img-ocr/ocr/api_drivingocr.html
        Markdown：https://developers.weixin.qq.com/miniprogram/dev/server/API/img-ocr/ocr/api_drivingocr.md
        """
        if img is None and img_url is None:
            raise ValueError("Supply img or img_url")
        return self._multipart(
            "/cv/ocr/driving",
            fields(img=img),
            fields(),
            parse_query(ImageUrlParams, {"img_url": img_url}),
            result_processor=account_response_parser(DrivingocrResponse),
        )

    @validate_request
    def idcardocr(
        self,
        *,
        img_url: Optional[str] = None,
        img: Optional[File] = None,
    ) -> AccountResponse[IdCardOcrResponse]:
        """接口英文名：idcardOcr

        该接口用于身份证识别。

        :param img_url: 要检测的图片 url，传这个则不用传 img 参数。
        :type img_url: Optional[str]
        :param img: form-data 中媒体文件标识，有filename、filelength、content-type等信息，传这个则不用传 img_url。
        :type img: Optional[File]
        :returns: IdCardOcrResponse 对象，包含 type、name、id、valid_date 等字段。仅返回操作状态时为 StatusResponse。
        :rtype: AccountResponse[IdCardOcrResponse]

        适用账号：小程序、公众号（仅认证）、服务号（仅认证）。
        调用凭据：access_token 或 authorizer_access_token。
        官方页面：https://developers.weixin.qq.com/miniprogram/dev/server/API/img-ocr/ocr/api_idcardocr.html
        Markdown：https://developers.weixin.qq.com/miniprogram/dev/server/API/img-ocr/ocr/api_idcardocr.md
        """
        if img is None and img_url is None:
            raise ValueError("Supply img or img_url")
        return self._multipart(
            "/cv/ocr/idcard",
            fields(img=img),
            fields(),
            parse_query(ImageUrlParams, {"img_url": img_url}),
            result_processor=account_response_parser(IdCardOcrResponse),
        )
