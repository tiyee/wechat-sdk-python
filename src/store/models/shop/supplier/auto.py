from typing import List, Optional, Union

from pydantic import Field

from .....core.models import (
    BaseRequest,
    BaseResponse,
    JSONNumber,
    RequestFields,
    RequestObject,
)
from .....core.models import StatusResponse as StatusResponse


class ListFields(RequestFields, total=False):
    supplier_appid: Optional[str]
    product_id: Optional[JSONNumber]
    is_distribute: Optional[bool]
    apply_to_gift: Optional[bool]


class GetDistributionResponse(BaseResponse):
    distribute_type: Optional[int] = Field(None, description="分配类型")
    all_supplier_app_id: Optional[str] = Field(
        None, alias="all_supplier_appid", description="全店订单自动分配的供货商appid"
    )
    all_distribute_supplier_name: Optional[str] = Field(
        None, description="全店订单自动分配的供货商名称"
    )


class GetProductDefaultDistributionResponse(BaseResponse):
    exist_default_supplier: Optional[bool] = Field(
        None, description="是否存在已设置自动分配的供货商"
    )
    supplier_app_id: Optional[str] = Field(
        None,
        alias="supplier_appid",
        description="设置自动分配的供货商appid，当且仅当exist_default_supplier = true时有意义",
    )


class GetProductListList(BaseResponse):
    product_id: Optional[int] = Field(None, description="商品id")
    distribute_status: Optional[int] = Field(None, description="分配状态")
    supplier_app_id: Optional[str] = Field(
        None,
        alias="supplier_appid",
        description="供货商appid，当且仅当distribute_status = 0时有意义",
    )
    supplier_name: Optional[str] = Field(
        None, description="供货商名称，当且仅当distribute_status = 0时有意义"
    )


class GetProductListResponse(BaseResponse):
    page_context: Optional[str] = Field(None, description="偏移量，分页用")
    total_count: Optional[int] = Field(None, description="总数")
    list: Optional[Union[List[GetProductListList], GetProductListList]] = Field(
        None, description="商品列表"
    )


class SetAllDistributionRequest(BaseRequest):
    supplier_app_id: str = Field(
        alias="supplier_appid", description="全店订单自动分配给该供货商。"
    )


class SetProductDistributionRequest(BaseRequest):
    list: List[RequestObject[ListFields]] = Field(description="设置列表。")


class GetProductDefaultDistributionRequest(BaseRequest):
    product_id: int = Field(description="商品id。")


class GetProductListRequest(BaseRequest):
    is_filter_distribute_status: Optional[bool] = Field(
        None, description="是否过滤distribute_status。"
    )
    distribute_status: Optional[int] = Field(
        None, description="分配状态，当且仅当is_filter_distribute_status = true时生效。"
    )
    is_filter_supplier_app_id: Optional[bool] = Field(
        None, alias="is_filter_supplier_appid", description="是否过滤supplier_appid。"
    )
    supplier_app_id: Optional[str] = Field(
        None,
        alias="supplier_appid",
        description="供货商appid，当且仅当is_filter_supplier_appid = true时有效。",
    )
    limit: Optional[int] = Field(None, description="单页数量。")
    page_context: Optional[str] = Field(None, description="偏移量，分页用。")
    is_filter_product_status: Optional[bool] = Field(
        None, description="是否按商品状态筛选。"
    )
    product_status: Optional[int] = Field(None, description="商品状态。")
