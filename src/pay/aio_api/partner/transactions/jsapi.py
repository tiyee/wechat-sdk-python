# Generated from src/pay/api/partner/transactions/jsapi.py by tools/generate_aio_api.py.
from typing import Optional

from wechat_sdk.core.request import renamed_keywords, validate_request
from wechat_sdk.core.responses import response_parser
from wechat_sdk.pay._resource import JSON, PayResource
from wechat_sdk.pay.models.partner.transactions.jsapi import (
    JSAPIPrepayResponse,
    PartnerJSAPIPrepayRequest,
    PartnerPayer,
)
from wechat_sdk.pay.models.transactions.requests import OrderAmount, OrderDetail


class JsapiAPI(PayResource):
    @renamed_keywords(sub_mchid="sub_mch_id", sub_appid="sub_app_id")
    @validate_request
    async def prepay(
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
        return await self._arequest(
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
