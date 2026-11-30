from typing import Any, List, Optional

from wechat_sdk.core.request import JSON, validate_request
from wechat_sdk.core.responses import (
    AccountResponse,
    account_response_parser,
    response_parser,
)
from wechat_sdk.store.api._api import StoreAPI
from wechat_sdk.store.models.shop.channels_shop_aftersale.aftersale import (
    AcceptapplyRequest,
    AcceptexchangereshipRequest,
    ApplyvirtualtelnumRequest,
    ApplyvirtualtelnumResponse,
    GenAftersaleOrderRequest,
    GenAftersaleOrderResponse,
    GetAftersaleListRequest,
    GetAftersaleListResponse,
    GetAftersaleOrderRequest,
    GetAftersaleOrderResponse,
    GetAftersaleReasonResponse,
    GetAftersaleRejectReasonResponse,
    HandlefastexchangereceiptRequest,
    MerchantreshipRequest,
    MerchantupdateaftersaleRequest,
    MerchantupdatereshipexpressRequest,
    MmecapiGetAftersalereasonbyorderRequest,
    MmecapiGetAftersalereasonbyorderResponse,
    MmecapiGetExchangeableskulistRequest,
    MmecapiGetExchangeableskulistResponse,
    RefundpricediffRequest,
    RefundpricediffResponse,
    RejectapplyRequest,
    RejectexchangereshipRequest,
    StatusResponse,
    UploadrefundcertificateRequest,
)


class AftersaleAPI(StoreAPI):
    @validate_request
    def getaftersaleorder(
        self, *, after_sale_order_id: str
    ) -> AccountResponse[GetAftersaleOrderResponse]:
        """接口英文名：getaftersaleorder

        该接口用于获取售后单。

        :param after_sale_order_id: 售后单号。
        :type after_sale_order_id: str
        :returns: GetAftersaleOrderResponse 对象中的 after_sale_order 表示售后单。仅返回操作状态时为 StatusResponse。
        :rtype: AccountResponse[GetAftersaleOrderResponse]

        https://developers.weixin.qq.com/doc/store/shop/API/channels-shop-aftersale/aftersale/api_getaftersaleorder.md
        """
        return self._request(
            "POST",
            "/channels/ec/aftersale/getaftersaleorder",
            json=GetAftersaleOrderRequest(
                after_sale_order_id=after_sale_order_id
            ).to_payload(),
            result_processor=account_response_parser(GetAftersaleOrderResponse),
        )

    @validate_request
    def acceptapply(
        self,
        *,
        after_sale_order_id: str,
        address_id: Optional[str] = None,
        accept_type: Optional[int] = None,
    ) -> StatusResponse:
        """接口英文名：acceptapply

        该接口用于同意售后。

        :param after_sale_order_id: 售后单号。
        :type after_sale_order_id: str
        :param address_id: 同意退货时传入地址id，否则后续接口在处理缺少地址信息的请求时将报错。
        :type address_id: Optional[str]
        :param accept_type: 1 同意买家退货（退货退款或换货）；2 同意退款（仅退款或已收货）；3 在退货退款单待买家退货时提前退款。省略时微信按售后单类型和状态选择操作。
        :type accept_type: Optional[int]
        :returns: StatusResponse 对象，记录微信返回的操作状态。errcode 为非零值时，客户端抛出接口异常。
        :rtype: StatusResponse

        https://developers.weixin.qq.com/doc/store/shop/API/channels-shop-aftersale/aftersale/api_acceptapply.md
        """
        return self._request(
            "POST",
            "/channels/ec/aftersale/acceptapply",
            json=AcceptapplyRequest(
                after_sale_order_id=after_sale_order_id,
                address_id=address_id,
                accept_type=accept_type,
            ).to_payload(),
            result_processor=response_parser(StatusResponse),
        )

    @validate_request
    def acceptexchangereship(
        self, *, after_sale_order_id: str, waybill_id: str, delivery_id: str
    ) -> StatusResponse:
        """接口英文名：acceptexchangereship

        该接口用于换货发货。

        :param after_sale_order_id: 售后单号。
        :type after_sale_order_id: str
        :param waybill_id: 快递单号。
        :type waybill_id: str
        :param delivery_id: 快递公司id，通过获取快递公司列表接口获得，非主流快递公司可以填OTHER。
        :type delivery_id: str
        :returns: StatusResponse 对象，记录微信返回的操作状态。errcode 为非零值时，客户端抛出接口异常。
        :rtype: StatusResponse

        https://developers.weixin.qq.com/doc/store/shop/API/channels-shop-aftersale/aftersale/api_acceptexchangereship.md
        """
        return self._request(
            "POST",
            "/channels/ec/aftersale/acceptexchangereship",
            json=AcceptexchangereshipRequest(
                after_sale_order_id=after_sale_order_id,
                waybill_id=waybill_id,
                delivery_id=delivery_id,
            ).to_payload(),
            result_processor=response_parser(StatusResponse),
        )

    @validate_request
    def applyvirtualtelnum(
        self, *, after_sale_order_id: int
    ) -> AccountResponse[ApplyvirtualtelnumResponse]:
        """接口英文名：applyvirtualtelnum

        该接口用于售后单兑换虚拟号。

        :param after_sale_order_id: 售后单号。
        :type after_sale_order_id: int
        :returns: ApplyvirtualtelnumResponse 对象，包含 virtual_tel_number、virtual_tel_expire_time。仅返回操作状态时为 StatusResponse。
        :rtype: AccountResponse[ApplyvirtualtelnumResponse]

        https://developers.weixin.qq.com/doc/store/shop/API/channels-shop-aftersale/aftersale/api_applyvirtualtelnum.md
        """
        return self._request(
            "POST",
            "/channels/ec/aftersale/applyvirtualtelnum",
            json=ApplyvirtualtelnumRequest(
                after_sale_order_id=after_sale_order_id
            ).to_payload(),
            inject_access_token=False,
            result_processor=account_response_parser(ApplyvirtualtelnumResponse),
        )

    @validate_request
    def genaftersaleorder(
        self,
        *,
        request_id: str,
        order_id: str,
        product_id: str,
        sku_id: str,
        reason: str,
        type: str,
        count: Optional[int] = None,
        amount: Optional[int] = None,
        address_id: Optional[str] = None,
        desc: Optional[str] = None,
        exchange_sku_info: Optional[JSON] = None,
        voucher_list: Optional[List[JSON]] = None,
    ) -> AccountResponse[GenAftersaleOrderResponse]:
        """接口英文名：genaftersaleorder

        该接口用于代用户发起售后。

        :param request_id: 请求唯一ID，失败时可用相同ID进行重试，可避免重复发起售后。
        :type request_id: str
        :param order_id: 订单ID。
        :type order_id: str
        :param product_id: 商品ID。
        :type product_id: str
        :param sku_id: 商品SKUID。
        :type sku_id: str
        :param reason: 售后原因。
        :type reason: str
        :param type: 售后类型，REFUND：仅退款。
        :type type: str
        :param count: 发起售后数量，换货场景仅支持填1。
        :type count: Optional[int]
        :param amount: 售后退款金额，单位分，非换货场景必填。
        :type amount: Optional[int]
        :param address_id: 售后类型为退货退款时，退货的地址ID，参考获取地址列表。
        :type address_id: Optional[str]
        :param desc: 代发起售后补充说明。
        :type desc: Optional[str]
        :param exchange_sku_info: 换货信息：type=EXCHANGE 时必填。

            - new_sku_id（str）

        :type exchange_sku_info: Optional[JSON]
        :param voucher_list: 本地生活券订单必填。
            每个元素使用以下字段。

            - voucher_code（str，券码）
            - sku_id（str，券包子券的 SKU ID）
            - amount（数值，该券退款金额，单位分）
            - times_list（对象列表，要退的次及各自金额）

        :type voucher_list: Optional[List[JSON]]
        :returns: GenAftersaleOrderResponse 对象中的 aftersale_id 表示售后ID。仅返回操作状态时为 StatusResponse。
        :rtype: AccountResponse[GenAftersaleOrderResponse]

        https://developers.weixin.qq.com/doc/store/shop/API/channels-shop-aftersale/aftersale/api_genaftersaleorder.md
        """
        return self._request(
            "POST",
            "/channels/ec/aftersale/genaftersaleorder",
            json=GenAftersaleOrderRequest(
                request_id=request_id,
                order_id=order_id,
                product_id=product_id,
                sku_id=sku_id,
                count=count,
                amount=amount,
                reason=reason,
                type=type,
                address_id=address_id,
                desc=desc,
                exchange_sku_info=exchange_sku_info,
                voucher_list=voucher_list,
            ).to_payload(),
            result_processor=account_response_parser(GenAftersaleOrderResponse),
        )

    @validate_request
    def getaftersalelist(
        self,
        *,
        begin_create_time: Optional[int] = None,
        end_create_time: Optional[int] = None,
        next_key: Optional[str] = None,
        begin_update_time: Optional[int] = None,
        end_update_time: Optional[int] = None,
    ) -> AccountResponse[GetAftersaleListResponse]:
        """接口英文名：getaftersalelist

        该接口用于获取售后单列表。

        :param begin_create_time: 售后单创建启始时间。
        :type begin_create_time: Optional[int]
        :param end_create_time: 售后单创建结束时间，end_create_time减去begin_create_time不得大于24小时。
        :type end_create_time: Optional[int]
        :param next_key: 翻页参数，从第二页开始传，来源于上一页的返回值。
        :type next_key: Optional[str]
        :param begin_update_time: 售后单更新起始时间。
        :type begin_update_time: Optional[int]
        :param end_update_time: 售后单更新结束时间，end_update_time减去begin_update_time不得大于24小时。
        :type end_update_time: Optional[int]
        :returns: GetAftersaleListResponse 对象，包含 after_sale_order_id_list、has_more、next_key。仅返回操作状态时为 StatusResponse。
        :rtype: AccountResponse[GetAftersaleListResponse]

        https://developers.weixin.qq.com/doc/store/shop/API/channels-shop-aftersale/aftersale/api_getaftersalelist.md
        """
        return self._request(
            "POST",
            "/channels/ec/aftersale/getaftersalelist",
            json=GetAftersaleListRequest(
                begin_create_time=begin_create_time,
                end_create_time=end_create_time,
                next_key=next_key,
                begin_update_time=begin_update_time,
                end_update_time=end_update_time,
            ).to_payload(),
            result_processor=account_response_parser(GetAftersaleListResponse),
        )

    @validate_request
    def merchantupdateaftersale(
        self,
        *,
        after_sale_order_id: str,
        type: int,
        merchant_update_desc: str,
        update_reason_type: int,
        merchant_update_type: int,
        amount: Optional[int] = None,
        media_ids: Optional[List[Any]] = None,
        new_sku_id: Optional[int] = None,
        product_cnt: Optional[int] = None,
        media_files: Optional[List[JSON]] = None,
        reason: Optional[str] = None,
    ) -> StatusResponse:
        """接口英文名：merchantupdateaftersale

        该接口用于向买家发起售后协商。

        :param after_sale_order_id: 售后单号。
        :type after_sale_order_id: str
        :param type: 协商修改后的售后类型。1：退款；2：退货退款；3：换货；4：补寄。
        :type type: int
        :param merchant_update_desc: 协商描述。
        :type merchant_update_desc: str
        :param update_reason_type: 协商原因，详见注意事项“update_reason_type协商原因”。
        :type update_reason_type: int
        :param merchant_update_type: 协商类型。1：已协商一致，邀请买家取消售后；2：邀请买家核实与补充凭证；3：修改买家售后申请。
        :type merchant_update_type: int
        :param amount: 金额（单位：分）。
        :type amount: Optional[int]
        :param media_ids: 协商凭证 media_id 列表（旧字段，推荐使用 INLINECODE_2）。
        :type media_ids: Optional[List[Any]]
        :param new_sku_id: 商家指定的新换商品 sku_id，type 为换货时必填。
        :type new_sku_id: Optional[int]
        :param product_cnt: 商家指定的新换商品数量，type 为换货时必填。
        :type product_cnt: Optional[int]
        :param media_files: 协商凭证列表，支持图片和视频，每项通过 C2C 链接提交，填写后 INLINECODE_6 不再生效。
            每个元素使用以下字段。

            - type（数值，媒体类型）
            - picture（对象，图片信息，type 为 1 时必填）
            - video（对象，视频信息，type 为 2 时必填）
            - video_play_length（数值）

        :type media_files: Optional[List[JSON]]
        :param reason: 协商修改售后原因 ID，见按订单获取可选售后原因。
        :type reason: Optional[str]
        :returns: StatusResponse 对象，记录微信返回的操作状态。errcode 为非零值时，客户端抛出接口异常。
        :rtype: StatusResponse

        https://developers.weixin.qq.com/doc/store/shop/API/channels-shop-aftersale/aftersale/api_merchantupdateaftersale.md
        """
        return self._request(
            "POST",
            "/channels/ec/aftersale/merchantupdateaftersale",
            json=MerchantupdateaftersaleRequest(
                after_sale_order_id=after_sale_order_id,
                type=type,
                amount=amount,
                merchant_update_desc=merchant_update_desc,
                update_reason_type=update_reason_type,
                merchant_update_type=merchant_update_type,
                media_ids=media_ids,
                new_sku_id=new_sku_id,
                product_cnt=product_cnt,
                media_files=media_files,
                reason=reason,
            ).to_payload(),
            result_processor=response_parser(StatusResponse),
        )

    @validate_request
    def getaftersalereason(self) -> AccountResponse[GetAftersaleReasonResponse]:
        """接口英文名：getaftersalereason

        该接口用于获取全量售后原因。

        :returns: GetAftersaleReasonResponse 对象中的 reason_list 表示售后原因列表。仅返回操作状态时为 StatusResponse。
        :rtype: AccountResponse[GetAftersaleReasonResponse]

        https://developers.weixin.qq.com/doc/store/shop/API/channels-shop-aftersale/aftersale/api_getaftersalereason.md
        """
        return self._request(
            "POST",
            "/channels/ec/aftersale/reason/get",
            result_processor=account_response_parser(GetAftersaleReasonResponse),
        )

    @validate_request
    def rejectapply(
        self,
        *,
        after_sale_order_id: str,
        reject_reason_type: int,
        reject_reason: Optional[str] = None,
        media_files: Optional[List[JSON]] = None,
    ) -> StatusResponse:
        """接口英文名：rejectapply

        该接口用于拒绝售后。

        :param after_sale_order_id: 售后单号。
        :type after_sale_order_id: str
        :param reject_reason_type: 拒绝原因枚举值。
        :type reject_reason_type: int
        :param reject_reason: 拒绝原因具体描述，可使用默认描述，也可以自定义描述。
        :type reject_reason: Optional[str]
        :param media_files: 拒绝凭证列表，支持图片和视频，每项通过 C2C 链接提交。
            每个元素使用以下字段。

            - type（数值，媒体类型）
            - picture（对象，图片信息，type 为 1 时必填）
            - video（对象，视频信息，type 为 2 时必填）
            - video_play_length（数值）

        :type media_files: Optional[List[JSON]]
        :returns: StatusResponse 对象，记录微信返回的操作状态。errcode 为非零值时，客户端抛出接口异常。
        :rtype: StatusResponse

        https://developers.weixin.qq.com/doc/store/shop/API/channels-shop-aftersale/aftersale/api_rejectapply.md
        """
        return self._request(
            "POST",
            "/channels/ec/aftersale/rejectapply",
            json=RejectapplyRequest(
                after_sale_order_id=after_sale_order_id,
                reject_reason=reject_reason,
                reject_reason_type=reject_reason_type,
                media_files=media_files,
            ).to_payload(),
            result_processor=response_parser(StatusResponse),
        )

    @validate_request
    def rejectexchangereship(
        self,
        *,
        after_sale_order_id: str,
        reject_reason: Optional[str] = None,
        reject_reason_type: Optional[int] = None,
        reject_certificates: Optional[List[Any]] = None,
        media_files: Optional[List[JSON]] = None,
    ) -> StatusResponse:
        """接口英文名：rejectexchangereship

        该接口用于换货拒绝发货。

        :param after_sale_order_id: 售后单号。
        :type after_sale_order_id: str
        :param reject_reason: 拒绝原因具体描述，可使用默认描述，也可以自定义描述。
        :type reject_reason: Optional[str]
        :param reject_reason_type: 拒绝原因枚举值。
        :type reject_reason_type: Optional[int]
        :param reject_certificates: 拒绝凭证 media_id 列表（旧字段，推荐使用 INLINECODE_2）。
        :type reject_certificates: Optional[List[Any]]
        :param media_files: 拒绝凭证列表，支持图片和视频，每项通过 C2C 链接提交，填写后 INLINECODE_4 不再生效。
            每个元素使用以下字段。

            - type（数值，媒体类型）
            - picture（对象，图片信息，type 为 1 时必填）
            - video（对象，视频信息，type 为 2 时必填）
            - video_play_length（数值）

        :type media_files: Optional[List[JSON]]
        :returns: StatusResponse 对象，记录微信返回的操作状态。errcode 为非零值时，客户端抛出接口异常。
        :rtype: StatusResponse

        https://developers.weixin.qq.com/doc/store/shop/API/channels-shop-aftersale/aftersale/api_rejectexchangereship.md
        """
        return self._request(
            "POST",
            "/channels/ec/aftersale/rejectexchangereship",
            json=RejectexchangereshipRequest(
                after_sale_order_id=after_sale_order_id,
                reject_reason=reject_reason,
                reject_reason_type=reject_reason_type,
                reject_certificates=reject_certificates,
                media_files=media_files,
            ).to_payload(),
            result_processor=response_parser(StatusResponse),
        )

    @validate_request
    def getaftersalerejectreason(
        self,
    ) -> AccountResponse[GetAftersaleRejectReasonResponse]:
        """接口英文名：getaftersalerejectreason

        该接口用于获取拒绝售后原因。

        :returns: GetAftersaleRejectReasonResponse 对象中的 reason_list 表示售后拒绝原因列表。仅返回操作状态时为 StatusResponse。
        :rtype: AccountResponse[GetAftersaleRejectReasonResponse]

        https://developers.weixin.qq.com/doc/store/shop/API/channels-shop-aftersale/aftersale/api_getaftersalerejectreason.md
        """
        return self._request(
            "POST",
            "/channels/ec/aftersale/rejectreason/get",
            result_processor=account_response_parser(GetAftersaleRejectReasonResponse),
        )

    @validate_request
    def uploadrefundcertificate(
        self, *, after_sale_order_id: str, refund_certificates: List[Any], desc: str
    ) -> StatusResponse:
        """接口英文名：uploadrefundcertificate

        该接口用于上传退款凭证。

        :param after_sale_order_id: 售后单号。
        :type after_sale_order_id: str
        :param refund_certificates: 退款凭证，可使用图片上传接口获取media_id（数据类型填0）。
        :type refund_certificates: List[Any]
        :param desc: 描述。
        :type desc: str
        :returns: StatusResponse 对象，记录微信返回的操作状态。errcode 为非零值时，客户端抛出接口异常。
        :rtype: StatusResponse

        https://developers.weixin.qq.com/doc/store/shop/API/channels-shop-aftersale/aftersale/api_uploadrefundcertificate.md
        """
        return self._request(
            "POST",
            "/channels/ec/aftersale/uploadrefundcertificate",
            json=UploadrefundcertificateRequest(
                after_sale_order_id=after_sale_order_id,
                refund_certificates=refund_certificates,
                desc=desc,
            ).to_payload(),
            result_processor=response_parser(StatusResponse),
        )

    @validate_request
    def refundpricediff(
        self,
        *,
        request_id: str,
        order_id: str,
        product_id: str,
        sku_id: str,
        amount: int,
        reason: str,
        desc: Optional[str] = None,
    ) -> AccountResponse[RefundpricediffResponse]:
        """接口英文名：refundpricediff

        该接口用于代用户发起退差价。

        :param request_id: 请求唯一ID，失败时可用相同ID进行重试，可避免重复发起售后。
        :type request_id: str
        :param order_id: 订单ID。
        :type order_id: str
        :param product_id: 商品ID。
        :type product_id: str
        :param sku_id: 商品SKUID。
        :type sku_id: str
        :param amount: 售后退款金额，单位分。
        :type amount: int
        :param reason: 售后原因。
        :type reason: str
        :param desc: 代发起售后补充说明。
        :type desc: Optional[str]
        :returns: RefundpricediffResponse 对象中的 aftersale_id 表示售后ID。仅返回操作状态时为 StatusResponse。
        :rtype: AccountResponse[RefundpricediffResponse]

        https://developers.weixin.qq.com/doc/store/shop/API/channels-shop-aftersale/aftersale/api_refundpricediff.md
        """
        return self._request(
            "POST",
            "/channels/ec/aftersale/refundpricediff",
            json=RefundpricediffRequest(
                request_id=request_id,
                order_id=order_id,
                product_id=product_id,
                sku_id=sku_id,
                amount=amount,
                reason=reason,
                desc=desc,
            ).to_payload(),
            result_processor=account_response_parser(RefundpricediffResponse),
        )

    @validate_request
    def handlefastexchangereceipt(
        self,
        *,
        after_sale_order_id: str,
        act: int,
        reject_reason: Optional[str] = None,
        reject_reason_type: Optional[int] = None,
        merchant_text: Optional[str] = None,
        reject_confirm_exchange: Optional[List[Any]] = None,
        media_files: Optional[List[JSON]] = None,
    ) -> StatusResponse:
        """接口英文名：handlefastexchangereceipt

        该接口用于商家处理极速换货用户退货。

        :param after_sale_order_id: 售后单号。
        :type after_sale_order_id: str
        :param act: 处理动作。1：同意；2：拒绝。
        :type act: int
        :param reject_reason: 拒绝原因具体描述，可使用默认描述，也可以自定义描述。
        :type reject_reason: Optional[str]
        :param reject_reason_type: 拒绝原因枚举值，选择 reject_scene 为 7 的场景。
        :type reject_reason_type: Optional[int]
        :param merchant_text: 补充描述。
        :type merchant_text: Optional[str]
        :param reject_confirm_exchange: 举证材料 media_id 列表（旧字段，推荐使用 INLINECODE_2）。
        :type reject_confirm_exchange: Optional[List[Any]]
        :param media_files: 举证材料列表，支持图片和视频，每项通过 C2C 链接提交，填写后 INLINECODE_4 不再生效。
            每个元素使用以下字段。

            - type（数值，媒体类型）
            - picture（对象，图片信息，type 为 1 时必填）
            - video（对象，视频信息，type 为 2 时必填）
            - video_play_length（数值）

        :type media_files: Optional[List[JSON]]
        :returns: StatusResponse 对象，记录微信返回的操作状态。errcode 为非零值时，客户端抛出接口异常。
        :rtype: StatusResponse

        https://developers.weixin.qq.com/doc/store/shop/API/channels-shop-aftersale/aftersale/api_handlefastexchangereceipt.md
        """
        return self._request(
            "POST",
            "/channels/ec/aftersale/handlefastexchangereceipt",
            json=HandlefastexchangereceiptRequest(
                after_sale_order_id=after_sale_order_id,
                act=act,
                reject_reason=reject_reason,
                reject_reason_type=reject_reason_type,
                merchant_text=merchant_text,
                reject_confirm_exchange=reject_confirm_exchange,
                media_files=media_files,
            ).to_payload(),
            result_processor=response_parser(StatusResponse),
        )

    @validate_request
    def mmecapi_getexchangeableskulist(
        self, *, order_id: str, product_id: str, sku_id: str
    ) -> AccountResponse[MmecapiGetExchangeableskulistResponse]:
        """接口英文名：mmecapi_getexchangeableskulist

        该接口用于查询可换货列表。

        :param order_id: 订单号。
        :type order_id: str
        :param product_id: 商品ID。
        :type product_id: str
        :param sku_id: sku ID。
        :type sku_id: str
        :returns: MmecapiGetExchangeableskulistResponse 对象中的 sku_id_list 表示可换 SKU ID 列表。仅返回操作状态时为 StatusResponse。
        :rtype: AccountResponse[MmecapiGetExchangeableskulistResponse]

        https://developers.weixin.qq.com/doc/store/shop/API/channels-shop-aftersale/aftersale/api_mmecapi_getexchangeableskulist.md
        """
        return self._request(
            "POST",
            "/channels/ec/aftersale/getexchangeableskulist",
            json=MmecapiGetExchangeableskulistRequest(
                order_id=order_id, product_id=product_id, sku_id=sku_id
            ).to_payload(),
            result_processor=account_response_parser(
                MmecapiGetExchangeableskulistResponse
            ),
        )

    @validate_request
    def merchantreship(
        self, *, after_sale_order_id: str, waybill_id: str, delivery_id: str
    ) -> StatusResponse:
        """接口英文名：merchantreship

        该接口用于商家补寄发货。

        :param after_sale_order_id: 售后单号。
        :type after_sale_order_id: str
        :param waybill_id: 快递单号。
        :type waybill_id: str
        :param delivery_id: 快递公司id，通过获取快递公司列表接口获得，非主流快递公司可以填OTHER。
        :type delivery_id: str
        :returns: StatusResponse 对象，记录微信返回的操作状态。errcode 为非零值时，客户端抛出接口异常。
        :rtype: StatusResponse

        https://developers.weixin.qq.com/doc/store/shop/API/channels-shop-aftersale/aftersale/api_merchantreship.md
        """
        return self._request(
            "POST",
            "/channels/ec/aftersale/merchantreship",
            json=MerchantreshipRequest(
                after_sale_order_id=after_sale_order_id,
                waybill_id=waybill_id,
                delivery_id=delivery_id,
            ).to_payload(),
            result_processor=response_parser(StatusResponse),
        )

    @validate_request
    def merchantupdatereshipexpress(
        self, *, after_sale_order_id: str, waybill_id: str, delivery_id: str
    ) -> StatusResponse:
        """接口英文名：merchantupdatereshipexpress

        该接口用于商家更新补寄物流信息。

        :param after_sale_order_id: 售后单号。
        :type after_sale_order_id: str
        :param waybill_id: 快递单号。
        :type waybill_id: str
        :param delivery_id: 快递公司id，通过获取快递公司列表接口获得，非主流快递公司可以填OTHER。
        :type delivery_id: str
        :returns: StatusResponse 对象，记录微信返回的操作状态。errcode 为非零值时，客户端抛出接口异常。
        :rtype: StatusResponse

        https://developers.weixin.qq.com/doc/store/shop/API/channels-shop-aftersale/aftersale/api_merchantupdatereshipexpress.md
        """
        return self._request(
            "POST",
            "/channels/ec/aftersale/merchantupdatereshipexpress",
            json=MerchantupdatereshipexpressRequest(
                after_sale_order_id=after_sale_order_id,
                waybill_id=waybill_id,
                delivery_id=delivery_id,
            ).to_payload(),
            result_processor=response_parser(StatusResponse),
        )

    @validate_request
    def mmecapi_getaftersalereasonbyorder(
        self, *, order_id: str, sku_id: str
    ) -> AccountResponse[MmecapiGetAftersalereasonbyorderResponse]:
        """接口英文名：mmecapi_getaftersalereasonbyorder

        该接口用于按订单获取可选售后原因。

        :param order_id: 订单号。
        :type order_id: str
        :param sku_id: 商品 SKU ID，必须属于该订单。
        :type sku_id: str
        :returns: MmecapiGetAftersalereasonbyorderResponse 对象，包含 refund_not_ship_reason_list、refund_not_receive_reason_list、refund_receive_reason_list、refund_return_reason_list 等字段。仅返回操作状态时为 StatusResponse。
        :rtype: AccountResponse[MmecapiGetAftersalereasonbyorderResponse]

        https://developers.weixin.qq.com/doc/store/shop/API/channels-shop-aftersale/aftersale/api_mmecapi_getaftersalereasonbyorder.md
        """
        return self._request(
            "POST",
            "/channels/ec/aftersale/reason/getbyorder",
            json=MmecapiGetAftersalereasonbyorderRequest(
                order_id=order_id, sku_id=sku_id
            ).to_payload(),
            result_processor=account_response_parser(
                MmecapiGetAftersalereasonbyorderResponse
            ),
        )
