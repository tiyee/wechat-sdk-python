from typing import Optional

from wechat_sdk.core.request import renamed_keywords, validate_request
from wechat_sdk.core.responses import response_parser
from wechat_sdk.pay._resource import JSON, PayResource, one_id, segment
from wechat_sdk.pay.models.partner_transactions import (
    AppPrepayResponse,
    EmptyResponse,
    H5PrepayResponse,
    JSAPIPrepayResponse,
    NativePrepayResponse,
    PartnerH5PrepayRequest,
    PartnerJSAPIPrepayRequest,
    PartnerMerchants,
    PartnerOrderResponse,
    PartnerPayer,
    PartnerPrepayRequest,
)
from wechat_sdk.pay.models.transactions.requests import OrderAmount, OrderDetail


class NativeAPI(PayResource):
    @renamed_keywords(sub_mchid="sub_mch_id", sub_appid="sub_app_id")
    @validate_request
    def prepay(
        self,
        *,
        sub_mch_id: str,
        sub_app_id: Optional[str] = None,
        description: str,
        out_trade_no: str,
        time_expire: Optional[str] = None,
        attach: Optional[str] = None,
        notify_url: str,
        goods_tag: Optional[str] = None,
        support_fapiao: Optional[bool] = None,
        amount: OrderAmount,
        detail: Optional[OrderDetail] = None,
        scene_info: Optional[JSON] = None,
        settle_info: Optional[JSON] = None,
    ) -> NativePrepayResponse:
        """接口英文名：POST /v3/pay/partner/transactions/native

        该接口用于为子商户创建 Native 支付订单并获取二维码链接。

        :param sub_mch_id: 本次收款的子商户号。
        :type sub_mch_id: str
        :param sub_app_id: 子商户应用 ID。
        :type sub_app_id: Optional[str]
        :param description: 商品描述。
        :type description: str
        :param out_trade_no: 商户订单号。
        :type out_trade_no: str
        :param time_expire: 支付结束时间。
        :type time_expire: Optional[str]
        :param attach: 商户数据包。
        :type attach: Optional[str]
        :param notify_url: 商户回调地址。
        :type notify_url: str
        :param goods_tag: 订单优惠标记。
        :type goods_tag: Optional[str]
        :param support_fapiao: 电子发票入口开放标识。
        :type support_fapiao: Optional[bool]
        :param amount: 订单金额。

            - total（int，总金额）
            - currency（str，货币类型）

        :type amount: OrderAmount
        :param detail: 商品详情。

            - cost_price（int，订单原价）
            - invoice_id（str，商品小票ID）
            - goods_detail（对象列表，单品列表）

        :type detail: Optional[OrderDetail]
        :param scene_info: 场景信息。

            - payer_client_ip（str，用户终端IP）
            - device_id（str，商户端设备号）
            - store_info（对象，商户门店信息）

        :type scene_info: Optional[JSON]
        :param settle_info: 结算信息。

            - profit_sharing（bool，分账标识）

        :type settle_info: Optional[JSON]
        :returns: NativePrepayResponse 对象中的 code_url 表示二维码链接。
        :rtype: NativePrepayResponse

        https://pay.wechatpay.cn/doc/v3/partner/4012738659
        """
        return self._request(
            "POST",
            "/v3/pay/partner/transactions/native",
            json=PartnerPrepayRequest(
                sub_mchid=sub_mch_id,
                sub_appid=sub_app_id,
                sp_appid=self.client._require_credential("app_id"),
                sp_mchid=self.client.merchant.mchid,
                description=description,
                out_trade_no=out_trade_no,
                time_expire=time_expire,
                attach=attach,
                notify_url=notify_url,
                goods_tag=goods_tag,
                support_fapiao=support_fapiao,
                amount=amount,
                detail=detail,
                scene_info=scene_info,
                settle_info=settle_info,
            ).to_payload(),
            result_processor=response_parser(NativePrepayResponse),
        )


class JsapiAPI(PayResource):
    @renamed_keywords(sub_mchid="sub_mch_id", sub_appid="sub_app_id")
    @validate_request
    def prepay(
        self,
        *,
        sub_mch_id: str,
        sub_app_id: Optional[str] = None,
        description: str,
        out_trade_no: str,
        time_expire: Optional[str] = None,
        attach: Optional[str] = None,
        notify_url: str,
        goods_tag: Optional[str] = None,
        support_fapiao: Optional[bool] = None,
        amount: OrderAmount,
        payer: PartnerPayer,
        detail: Optional[OrderDetail] = None,
        scene_info: Optional[JSON] = None,
        settle_info: Optional[JSON] = None,
    ) -> JSAPIPrepayResponse:
        """接口英文名：POST /v3/pay/partner/transactions/jsapi

        该接口用于为子商户创建 JSAPI 支付订单并获取预支付凭证。

        :param sub_mch_id: 本次收款的子商户号。
        :type sub_mch_id: str
        :param sub_app_id: 子商户应用 ID。
        :type sub_app_id: Optional[str]
        :param description: 商品描述。
        :type description: str
        :param out_trade_no: 商户订单号。
        :type out_trade_no: str
        :param time_expire: 支付结束时间。
        :type time_expire: Optional[str]
        :param attach: 商户数据包。
        :type attach: Optional[str]
        :param notify_url: 商户回调地址。
        :type notify_url: str
        :param goods_tag: 订单优惠标记。
        :type goods_tag: Optional[str]
        :param support_fapiao: 电子发票入口开放标识。
        :type support_fapiao: Optional[bool]
        :param amount: 订单金额。

            - total（int，总金额）
            - currency（str，货币类型）

        :type amount: OrderAmount
        :param payer: 支付者信息。

            - sp_openid 和 sub_openid 二选一。使用 sub_openid 时同时提供 sub_appid。

        :type payer: PartnerPayer
        :param detail: 商品详情。

            - cost_price（int，订单原价）
            - invoice_id（str，商品小票ID）
            - goods_detail（对象列表，单品列表）

        :type detail: Optional[OrderDetail]
        :param scene_info: 场景信息。

            - payer_client_ip（str，用户终端IP）
            - device_id（str，商户端设备号）
            - store_info（对象，商户门店信息）

        :type scene_info: Optional[JSON]
        :param settle_info: 结算信息。

            - profit_sharing（bool，分账标识）

        :type settle_info: Optional[JSON]
        :returns: JSAPIPrepayResponse 对象中的 prepay_id 表示预支付交易会话标识。
        :rtype: JSAPIPrepayResponse

        https://pay.wechatpay.cn/doc/v3/partner/4012738519
        https://pay.wechatpay.cn/doc/v3/partner/4012759974
        """
        return self._request(
            "POST",
            "/v3/pay/partner/transactions/jsapi",
            json=PartnerJSAPIPrepayRequest(
                sub_mchid=sub_mch_id,
                sub_appid=sub_app_id,
                sp_appid=self.client._require_credential("app_id"),
                sp_mchid=self.client.merchant.mchid,
                description=description,
                out_trade_no=out_trade_no,
                time_expire=time_expire,
                attach=attach,
                notify_url=notify_url,
                goods_tag=goods_tag,
                support_fapiao=support_fapiao,
                amount=amount,
                payer=payer,
                detail=detail,
                scene_info=scene_info,
                settle_info=settle_info,
            ).to_payload(),
            result_processor=response_parser(JSAPIPrepayResponse),
        )


class AppAPI(PayResource):
    @renamed_keywords(sub_mchid="sub_mch_id", sub_appid="sub_app_id")
    @validate_request
    def prepay(
        self,
        *,
        sub_mch_id: str,
        sub_app_id: Optional[str] = None,
        description: str,
        out_trade_no: str,
        time_expire: Optional[str] = None,
        attach: Optional[str] = None,
        notify_url: str,
        goods_tag: Optional[str] = None,
        support_fapiao: Optional[bool] = None,
        amount: OrderAmount,
        detail: Optional[OrderDetail] = None,
        scene_info: Optional[JSON] = None,
        settle_info: Optional[JSON] = None,
    ) -> AppPrepayResponse:
        """接口英文名：POST /v3/pay/partner/transactions/app

        该接口用于为子商户创建 APP 支付订单并获取预支付凭证。

        :param sub_mch_id: 本次收款的子商户号。
        :type sub_mch_id: str
        :param sub_app_id: 子商户应用 ID。
        :type sub_app_id: Optional[str]
        :param description: 商品描述。
        :type description: str
        :param out_trade_no: 商户订单号。
        :type out_trade_no: str
        :param time_expire: 支付结束时间。
        :type time_expire: Optional[str]
        :param attach: 商户数据包。
        :type attach: Optional[str]
        :param notify_url: 商户回调地址。
        :type notify_url: str
        :param goods_tag: 订单优惠标记。
        :type goods_tag: Optional[str]
        :param support_fapiao: 电子发票入口开放标识。
        :type support_fapiao: Optional[bool]
        :param amount: 订单金额。

            - total（int，总金额）
            - currency（str，货币类型）

        :type amount: OrderAmount
        :param detail: 商品详情。

            - cost_price（int，订单原价）
            - invoice_id（str，商品小票ID）
            - goods_detail（列表，单品列表）

        :type detail: Optional[OrderDetail]
        :param scene_info: 场景信息。

            - payer_client_ip（str，用户终端IP）
            - device_id（str，商户端设备号）
            - store_info（对象，商户门店信息）

        :type scene_info: Optional[JSON]
        :param settle_info: 结算信息。

            - profit_sharing（bool，分账标识）

        :type settle_info: Optional[JSON]
        :returns: AppPrepayResponse 对象中的 prepay_id 表示预支付交易会话标识。
        :rtype: AppPrepayResponse

        https://pay.wechatpay.cn/doc/v3/partner/4013080231
        """
        return self._request(
            "POST",
            "/v3/pay/partner/transactions/app",
            json=PartnerPrepayRequest(
                sub_mchid=sub_mch_id,
                sub_appid=sub_app_id,
                sp_appid=self.client._require_credential("app_id"),
                sp_mchid=self.client.merchant.mchid,
                description=description,
                out_trade_no=out_trade_no,
                time_expire=time_expire,
                attach=attach,
                notify_url=notify_url,
                goods_tag=goods_tag,
                support_fapiao=support_fapiao,
                amount=amount,
                detail=detail,
                scene_info=scene_info,
                settle_info=settle_info,
            ).to_payload(),
            result_processor=response_parser(AppPrepayResponse),
        )


class H5API(PayResource):
    @renamed_keywords(sub_mchid="sub_mch_id", sub_appid="sub_app_id")
    @validate_request
    def prepay(
        self,
        *,
        sub_mch_id: str,
        sub_app_id: Optional[str] = None,
        description: str,
        out_trade_no: str,
        time_expire: Optional[str] = None,
        attach: Optional[str] = None,
        notify_url: str,
        goods_tag: Optional[str] = None,
        support_fapiao: Optional[bool] = None,
        amount: OrderAmount,
        detail: Optional[OrderDetail] = None,
        scene_info: JSON,
        settle_info: Optional[JSON] = None,
    ) -> H5PrepayResponse:
        """接口英文名：POST /v3/pay/partner/transactions/h5

        该接口用于为子商户创建 H5 支付订单并获取支付跳转链接。

        :param sub_mch_id: 本次收款的子商户号。
        :type sub_mch_id: str
        :param sub_app_id: 子商户应用 ID。
        :type sub_app_id: Optional[str]
        :param description: 商品描述。
        :type description: str
        :param out_trade_no: 商户订单号。
        :type out_trade_no: str
        :param time_expire: 交易结束时间。
        :type time_expire: Optional[str]
        :param attach: 商户数据包。
        :type attach: Optional[str]
        :param notify_url: 商户回调地址。
        :type notify_url: str
        :param goods_tag: 订单优惠标记。
        :type goods_tag: Optional[str]
        :param support_fapiao: 电子发票入口开放标识。
        :type support_fapiao: Optional[bool]
        :param amount: 订单金额。

            - total（int，总金额）
            - currency（str，货币类型）

        :type amount: OrderAmount
        :param detail: 商品详情。

            - cost_price（int，订单原价）
            - invoice_id（str，商品小票ID）
            - goods_detail（对象列表，单品列表）

        :type detail: Optional[OrderDetail]
        :param scene_info: 场景信息。

            - payer_client_ip（str，用户终端IP）
            - device_id（str，商户端设备号）
            - store_info（对象，商户门店信息）
            - h5_info（对象，H5场景信息）

        :type scene_info: JSON
        :param settle_info: 结算信息。

            - profit_sharing（bool，分账标识）

        :type settle_info: Optional[JSON]
        :returns: H5PrepayResponse 对象中的 h5_url 表示支付跳转链接。
        :rtype: H5PrepayResponse

        https://pay.wechatpay.cn/doc/v3/partner/4012738604
        """
        return self._request(
            "POST",
            "/v3/pay/partner/transactions/h5",
            json=PartnerH5PrepayRequest(
                sub_mchid=sub_mch_id,
                sub_appid=sub_app_id,
                sp_appid=self.client._require_credential("app_id"),
                sp_mchid=self.client.merchant.mchid,
                description=description,
                out_trade_no=out_trade_no,
                time_expire=time_expire,
                attach=attach,
                notify_url=notify_url,
                goods_tag=goods_tag,
                support_fapiao=support_fapiao,
                amount=amount,
                detail=detail,
                scene_info=scene_info,
                settle_info=settle_info,
            ).to_payload(),
            result_processor=response_parser(H5PrepayResponse),
        )


class PartnerTransactionsAPI(PayResource):
    def _init_children(self) -> None:
        self.app = AppAPI(self.client)
        self.h5 = H5API(self.client)
        self.jsapi = JsapiAPI(self.client)
        self.native = NativeAPI(self.client)

    @renamed_keywords(sub_mchid="sub_mch_id")
    @validate_request
    def get_order(
        self,
        *,
        sub_mch_id: str,
        transaction_id: Optional[str] = None,
        out_trade_no: Optional[str] = None,
    ) -> PartnerOrderResponse:
        """接口英文名：GET /v3/pay/partner/transactions/id/{transaction_id}

        该接口用于按微信支付订单号或商户订单号查询子商户支付订单。

        :param transaction_id: 微信支付订单号。
        :type transaction_id: Optional[str]
        :param out_trade_no: 商户订单号，与 transaction_id 二选一。
        :type out_trade_no: Optional[str]
        :param sub_mch_id: 本次收款的子商户号。
        :type sub_mch_id: str
        :returns: PartnerOrderResponse 对象。订单的 trade_state 和商户订单号。付款人信息在 payer 中，amount 内的金额以分为单位。
        :rtype: PartnerOrderResponse
        :raises ValueError: 未指定订单号、同时指定两种订单号或传入空标识。

        https://pay.wechatpay.cn/doc/v3/partner/4012738964
        传入 out_trade_no 时使用 GET /v3/pay/partner/transactions/out-trade-no/{out_trade_no}。
        https://pay.wechatpay.cn/doc/v3/partner/4012739008
        """
        selected = one_id(transaction_id=transaction_id, out_trade_no=out_trade_no)
        if "transaction_id" in selected:
            path = f"/v3/pay/partner/transactions/id/{segment(transaction_id)}"
        else:
            path = f"/v3/pay/partner/transactions/out-trade-no/{segment(out_trade_no)}"
        return self._request(
            "GET",
            path,
            params=PartnerMerchants(
                sp_mchid=self.client.merchant.mchid, sub_mchid=sub_mch_id
            ).to_payload(),
            result_processor=response_parser(PartnerOrderResponse),
        )

    @renamed_keywords(sub_mchid="sub_mch_id")
    @validate_request
    def close_order(
        self,
        *,
        sub_mch_id: str,
        out_trade_no: str,
    ) -> EmptyResponse:
        """接口英文名：POST /v3/pay/partner/transactions/out-trade-no/{out_trade_no}/close

        该接口用于按商户订单号关闭尚未支付的子商户支付订单。

        :param out_trade_no: 商户订单号。
        :type out_trade_no: str
        :param sub_mch_id: 本次收款的子商户号。
        :type sub_mch_id: str
        :returns: EmptyResponse 对象。微信支付成功响应没有包体。
        :rtype: EmptyResponse

        https://pay.wechatpay.cn/doc/v3/partner/4012760108
        """
        return self._request(
            "POST",
            f"/v3/pay/partner/transactions/out-trade-no/{segment(out_trade_no)}/close",
            json=PartnerMerchants(
                sp_mchid=self.client.merchant.mchid, sub_mchid=sub_mch_id
            ).to_payload(),
            result_processor=response_parser(EmptyResponse),
        )
