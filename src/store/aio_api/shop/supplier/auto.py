# Generated from src/store/api/shop/supplier/auto.py by tools/generate_aio_api.py.
"""微信小店供货商订单分配接口."""

from typing import List, Optional

from .....core.request import JSON, renamed_keywords, validate_request
from .....core.responses import response_parser
from ....models.shop.supplier.auto import (
    GetDistributionResponse,
    GetProductDefaultDistributionRequest,
    GetProductDefaultDistributionResponse,
    GetProductListRequest,
    GetProductListResponse,
    SetAllDistributionRequest,
    SetProductDistributionRequest,
    StatusResponse,
)
from ..._api import StoreAPI


class AutoAPI(StoreAPI):
    """微信小店供货商订单分配接口."""

    @validate_request
    async def get_distribution(self) -> GetDistributionResponse:
        """接口英文名：get_distribution.

        该接口用于获取分配方式。

        Returns:
            GetDistributionResponse: 包含 distribute_type、all_supplier_app_id、all_distribute_supplier_name。

        Notes:
            https://developers.weixin.qq.com/doc/store/shop/API/supplier/auto/api_get_distribution.md
        """
        return await self._arequest(
            "POST",
            "/channels/ec/supplier/relation/get_distribute",
            result_processor=response_parser(GetDistributionResponse),
        )

    @validate_request
    async def set_manually_distribution(self) -> StatusResponse:
        """接口英文名：set_manually_distribution.

        该接口用于设置全店订单手动分配。

        Returns:
            StatusResponse: 记录微信返回的操作状态。errcode 为非零值时，客户端抛出接口异常。

        Notes:
            https://developers.weixin.qq.com/doc/store/shop/API/supplier/auto/api_set_manually_distribution.md
        """
        return await self._arequest(
            "POST",
            "/channels/ec/supplier/relation/set_manually_distribute",
            result_processor=response_parser(StatusResponse),
        )

    @renamed_keywords(supplier_appid="supplier_app_id")
    @validate_request
    async def set_all_distribution(self, *, supplier_app_id: str) -> StatusResponse:
        """接口英文名：set_all_distribution.

        该接口用于设置全店订单自动分配。

        Args:
            supplier_app_id (str): 全店订单自动分配给该供货商。

        Returns:
            StatusResponse: 记录微信返回的操作状态。errcode 为非零值时，客户端抛出接口异常。

        Notes:
            https://developers.weixin.qq.com/doc/store/shop/API/supplier/auto/api_set_all_distribution.md
        """
        return await self._arequest(
            "POST",
            "/channels/ec/supplier/relation/set_all_distribution",
            json=SetAllDistributionRequest(supplier_appid=supplier_app_id).to_payload(),
            result_processor=response_parser(StatusResponse),
        )

    @renamed_keywords(list="distribution_settings")
    @validate_request
    async def set_product_distribution(
        self, *, distribution_settings: List[JSON]
    ) -> StatusResponse:
        """接口英文名：set_product_distribution.

        该接口用于设置按商品自动分配。

        Args:
            distribution_settings (List[JSON]): 设置列表。
                每个元素使用以下字段。

                - supplier_appid（str，供货商appid）
                - product_id（数值，商品id）
                - is_distribute（bool）
                - apply_to_gift（bool）

        Returns:
            StatusResponse: 记录微信返回的操作状态。errcode 为非零值时，客户端抛出接口异常。

        Notes:
            https://developers.weixin.qq.com/doc/store/shop/API/supplier/auto/api_set_product_distribution.md
        """
        return await self._arequest(
            "POST",
            "/channels/ec/supplier/relation/set_product_distribute",
            json=SetProductDistributionRequest(list=distribution_settings).to_payload(),
            result_processor=response_parser(StatusResponse),
        )

    @validate_request
    async def get_product_default_distribution(
        self, *, product_id: int
    ) -> GetProductDefaultDistributionResponse:
        """接口英文名：get_product_default_distribution.

        该接口用于获取商品对应的自动分配供货商。

        Args:
            product_id (int): 商品id。

        Returns:
            GetProductDefaultDistributionResponse: 包含 exist_default_supplier、supplier_app_id。

        Notes:
            https://developers.weixin.qq.com/doc/store/shop/API/supplier/auto/api_get_product_default_distribution.md
        """
        return await self._arequest(
            "POST",
            "/channels/ec/supplier/relation/get_product_default_distribute",
            json=GetProductDefaultDistributionRequest(
                product_id=product_id
            ).to_payload(),
            result_processor=response_parser(GetProductDefaultDistributionResponse),
        )

    @renamed_keywords(
        is_filter_supplier_appid="is_filter_supplier_app_id",
        supplier_appid="supplier_app_id",
    )
    @validate_request
    async def get_product_list(
        self,
        *,
        is_filter_distribute_status: Optional[bool] = None,
        distribute_status: Optional[int] = None,
        is_filter_supplier_app_id: Optional[bool] = None,
        supplier_app_id: Optional[str] = None,
        limit: Optional[int] = None,
        page_context: Optional[str] = None,
        is_filter_product_status: Optional[bool] = None,
        product_status: Optional[int] = None,
    ) -> GetProductListResponse:
        """接口英文名：get_product_list.

        该接口用于获取按商品自动分配的商品列表。

        Args:
            is_filter_distribute_status (Optional[bool]): 是否过滤distribute_status。
            distribute_status (Optional[int]): 分配状态，当且仅当is_filter_distribute_status = true时生效。
            is_filter_supplier_app_id (Optional[bool]): 是否过滤supplier_appid。
            supplier_app_id (Optional[str]): 供货商appid，当且仅当is_filter_supplier_appid = true时有效。
            limit (Optional[int]): 单页数量。
            page_context (Optional[str]): 偏移量，分页用。
            is_filter_product_status (Optional[bool]): 是否按商品状态筛选。
            product_status (Optional[int]): 商品状态。

        Returns:
            GetProductListResponse: 包含 page_context、total_count、list。

        Notes:
            https://developers.weixin.qq.com/doc/store/shop/API/supplier/auto/api_get_product_list.md
        """
        return await self._arequest(
            "POST",
            "/channels/ec/supplier/relation/get_product_list",
            json=GetProductListRequest(
                is_filter_distribute_status=is_filter_distribute_status,
                distribute_status=distribute_status,
                is_filter_supplier_appid=is_filter_supplier_app_id,
                supplier_appid=supplier_app_id,
                limit=limit,
                page_context=page_context,
                is_filter_product_status=is_filter_product_status,
                product_status=product_status,
            ).to_payload(),
            result_processor=response_parser(GetProductListResponse),
        )
