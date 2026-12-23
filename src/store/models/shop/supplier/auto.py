"""微信小店供货商订单分配的数据模型."""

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
    """设置条目.

    Attributes:
        supplier_appid: 供货商 AppID。
        product_id: 商品 ID。
        is_distribute: 是否参与分销。
        apply_to_gift: 是否同时适用于赠品。
    """

    supplier_appid: Optional[str]
    product_id: Optional[JSONNumber]
    is_distribute: Optional[bool]
    apply_to_gift: Optional[bool]


class GetDistributionResponse(BaseResponse):
    """获取分配方式的响应数据.

    Attributes:
        distribute_type: 分配类型。
        all_supplier_app_id: 全店订单自动分配的供货商appid。协议字段为 all_supplier_appid。
        all_distribute_supplier_name: 全店订单自动分配的供货商名称。
    """

    distribute_type: Optional[int] = Field(None, description="分配类型")
    all_supplier_app_id: Optional[str] = Field(
        None, alias="all_supplier_appid", description="全店订单自动分配的供货商appid"
    )
    all_distribute_supplier_name: Optional[str] = Field(
        None, description="全店订单自动分配的供货商名称"
    )


class GetProductDefaultDistributionResponse(BaseResponse):
    """获取商品对应的自动分配供货商的响应数据.

    Attributes:
        exist_default_supplier: 是否存在已设置自动分配的供货商。
        supplier_app_id: 设置自动分配的供货商appid，当且仅当exist_default_supplier = true时有意义。协议字段为 supplier_appid。
    """

    exist_default_supplier: Optional[bool] = Field(
        None, description="是否存在已设置自动分配的供货商"
    )
    supplier_app_id: Optional[str] = Field(
        None,
        alias="supplier_appid",
        description="设置自动分配的供货商appid，当且仅当exist_default_supplier = true时有意义",
    )


class GetProductListList(BaseResponse):
    """商品条目.

    Attributes:
        product_id: 商品id。
        distribute_status: 分配状态。
        supplier_app_id: 供货商appid，当且仅当distribute_status = 0时有意义。协议字段为 supplier_appid。
        supplier_name: 供货商名称，当且仅当distribute_status = 0时有意义。
    """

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
    """获取按商品自动分配的商品列表的响应数据.

    Attributes:
        page_context: 偏移量，分页用。
        total_count: 总数。
        list: 商品列表。
    """

    page_context: Optional[str] = Field(None, description="偏移量，分页用")
    total_count: Optional[int] = Field(None, description="总数")
    list: Optional[Union[List[GetProductListList], GetProductListList]] = Field(
        None, description="商品列表"
    )


class SetAllDistributionRequest(BaseRequest):
    """设置全店订单自动分配的请求参数.

    Attributes:
        supplier_app_id: 全店订单自动分配给该供货商。协议字段为 supplier_appid。
    """

    supplier_app_id: str = Field(
        alias="supplier_appid", description="全店订单自动分配给该供货商。"
    )


class SetProductDistributionRequest(BaseRequest):
    """设置按商品自动分配的请求参数.

    Attributes:
        list: 设置列表。
    """

    list: List[RequestObject[ListFields]] = Field(description="设置列表。")


class GetProductDefaultDistributionRequest(BaseRequest):
    """获取商品对应的自动分配供货商的请求参数.

    Attributes:
        product_id: 商品id。
    """

    product_id: int = Field(description="商品id。")


class GetProductListRequest(BaseRequest):
    """获取按商品自动分配的商品列表的请求参数.

    Attributes:
        is_filter_distribute_status: 是否过滤distribute_status。
        distribute_status: 分配状态，当且仅当is_filter_distribute_status = true时生效。
        is_filter_supplier_app_id: 是否过滤supplier_appid。协议字段为 is_filter_supplier_appid。
        supplier_app_id: 供货商appid，当且仅当is_filter_supplier_appid = true时有效。
        limit: 单页数量。
        page_context: 偏移量，分页用。
        is_filter_product_status: 是否按商品状态筛选。
        product_status: 商品状态。
    """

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
