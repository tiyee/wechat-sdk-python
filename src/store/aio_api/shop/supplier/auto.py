# Generated from src/store/api/shop/supplier/auto.py by tools/generate_aio_api.py.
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
    @validate_request
    async def get_distribution(self) -> GetDistributionResponse:
        """接口英文名：get_distribution

        该接口用于获取分配方式。

        :returns: GetDistributionResponse 对象，包含 distribute_type、all_supplier_app_id、all_distribute_supplier_name。
        :rtype: GetDistributionResponse

        https://developers.weixin.qq.com/doc/store/shop/API/supplier/auto/api_get_distribution.md
        """
        return await self._arequest(
            "POST",
            "/channels/ec/supplier/relation/get_distribute",
            result_processor=response_parser(GetDistributionResponse),
        )

    @validate_request
    async def set_manually_distribution(self) -> StatusResponse:
        """接口英文名：set_manually_distribution

        该接口用于设置全店订单手动分配。

        :returns: StatusResponse 对象，记录微信返回的操作状态。errcode 为非零值时，客户端抛出接口异常。
        :rtype: StatusResponse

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
        """接口英文名：set_all_distribution

        该接口用于设置全店订单自动分配。

        :param supplier_app_id: 全店订单自动分配给该供货商。
        :type supplier_app_id: str
        :returns: StatusResponse 对象，记录微信返回的操作状态。errcode 为非零值时，客户端抛出接口异常。
        :rtype: StatusResponse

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
        """接口英文名：set_product_distribution

        该接口用于设置按商品自动分配。

        :param distribution_settings: 设置列表。
            每个元素使用以下字段。

            - supplier_appid（str，供货商appid）
            - product_id（数值，商品id）
            - is_distribute（bool）
            - apply_to_gift（bool）

        :type distribution_settings: List[JSON]
        :returns: StatusResponse 对象，记录微信返回的操作状态。errcode 为非零值时，客户端抛出接口异常。
        :rtype: StatusResponse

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
        """接口英文名：get_product_default_distribution

        该接口用于获取商品对应的自动分配供货商。

        :param product_id: 商品id。
        :type product_id: int
        :returns: GetProductDefaultDistributionResponse 对象，包含 exist_default_supplier、supplier_app_id。
        :rtype: GetProductDefaultDistributionResponse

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
        """接口英文名：get_product_list

        该接口用于获取按商品自动分配的商品列表。

        :param is_filter_distribute_status: 是否过滤distribute_status。
        :type is_filter_distribute_status: Optional[bool]
        :param distribute_status: 分配状态，当且仅当is_filter_distribute_status = true时生效。
        :type distribute_status: Optional[int]
        :param is_filter_supplier_app_id: 是否过滤supplier_appid。
        :type is_filter_supplier_app_id: Optional[bool]
        :param supplier_app_id: 供货商appid，当且仅当is_filter_supplier_appid = true时有效。
        :type supplier_app_id: Optional[str]
        :param limit: 单页数量。
        :type limit: Optional[int]
        :param page_context: 偏移量，分页用。
        :type page_context: Optional[str]
        :param is_filter_product_status: 是否按商品状态筛选。
        :type is_filter_product_status: Optional[bool]
        :param product_status: 商品状态。
        :type product_status: Optional[int]
        :returns: GetProductListResponse 对象，包含 page_context、total_count、list。
        :rtype: GetProductListResponse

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
