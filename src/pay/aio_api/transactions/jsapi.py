# Generated from src/pay/api/transactions/jsapi.py by tools/generate_aio_api.py.
from typing import Optional

from wechat_sdk.core.request import validate_request
from wechat_sdk.core.responses import response_parser
from wechat_sdk.pay._resource import JSON, PayResource
from wechat_sdk.pay.models.transactions.jsapi import (
    JSAPIPrepayRequest,
    JSAPIPrepayResponse,
)

from .requests import OrderAmount, OrderDetail, OrderPayer


class JsapiAPI(PayResource):
    @validate_request
    async def prepay(
        self,
        *,
        description: str,
        out_trade_no: str,
        time_expire: Optional[str] = None,
        attach: Optional[str] = None,
        notify_url: str,
        goods_tag: Optional[str] = None,
        support_fapiao: Optional[bool] = None,
        amount: OrderAmount,
        payer: OrderPayer,
        detail: Optional[OrderDetail] = None,
        scene_info: Optional[JSON] = None,
        settle_info: Optional[JSON] = None,
    ) -> JSAPIPrepayResponse:
        """接口英文名：POST /v3/pay/transactions/jsapi

        该接口用于创建 JSAPI 支付订单并获取预支付凭证。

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

            - openid（str，用户标识）

        :type payer: OrderPayer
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

        https://pay.weixin.qq.com/doc/v3/merchant/4012791856.md
        https://pay.weixin.qq.com/doc/v3/merchant/4012791897.md
        """
        return await self._arequest(
            "POST",
            "/v3/pay/transactions/jsapi",
            json=JSAPIPrepayRequest(
                appid=self.client._require_credential("app_id"),
                mchid=self.client.merchant.mchid,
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
