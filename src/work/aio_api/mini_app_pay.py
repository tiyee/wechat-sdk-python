# Generated from src/work/api/mini_app_pay.py by tools/generate_aio_api.py.
"""企业微信小程序支付接口."""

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
    """企业微信小程序支付接口.

    Attributes:
        DOWNLOAD_HOSTS: 允许下载的主机名。
        DOWNLOAD_SUBDOMAINS: 允许下载的子域后缀。
    """

    DOWNLOAD_HOSTS = ("api.mch.weixin.qq.com",)
    DOWNLOAD_SUBDOMAINS = ()

    async def apply_mch(self, **fields: Unpack[ApplyMchBody]) -> ApplyMchResponse:
        """接口英文名：apply_mch.

        该接口用于提交创建对外收款账户的申请单。

        代开发应用、第三方应用暂不支持此接口。

        Args:
            **fields (Unpack[ApplyMchBody]): 必填参数为 out_request_no、organization_type、business_license_info、merchant_short_name、id_card_info、contact_info、account_info、sales_scene_info、business_id、user_id。按 ApplyMchBody 的 Python 字段名传参，嵌套字典使用微信协议字段名。

        Returns:
            ApplyMchResponse: 包含 error_description。

        Notes:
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
        """接口英文名：close_order.

        该接口用于关闭订单。

        Args:
            **fields (Unpack[CloseOrderBody]): 必填参数为 mch_id、out_trade_no。按 CloseOrderBody 的 Python 字段名传参，嵌套字典使用微信协议字段名。

        Returns:
            StatusResponse: 微信返回的操作状态，包含错误码和状态说明。

        Notes:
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
        """接口英文名：create_order.

        该接口用于小程序下单。

        Args:
            **fields (Unpack[CreateOrderBody]): 必填参数为 app_id、mch_id、out_trade_no、description、amount、payer。按 CreateOrderBody 的 Python 字段名传参，嵌套字典使用微信协议字段名。

        Returns:
            CreateOrderResponse: 包含 prepay_id。

        Notes:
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
        """接口英文名：get_applyment_status.

        该接口用于查询申请单状态。

        代开发应用、第三方应用暂不支持此接口。

        Args:
            **fields (Unpack[GetApplymentStatusBody]): 必填参数为 out_request_no。按 GetApplymentStatusBody 的 Python 字段名传参，嵌套字典使用微信协议字段名。

        Returns:
            GetApplymentStatusResponse: 包含 status、apply_state、real_sign_state、reject_reason。

        Notes:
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
        """接口英文名：get_bill.

        该接口用于交易账单申请。

        Args:
            **fields (Unpack[GetBillBody]): 必填参数为 bill_date、mch_id。按 GetBillBody 的 Python 字段名传参，嵌套字典使用微信协议字段名。

        Returns:
            GetBillResponse: 包含 download_url、hash_type、hash_value、auth。

        Notes:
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
        """接口英文名：get_order.

        该接口用于查询订单。

        Args:
            **fields (Unpack[GetOrderBody]): 必填参数为 mch_id、out_trade_no。按 GetOrderBody 的 Python 字段名传参，嵌套字典使用微信协议字段名。

        Returns:
            GetOrderResponse: 包含 mch_id、out_trade_no、trade_state、trade_state_desc 等业务字段。

        Notes:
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
        """接口英文名：get_refund_detail.

        该接口用于查询退款。

        Args:
            **fields (Unpack[GetRefundDetailBody]): 必填参数为 mch_id、out_refund_no。按 GetRefundDetailBody 的 Python 字段名传参，嵌套字典使用微信协议字段名。

        Returns:
            GetRefundDetailResponse: 包含 out_refund_no、out_trade_no、channel、user_received_account 等业务字段。

        Notes:
            https://developer.work.weixin.qq.com/document/path/97352
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/miniapppay/get_refund_detail",
            json=self._checked_body(GetRefundDetailBody, fields),
            result_processor=response_parser(GetRefundDetailResponse),
        )

    async def get_sign(self, **fields: Unpack[GetSignBody]) -> GetSignResponse:
        """接口英文名：get_sign.

        该接口用于获取支付签名。

        Args:
            **fields (Unpack[GetSignBody]): 必填参数为 app_id、prepay_id、nonce、timestamp。按 GetSignBody 的 Python 字段名传参，嵌套字典使用微信协议字段名。

        Returns:
            GetSignResponse: 包含 pay_sign。

        Notes:
            https://developer.work.weixin.qq.com/document/path/98130
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/miniapppay/get_sign",
            json=self._checked_body(GetSignBody, fields),
            result_processor=response_parser(GetSignResponse),
        )

    async def refund(self, **fields: Unpack[RefundBody]) -> RefundResponse:
        """接口英文名：refund.

        该接口用于申请退款。

        Args:
            **fields (Unpack[RefundBody]): 必填参数为 mch_id、app_id、out_trade_no、out_refund_no、amount。按 RefundBody 的 Python 字段名传参，嵌套字典使用微信协议字段名。

        Returns:
            RefundResponse: 包含 out_refund_no、amount。

        Notes:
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
        """接口英文名：upload_image.

        该接口用于提交图片。

        代开发应用、第三方应用暂不支持此接口。

        Args:
            media (Upload): 要上传的文件，可传字节、二进制文件对象或含文件名的元组。

        Returns:
            UploadImageResponse: 包含 open_wx_pay_media_id。

        Notes:
            https://developer.work.weixin.qq.com/document/path/98972
        """
        return await self._upload(
            "/cgi-bin/miniapppay/upload_image",
            media=payment_image(media),
            unsupported=("customized", "third-party"),
            result_processor=response_parser(UploadImageResponse),
        )


MiniapppayAPI = MiniAppPayAPI
