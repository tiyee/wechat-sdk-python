# Generated from src/pay/api/combine_transactions/native.py by tools/generate_aio_api.py.
"""微信支付合单 Native 支付接口."""

from typing import Optional

from ....core.request import validate_request
from ....core.responses import response_parser
from ..._resource import JSON, PayResource
from ...models.combine_transactions.native import (
    NativePrepayRequest,
    NativePrepayResponse,
)


class NativeAPI(PayResource):
    """微信支付合单 Native 支付接口."""

    @validate_request
    async def prepay(
        self,
        *,
        combine_out_trade_no: str,
        scene_info: Optional[JSON] = None,
        sub_orders: list,
        time_expire: Optional[str] = None,
        notify_url: str,
    ) -> NativePrepayResponse:
        """接口英文名：POST /v3/combine-transactions/native.

        该接口用于创建 Native 合单支付订单并获取二维码链接。

        Args:
            combine_out_trade_no (str): 合单商户订单号。
            scene_info (Optional[JSON]): 场景信息。

                - device_id（str，商户端设备号）
                - payer_client_ip（str，用户终端IP）
            sub_orders (list): 商品单信息。
                每个元素使用以下字段。

                - mchid（str，商品单商户号）
                - attach（str，商户数据包）
                - amount（对象，商品单金额信息）
                - out_trade_no（str，商品单商户订单号）
                - description（str，商品描述）
                - settle_info（对象，结算信息）
                - goods_tag（str，订单优惠标记）
            time_expire (Optional[str]): 支付结束时间。
            notify_url (str): 商户回调地址。

        Returns:
            NativePrepayResponse: code_url 表示二维码链接。

        Notes:
            https://pay.weixin.qq.com/doc/v3/merchant/4012556982.md
        """
        return await self._arequest(
            "POST",
            "/v3/combine-transactions/native",
            json=NativePrepayRequest(
                combine_appid=self.client._require_credential("app_id"),
                combine_out_trade_no=combine_out_trade_no,
                combine_mchid=self.client.merchant.mchid,
                scene_info=scene_info,
                sub_orders=sub_orders,
                time_expire=time_expire,
                notify_url=notify_url,
            ).to_payload(),
            result_processor=response_parser(NativePrepayResponse),
        )
