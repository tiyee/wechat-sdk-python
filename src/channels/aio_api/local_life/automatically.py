# Generated from src/channels/api/local_life/automatically.py by tools/generate_aio_api.py.
"""视频号本地生活售后单查询接口."""

from ....core.request import validate_request
from ....core.responses import response_parser
from ...models.local_life.automatically import (
    GetAfterSaleOrderRequest,
    GetAfterSaleOrderResponse,
)
from .._api import ChannelsAPI


class AutomaticallyAPI(ChannelsAPI):
    """视频号本地生活售后单查询接口."""

    @validate_request
    async def get_after_sale_order(
        self, *, after_sale_order_id: str
    ) -> GetAfterSaleOrderResponse:
        """接口英文名：getaftersaleorder.

        该接口用于获取售后单。

        Args:
            after_sale_order_id (str): 售后单号。

        Returns:
            GetAfterSaleOrderResponse: after_sale_order 表示售后单。

        Notes:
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
