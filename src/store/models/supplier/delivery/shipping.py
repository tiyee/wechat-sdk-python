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
    product_id: Optional[str]
    sku_id: Optional[str]
    product_cnt: Optional[JSONNumber]


class DeliveryListFields(RequestFields, total=False):
    delivery_id: Optional[str]
    waybill_id: Optional[str]
    product_infos: Optional[list[ProductInfosFields]]


class OldFields(RequestFields, total=False):
    delivery_id: Optional[str]
    waybill_id: Optional[str]
    product_infos: Optional[list[ProductInfosFields]]


class NewFields(RequestFields, total=False):
    delivery_id: Optional[str]
    waybill_id: Optional[str]
    product_infos: Optional[list[ProductInfosFields]]


class ChangeInfosFields(RequestFields, total=False):
    old: Optional[OldFields]
    new: Optional[NewFields]


class DeliverySendRequest(BaseRequest):
    ds_order_id: Optional[str] = Field(None, description="代发单号。")
    supply_order_id: Optional[str] = Field(
        None, description="供货单号（与供货单号选传其一）。"
    )
    delivery_list: List[RequestObject[DeliveryListFields]] = Field(
        description="物流信息。"
    )


class DeliveryUpdateRequest(BaseRequest):
    ds_order_id: Optional[str] = Field(None, description="代发单号。")
    supply_order_id: Optional[str] = Field(
        None, description="供货单号（与代发单号选传其一）。"
    )
    change_infos: List[RequestObject[ChangeInfosFields]] = Field(
        description="物流修改信息。"
    )
