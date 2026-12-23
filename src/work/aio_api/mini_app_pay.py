# Generated from src/work/api/mini_app_pay.py by tools/generate_aio_api.py.
"""企业微信小程序支付接口."""

from typing_extensions import Unpack

from ..._transport import _run_sync_io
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
            **fields (Unpack[ApplyMchBody]): ApplyMchBody 定义的关键字参数。除必填项和注明条件的字段外均可省略。
                out_request_no: 必填。业务申请编号，长度限制为1~32个字符。
                organization_type: 必填。主体类型。
                business_license_info: 必填。营业执照/登记证书信息，1、主体为“个体/企业”时，请上传营业执照。
                    2、主体为“事业单位/社会团体组织”时，请上传登记证书。
                    可传 cert_type、business_license_copy_open_wx_pay_media_id、
                    business_license_number 等。
                merchant_short_name: 必填。商户简称，UTF-8格式，中文占3个字节，即最多21个汉字长度。
                    将在支付完成页向买家展示，需与商家的实际售卖商品相符。
                id_card_info: 必填。经营者/法人证件信息。
                    可传 id_card_copy_open_wx_pay_media_id、
                    id_card_national_open_wx_pay_media_id、id_card_name 等。
                contact_info: 必填。超级管理员信息，超级管理员需在开户后进行签约，并可接收日常重要管理信息和进行资金操作，
                    请确定其为商户法定代表人或负责人。
                    可传 contact_type、contact_info、
                    business_authorization_letter_open_wx_pay_media_id 等。
                account_info: 必填。结算账户信息，请填写商家提现收款的银行账户信息。
                    可传 bank_account_type、account_bank、account_name 等。
                sales_scene_info: 必填。经营场景证明。
                    可传 type、store_url、store_pic_open_wx_pay_media_id 等。
                business_id: 必填。经营范围，不同的主体类型可以选择的经营范围是不同的。
                user_id: 必填。成员标识，协议字段 userid。
                finance_institution_info: 金融机构许可证信息，当主体是金融机构时必填。
                    可传 finance_type、finance_license_pics_open_wx_pay_media_id。
                owner: 经营者/法人是否为受益人，主体类型为企业时，需要填写：1、若经营者/法人是最终受益人，则填写：true。
                    2、若经营者/法人不是最终受益人，则填写：false。
                ubo_info: 最终受益人信息。
                    可传 id_card_copy_open_wx_pay_media_id、
                    id_card_national_open_wx_pay_media_id、id_card_name 等。
                qualifications: 商户资质材料。可传 id。
                business_addition_pics: 补充材料，根据实际审核情况，额外要求提供。
                    最多可上传5张照片，请填写通过预先上传图片生成好的图片ID。可传 id。

        Returns:
            ApplyMchResponse: 包含 error_description。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。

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
            **fields (Unpack[CloseOrderBody]): CloseOrderBody 定义的关键字参数。
                mch_id: 必填。商户号，协议字段 mchid。
                out_trade_no: 必填。商户系统内的订单号。

        Returns:
            StatusResponse: 微信返回的操作状态，包含错误码和状态说明。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。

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
            **fields (Unpack[CreateOrderBody]): CreateOrderBody 定义的关键字参数。除必填项和注明条件的字段外均可省略。
                app_id: 必填。支付应用标识，协议字段 appid。
                mch_id: 必填。商户号，协议字段 mchid。
                out_trade_no: 必填。商户系统内的订单号。
                description: 必填。订单商品描述。
                amount: 必填。交易金额信息。须含 total、currency。
                payer: 必填。付款人信息。须含 openid。
                scene_key: 交易场景标识，协议字段 scenekey。
                time_expire: 订单支付截止时间。
                attach: 商户随订单附带的数据。
                goods_tag: 商品优惠标记。
                scene_info: 交易场景及终端信息。须含 payer_client_ip。
                detail: 订单优惠明细。可传 cost_price、invoice_id、goods_detail。

        Returns:
            CreateOrderResponse: 包含 prepay_id。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。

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
            **fields (Unpack[GetApplymentStatusBody]): GetApplymentStatusBody 定义的关键字参数。
                out_request_no: 必填。业务申请编号，长度限制为1~32个字符，在中提交。

        Returns:
            GetApplymentStatusResponse: 包含 status、apply_state、real_sign_state、reject_reason。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。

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
            **fields (Unpack[GetBillBody]): GetBillBody 定义的关键字参数。除必填项和注明条件的字段外均可省略。
                bill_date: 必填。账单所属日期。
                mch_id: 必填。商户号，协议字段 mchid。
                bill_type: 需要下载的账单类型。
                tar_type: 账单文件压缩格式。

        Returns:
            GetBillResponse: 包含 download_url、hash_type、hash_value、auth。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。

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
            **fields (Unpack[GetOrderBody]): GetOrderBody 定义的关键字参数。
                mch_id: 必填。商户号，协议字段 mchid。
                out_trade_no: 必填。商户系统内的订单号。

        Returns:
            GetOrderResponse: 包含 mch_id、out_trade_no、trade_state、trade_state_desc 等业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。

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
            **fields (Unpack[GetRefundDetailBody]): GetRefundDetailBody 定义的关键字参数。
                mch_id: 必填。商户号，协议字段 mchid。
                out_refund_no: 必填。商户系统内的退款单号，最短长度 1。

        Returns:
            GetRefundDetailResponse: 包含 out_refund_no、out_trade_no、channel、user_received_account 等业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。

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
            **fields (Unpack[GetSignBody]): GetSignBody 定义的关键字参数。除必填项和注明条件的字段外均可省略。
                app_id: 必填。支付应用标识，协议字段 appid。
                prepay_id: 必填。预支付交易会话标识，最短长度 1。
                nonce: 必填。支付请求随机串。
                timestamp: 必填。支付请求时间戳。
                sign_type: 支付签名算法类型。

        Returns:
            GetSignResponse: 包含 pay_sign。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。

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
            **fields (Unpack[RefundBody]): RefundBody 定义的关键字参数。除必填项和注明条件的字段外均可省略。
                mch_id: 必填。商户号，协议字段 mchid。
                app_id: 必填。支付应用标识，协议字段 appid。
                out_trade_no: 必填。商户系统内的订单号。
                out_refund_no: 必填。商户系统内的退款单号，最短长度 1。
                amount: 必填。交易金额信息。须含 total、currency、refund。
                reason: 申请退款的原因。
                funds_account: 退款资金来源账户。

        Returns:
            RefundResponse: 包含 out_refund_no、amount。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。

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

        支持 JPG、JPEG、PNG 和 BMP 文件。

        代开发应用、第三方应用暂不支持此接口。

        Args:
            media (Upload): 要上传的文件，可传字节、二进制文件对象或含文件名的元组。

        Returns:
            UploadImageResponse: 包含 open_wx_pay_media_id。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。

        Notes:
            https://developer.work.weixin.qq.com/document/path/98972
        """
        return await self._upload(
            "/cgi-bin/miniapppay/upload_image",
            media=await _run_sync_io(payment_image, media),
            unsupported=("customized", "third-party"),
            result_processor=response_parser(UploadImageResponse),
        )


MiniapppayAPI = MiniAppPayAPI
