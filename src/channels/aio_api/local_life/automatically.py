# Generated from src/channels/api/local_life/automatically.py by tools/generate_aio_api.py.
from wechat_sdk.channels.aio_api._api import ChannelsAPI
from wechat_sdk.channels.models.local_life.automatically import (
    GetAfterSaleOrderRequest,
    GetAfterSaleOrderResponse,
)
from wechat_sdk.core.request import validate_request
from wechat_sdk.core.responses import response_parser


class AutomaticallyAPI(ChannelsAPI):
    @validate_request
    async def get_after_sale_order(
        self, *, after_sale_order_id: str
    ) -> GetAfterSaleOrderResponse:
        """接口英文名：getaftersaleorder

        该接口用于获取售后单。

        :param after_sale_order_id: 售后单号。
        :type after_sale_order_id: str
        :returns: GetAfterSaleOrderResponse 对象中的 after_sale_order 表示售后单。
        :rtype: GetAfterSaleOrderResponse

        https://developers.weixin.qq.com/doc/channels/api/locallife/automatically/api_getaftersaleorder.md
        """
        return await self._arequest(
            "POST",
            "/channels/ec/aftersale/getaftersaleorder",
            json=GetAfterSaleOrderRequest(
                after_sale_order_id=after_sale_order_id
            ).to_payload(),
            result_processor=response_parser(GetAfterSaleOrderResponse),
        )
