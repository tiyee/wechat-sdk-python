# Generated from src/pay/api/combine_transactions/native.py by tools/generate_aio_api.py.
from typing import Optional

from wechat_sdk.core.request import validate_request
from wechat_sdk.core.responses import response_parser
from wechat_sdk.pay._resource import JSON, PayResource
from wechat_sdk.pay.models.combine_transactions.native import (
    NativePrepayRequest,
    NativePrepayResponse,
)


class NativeAPI(PayResource):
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
        """接口英文名：POST /v3/combine-transactions/native

        该接口用于创建 Native 合单支付订单并获取二维码链接。

        :param combine_out_trade_no: 合单商户订单号。
        :type combine_out_trade_no: str
        :param scene_info: 场景信息。

            - device_id（str，商户端设备号）
            - payer_client_ip（str，用户终端IP）

        :type scene_info: Optional[JSON]
        :param sub_orders: 商品单信息。
            每个元素使用以下字段。

            - mchid（str，商品单商户号）
            - attach（str，商户数据包）
            - amount（对象，商品单金额信息）
            - out_trade_no（str，商品单商户订单号）
            - description（str，商品描述）
            - settle_info（对象，结算信息）
            - goods_tag（str，订单优惠标记）

        :type sub_orders: list
        :param time_expire: 支付结束时间。
        :type time_expire: Optional[str]
        :param notify_url: 商户回调地址。
        :type notify_url: str
        :returns: NativePrepayResponse 对象中的 code_url 表示二维码链接。
        :rtype: NativePrepayResponse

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
