# Generated from src/work/api/mini_app_pay.py by tools/generate_aio_api.py.
from typing_extensions import Unpack

from ...core.models import StatusResponse
from ...core.request import validate_request
from ...core.responses import response_parser
from .._media import payment_image
from ..models.mini_app_pay import (
    ApplyMchBody,
    ApplyMchResponse,
    CloseOrderBody,
    CreateOrderBody,
    CreateOrderResponse,
    GetApplymentStatusBody,
    GetApplymentStatusResponse,
    GetBillBody,
    GetBillResponse,
    GetOrderBody,
    GetOrderResponse,
    GetRefundDetailBody,
    GetRefundDetailResponse,
    GetSignBody,
    GetSignResponse,
    RefundBody,
    RefundResponse,
    UploadImageResponse,
)
from . import Upload, WorkAPI


class MiniAppPayAPI(WorkAPI):
    DOWNLOAD_HOSTS = ("api.mch.weixin.qq.com",)
    DOWNLOAD_SUBDOMAINS = ()

    async def apply_mch(self, **fields: Unpack[ApplyMchBody]) -> ApplyMchResponse:
        """接口英文名：apply_mch

        该接口用于提交创建对外收款账户的申请单。

        代开发应用、第三方应用暂不支持此接口。

        :param fields: 已声明的关键字参数使用蛇形命名，嵌套字典使用微信协议字段名。
        :type fields: Unpack[ApplyMchBody]
        :returns: ApplyMchResponse 对象，保留微信返回的业务字段。
        :rtype: ApplyMchResponse

        https://developer.work.weixin.qq.com/document/path/98973
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/miniapppay/apply_mch",
            json=self._checked_body(ApplyMchBody, fields),
            unsupported=("customized", "third-party"),
            result_processor=response_parser(ApplyMchResponse),
        )

    async def close_order(self, **fields: Unpack[CloseOrderBody]) -> StatusResponse:
        """接口英文名：close_order

        该接口用于关闭订单。

        :param fields: 已声明的关键字参数使用蛇形命名，嵌套字典使用微信协议字段名。
        :type fields: Unpack[CloseOrderBody]
        :returns: StatusResponse 对象，保留微信返回的业务字段。
        :rtype: StatusResponse

        https://developer.work.weixin.qq.com/document/path/97324
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/miniapppay/close_order",
            json=self._checked_body(CloseOrderBody, fields),
            result_processor=response_parser(StatusResponse),
        )

    async def create_order(
        self, **fields: Unpack[CreateOrderBody]
    ) -> CreateOrderResponse:
        """接口英文名：create_order

        该接口用于小程序下单。

        :param fields: 已声明的关键字参数使用蛇形命名，嵌套字典使用微信协议字段名。
        :type fields: Unpack[CreateOrderBody]
        :returns: CreateOrderResponse 对象，保留微信返回的业务字段。
        :rtype: CreateOrderResponse

        https://developer.work.weixin.qq.com/document/path/97322
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/miniapppay/create_order",
            json=self._checked_body(CreateOrderBody, fields),
            result_processor=response_parser(CreateOrderResponse),
        )

    async def get_applyment_status(
        self, **fields: Unpack[GetApplymentStatusBody]
    ) -> GetApplymentStatusResponse:
        """接口英文名：get_applyment_status

        该接口用于查询申请单状态。

        代开发应用、第三方应用暂不支持此接口。

        :param fields: 已声明的关键字参数使用蛇形命名，嵌套字典使用微信协议字段名。
        :type fields: Unpack[GetApplymentStatusBody]
        :returns: GetApplymentStatusResponse 对象，保留微信返回的业务字段。
        :rtype: GetApplymentStatusResponse

        https://developer.work.weixin.qq.com/document/path/98974
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/miniapppay/get_applyment_status",
            json=self._checked_body(GetApplymentStatusBody, fields),
            unsupported=("customized", "third-party"),
            result_processor=response_parser(GetApplymentStatusResponse),
        )

    async def get_bill(self, **fields: Unpack[GetBillBody]) -> GetBillResponse:
        """接口英文名：get_bill

        该接口用于交易账单申请。

        :param fields: 已声明的关键字参数使用蛇形命名，嵌套字典使用微信协议字段名。
        :type fields: Unpack[GetBillBody]
        :returns: GetBillResponse 对象，保留微信返回的业务字段。
        :rtype: GetBillResponse

        https://developer.work.weixin.qq.com/document/path/98115
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/miniapppay/get_bill",
            json=self._checked_body(GetBillBody, fields),
            result_processor=self._downloads(
                response_parser(GetBillResponse), "download_url"
            ),
        )

    async def get_order(self, **fields: Unpack[GetOrderBody]) -> GetOrderResponse:
        """接口英文名：get_order

        该接口用于查询订单。

        :param fields: 已声明的关键字参数使用蛇形命名，嵌套字典使用微信协议字段名。
        :type fields: Unpack[GetOrderBody]
        :returns: GetOrderResponse 对象，保留微信返回的业务字段。
        :rtype: GetOrderResponse

        https://developer.work.weixin.qq.com/document/path/97323
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/miniapppay/get_order",
            json=self._checked_body(GetOrderBody, fields),
            result_processor=response_parser(GetOrderResponse),
        )

    async def get_refund_detail(
        self, **fields: Unpack[GetRefundDetailBody]
    ) -> GetRefundDetailResponse:
        """接口英文名：get_refund_detail

        该接口用于查询退款。

        :param fields: 已声明的关键字参数使用蛇形命名，嵌套字典使用微信协议字段名。
        :type fields: Unpack[GetRefundDetailBody]
        :returns: GetRefundDetailResponse 对象，保留微信返回的业务字段。
        :rtype: GetRefundDetailResponse

        https://developer.work.weixin.qq.com/document/path/97352
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/miniapppay/get_refund_detail",
            json=self._checked_body(GetRefundDetailBody, fields),
            result_processor=response_parser(GetRefundDetailResponse),
        )

    async def get_sign(self, **fields: Unpack[GetSignBody]) -> GetSignResponse:
        """接口英文名：get_sign

        该接口用于获取支付签名。

        :param fields: 已声明的关键字参数使用蛇形命名，嵌套字典使用微信协议字段名。
        :type fields: Unpack[GetSignBody]
        :returns: GetSignResponse 对象，保留微信返回的业务字段。
        :rtype: GetSignResponse

        https://developer.work.weixin.qq.com/document/path/98130
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/miniapppay/get_sign",
            json=self._checked_body(GetSignBody, fields),
            result_processor=response_parser(GetSignResponse),
        )

    async def refund(self, **fields: Unpack[RefundBody]) -> RefundResponse:
        """接口英文名：refund

        该接口用于申请退款。

        :param fields: 已声明的关键字参数使用蛇形命名，嵌套字典使用微信协议字段名。
        :type fields: Unpack[RefundBody]
        :returns: RefundResponse 对象，保留微信返回的业务字段。
        :rtype: RefundResponse

        https://developer.work.weixin.qq.com/document/path/97333
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/miniapppay/refund",
            json=self._checked_body(RefundBody, fields),
            result_processor=response_parser(RefundResponse),
        )

    @validate_request
    async def upload_image(self, *, media: Upload) -> UploadImageResponse:
        """接口英文名：upload_image

        该接口用于提交图片。

        代开发应用、第三方应用暂不支持此接口。

        :param media: 要上传的文件，可传字节、二进制文件对象或含文件名的元组。
        :type media: Upload
        :returns: UploadImageResponse 对象，保留微信返回的业务字段。
        :rtype: UploadImageResponse

        https://developer.work.weixin.qq.com/document/path/98972
        """
        return await self._upload(
            "/cgi-bin/miniapppay/upload_image",
            media=payment_image(media),
            unsupported=("customized", "third-party"),
            result_processor=response_parser(UploadImageResponse),
        )


MiniapppayAPI = MiniAppPayAPI
