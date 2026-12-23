# Generated from src/store/api/supplier/delivery/shipping.py by tools/generate_aio_api.py.
"""微信小店供货商配送接口."""

from typing import List, Optional

from .....core.request import JSON, validate_request
from .....core.responses import response_parser
from ....models.supplier.delivery.shipping import (
    DeliverySendRequest,
    DeliveryUpdateRequest,
    StatusResponse,
)
from ..._api import StoreAPI


class ShippingAPI(StoreAPI):
    """微信小店供货商配送接口."""

    @validate_request
    async def delivery_send(
        self,
        *,
        delivery_list: List[JSON],
        ds_order_id: Optional[str] = None,
        supply_order_id: Optional[str] = None,
    ) -> StatusResponse:
        """接口英文名：delivery_send.

        该接口用于为代发单或供货单发货。

        Args:
            delivery_list (List[JSON]): 物流信息。
                每个元素使用以下字段。

                - delivery_id（str）
                - waybill_id（str，快递单号）
                - product_infos（对象列表，包裹中的商品/货品信息）
            ds_order_id (Optional[str]): 代发单号。
            supply_order_id (Optional[str]): 供货单号（与供货单号选传其一）。

        Returns:
            StatusResponse: 记录微信返回的操作状态。errcode 为非零值时，客户端抛出接口异常。

        Notes:
            https://developers.weixin.qq.com/doc/store/supplier/api/delivery/shipping/api_delivery_send.md
        """
        if (ds_order_id is None) == (supply_order_id is None):
            raise ValueError("Supply exactly one of ds_order_id and supply_order_id")
        return await self._arequest(
            "POST",
            "/channels/ec/order/dropship/supplier/delivery/send",
            json=DeliverySendRequest(
                ds_order_id=ds_order_id,
                supply_order_id=supply_order_id,
                delivery_list=delivery_list,
            ).to_payload(),
            result_processor=response_parser(StatusResponse),
        )

    @validate_request
    async def delivery_update(
        self,
        *,
        change_infos: List[JSON],
        ds_order_id: Optional[str] = None,
        supply_order_id: Optional[str] = None,
    ) -> StatusResponse:
        """接口英文名：delivery_update.

        该接口用于修改代发单或供货单的物流信息。

        Args:
            change_infos (List[JSON]): 物流修改信息。
                每个元素使用以下字段。

                - old（对象，旧物流信息）
                - new（对象，新物流信息）
            ds_order_id (Optional[str]): 代发单号。
            supply_order_id (Optional[str]): 供货单号（与代发单号选传其一）。

        Returns:
            StatusResponse: 记录微信返回的操作状态。errcode 为非零值时，客户端抛出接口异常。

        Notes:
            https://developers.weixin.qq.com/doc/store/supplier/api/delivery/shipping/api_delivery_update.md
        """
        if (ds_order_id is None) == (supply_order_id is None):
            raise ValueError("Supply exactly one of ds_order_id and supply_order_id")
        return await self._arequest(
            "POST",
            "/channels/ec/order/dropship/supplier/delivery/update",
            json=DeliveryUpdateRequest(
                ds_order_id=ds_order_id,
                supply_order_id=supply_order_id,
                change_infos=change_infos,
            ).to_payload(),
            result_processor=response_parser(StatusResponse),
        )
