"""微信小店供货商配送的数据模型."""

from typing import List, Optional

from pydantic import Field

from .....core.models import (
    BaseRequest,
    JSONNumber,
    RequestFields,
    RequestObject,
)
from .....core.models import StatusResponse as StatusResponse


class ProductInfosFields(RequestFields, total=False):
    """商品明细.

    Attributes:
        product_id: 商品 ID。
        sku_id: SKU 标识。
        product_cnt: 商品数量。
    """

    product_id: Optional[str]
    sku_id: Optional[str]
    product_cnt: Optional[JSONNumber]


class DeliveryListFields(RequestFields, total=False):
    """物流信息条目.

    Attributes:
        delivery_id: 配送服务商 ID。
        waybill_id: 运单号。
        product_infos: 商品详情列表。
    """

    delivery_id: Optional[str]
    waybill_id: Optional[str]
    product_infos: Optional[list[ProductInfosFields]]


class OldFields(RequestFields, total=False):
    """更新前的物流信息.

    Attributes:
        delivery_id: 配送服务商 ID。
        waybill_id: 运单号。
        product_infos: 商品详情列表。
    """

    delivery_id: Optional[str]
    waybill_id: Optional[str]
    product_infos: Optional[list[ProductInfosFields]]


class NewFields(RequestFields, total=False):
    """更新后的物流信息.

    Attributes:
        delivery_id: 配送服务商 ID。
        waybill_id: 运单号。
        product_infos: 商品详情列表。
    """

    delivery_id: Optional[str]
    waybill_id: Optional[str]
    product_infos: Optional[list[ProductInfosFields]]


class ChangeInfosFields(RequestFields, total=False):
    """物流修改信息条目.

    Attributes:
        old: 原值。
        new: 新值。
    """

    old: Optional[OldFields]
    new: Optional[NewFields]


class DeliverySendRequest(BaseRequest):
    """为代发单或供货单发货的请求参数.

    Attributes:
        ds_order_id: 代发单号。
        supply_order_id: 供货单号（与供货单号选传其一）。
        delivery_list: 物流信息。
    """

    ds_order_id: Optional[str] = Field(None, description="代发单号。")
    supply_order_id: Optional[str] = Field(
        None, description="供货单号（与供货单号选传其一）。"
    )
    delivery_list: List[RequestObject[DeliveryListFields]] = Field(
        description="物流信息。"
    )


class DeliveryUpdateRequest(BaseRequest):
    """修改代发单或供货单的物流信息的请求参数.

    Attributes:
        ds_order_id: 代发单号。
        supply_order_id: 供货单号（与代发单号选传其一）。
        change_infos: 物流修改信息。
    """

    ds_order_id: Optional[str] = Field(None, description="代发单号。")
    supply_order_id: Optional[str] = Field(
        None, description="供货单号（与代发单号选传其一）。"
    )
    change_infos: List[RequestObject[ChangeInfosFields]] = Field(
        description="物流修改信息。"
    )
