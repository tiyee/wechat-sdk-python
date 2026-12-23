# Generated from src/pay/api/transactions/h5.py by tools/generate_aio_api.py.
"""微信支付普通商户 H5 支付接口."""

from typing import Optional

from ....core.request import validate_request
from ....core.responses import response_parser
from ..._resource import JSON, PayResource
from ...models.transactions.h5 import (
    H5PrepayRequest,
    H5PrepayResponse,
)
from .requests import OrderAmount, OrderDetail


class H5API(PayResource):
    """微信支付普通商户 H5 支付接口."""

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
        detail: Optional[OrderDetail] = None,
        scene_info: JSON,
        settle_info: Optional[JSON] = None,
    ) -> H5PrepayResponse:
        """接口英文名：POST /v3/pay/transactions/h5.

        该接口用于创建 H5 支付订单并获取支付跳转链接。

        Args:
            description (str): 商品描述。
            out_trade_no (str): 商户订单号。
            time_expire (Optional[str]): 交易结束时间。
            attach (Optional[str]): 商户数据包。
            notify_url (str): 商户回调地址。
            goods_tag (Optional[str]): 订单优惠标记。
            support_fapiao (Optional[bool]): 电子发票入口开放标识。
            amount (OrderAmount): 订单金额。

                - total（int，总金额）
                - currency（str，货币类型）
            detail (Optional[OrderDetail]): 商品详情。

                - cost_price（int，订单原价）
                - invoice_id（str，商品小票ID）
                - goods_detail（对象列表，单品列表）
            scene_info (JSON): 场景信息。

                - payer_client_ip（str，用户终端IP）
                - device_id（str，商户端设备号）
                - store_info（对象，商户门店信息）
                - h5_info（对象，H5场景信息）
            settle_info (Optional[JSON]): 结算信息。

                - profit_sharing（bool，分账标识）

        Returns:
            H5PrepayResponse: h5_url 表示支付跳转链接。

        Notes:
            https://pay.weixin.qq.com/doc/v3/merchant/4012791834.md
        """
        return await self._arequest(
            "POST",
            "/v3/pay/transactions/h5",
            json=H5PrepayRequest(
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
                detail=detail,
                scene_info=scene_info,
                settle_info=settle_info,
            ).to_payload(),
            result_processor=response_parser(H5PrepayResponse),
        )
