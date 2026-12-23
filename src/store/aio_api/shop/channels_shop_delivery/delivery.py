# Generated from src/store/api/shop/channels_shop_delivery/delivery.py by tools/generate_aio_api.py.
"""微信小店物流配送接口."""

from typing import List

from .....core.request import JSON, renamed_keywords, validate_request
from .....core.responses import response_parser
from ....models.shop.channels_shop_delivery.delivery import (
    DeliveryCompensationRequest,
    GetDeliveryCompanyListNewRequest,
    GetDeliveryCompanyListNewResponse,
    SendDeliveryRequest,
    StatusResponse,
)
from ..._api import StoreAPI


class DeliveryAPI(StoreAPI):
    """微信小店物流配送接口."""

    @validate_request
    async def send_delivery(
        self, *, order_id: int, delivery_list: List[JSON]
    ) -> StatusResponse:
        """接口英文名：senddelivery.

        该接口用于订单发货。

        Args:
            order_id (int): 订单id。
            delivery_list (List[JSON]): 物流信息。
                每个元素使用以下字段。

                - waybill_id（str，快递单号，deliver_type=1时必填）
                - delivery_id（str）
                - product_infos（对象列表，包裹中的商品信息）
                - deliver_type（数值）
                - course_info（对象，课程相关信息）
                - sn_info（对象，商品SN码信息，部分订单（如当面激活订单/无人机订单/国补订单）需传入SN码）

        Returns:
            StatusResponse: 记录微信返回的操作状态。errcode 为非零值时，客户端抛出接口异常。

        Notes:
            https://developers.weixin.qq.com/doc/store/shop/API/channels-shop-delivery/delivery/api_senddelivery.md
        """
        return await self._arequest(
            "POST",
            "/channels/ec/order/delivery/send",
            json=SendDeliveryRequest(
                order_id=order_id, delivery_list=delivery_list
            ).to_payload(),
            result_processor=response_parser(StatusResponse),
        )

    @validate_request
    async def delivery_compensation(
        self, *, order_id: int, delivery_list: List[JSON], reason: int
    ) -> StatusResponse:
        """接口英文名：delivery_compensation.

        该接口用于订单补发货。

        Args:
            order_id (int): 订单id。
            delivery_list (List[JSON]): 物流信息。
                每个元素使用以下字段。

                - deliver_type（数值，发货方式，1:第三方快递发货，6:自建物流发货）
                - waybill_id（str，快递单号）
                - delivery_id（str）
                - product_infos（对象列表，包裹中的商品信息）
            reason (int): 补发原因。

        Returns:
            StatusResponse: 记录微信返回的操作状态。errcode 为非零值时，客户端抛出接口异常。

        Notes:
            https://developers.weixin.qq.com/doc/store/shop/API/channels-shop-delivery/delivery/api_delivery_compensation.md
        """
        return await self._arequest(
            "POST",
            "/channels/ec/order/delivery/compensation",
            json=DeliveryCompensationRequest(
                order_id=order_id, delivery_list=delivery_list, reason=reason
            ).to_payload(),
            result_processor=response_parser(StatusResponse),
        )

    @renamed_keywords(ewaybill_only="e_waybill_only")
    @validate_request
    async def get_delivery_company_list_new(
        self, *, e_waybill_only: bool
    ) -> GetDeliveryCompanyListNewResponse:
        """接口英文名：getdeliverycompanylistnew.

        该接口用于获取快递公司列表。

        Args:
            e_waybill_only (bool): 是否仅返回支持电子面单功能的快递公司。

        Returns:
            GetDeliveryCompanyListNewResponse: company_list 表示快递公司列表。

        Notes:
            https://developers.weixin.qq.com/doc/store/shop/API/channels-shop-delivery/delivery/api_getdeliverycompanylistnew.md
        """
        return await self._arequest(
            "POST",
            "/channels/ec/order/deliverycompanylist/new/get",
            json=GetDeliveryCompanyListNewRequest(
                ewaybill_only=e_waybill_only
            ).to_payload(),
            result_processor=response_parser(GetDeliveryCompanyListNewResponse),
        )
