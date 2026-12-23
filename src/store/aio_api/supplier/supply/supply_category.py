# Generated from src/store/api/supplier/supply/supply_category.py by tools/generate_aio_api.py.
"""微信小店供货类目接口."""

from typing import Optional

from .....core.request import JSON, validate_request
from .....core.responses import response_parser
from ....models.supplier.supply.supply_category import (
    AddCategoryRequest,
    AddCategoryResponse,
    CancelAuditCategoryRequest,
    GetAllCategoryResponse,
    GetBizCatFlowDetailRequest,
    GetBizCatFlowDetailResponse,
    GetBizCatFlowListRequest,
    GetBizCatFlowListResponse,
    GetCategoryDetailRequest,
    GetCategoryDetailResponse,
    GetCategoryRelationDetailRequest,
    GetCategoryRelationDetailResponse,
    GetCategoryRelationListRequest,
    GetCategoryRelationListResponse,
    StatusResponse,
)
from ..._api import StoreAPI


class SupplyCategoryAPI(StoreAPI):
    """微信小店供货类目接口."""

    @validate_request
    async def get_all_category(self) -> GetAllCategoryResponse:
        """接口英文名：getallcategory.

        该接口用于获取所有类目。

        Returns:
            GetAllCategoryResponse: 包含 cats、cats_v2。

        Notes:
            https://developers.weixin.qq.com/doc/store/supplier/api/supply/supply-category/api_getallcategory.md
        """
        return await self._arequest(
            "POST",
            "/shop/ec/category/all",
            result_processor=response_parser(GetAllCategoryResponse),
        )

    @validate_request
    async def get_category_detail(self, *, cat_id: int) -> GetCategoryDetailResponse:
        """接口英文名：getcategorydetail.

        该接口用于获取类目信息。

        Args:
            cat_id (int): 品类ID（叶子类目ID）。

        Returns:
            GetCategoryDetailResponse: 包含 info、attr、product_qua_list。

        Notes:
            https://developers.weixin.qq.com/doc/store/supplier/api/supply/supply-category/api_getcategorydetail.md
        """
        return await self._arequest(
            "POST",
            "/shop/ec/category/detail",
            json=GetCategoryDetailRequest(cat_id=cat_id).to_payload(),
            result_processor=response_parser(GetCategoryDetailResponse),
        )

    @validate_request
    async def add_category(self, *, category_info: JSON) -> AddCategoryResponse:
        """接口英文名：addcategory.

        该接口用于申请类目。

        Args:
            category_info (JSON): 商品类目信息。

                - level1（数值，一级类目ID）
                - level2（数值，二级类目ID）
                - level3（数值，三级类目ID）
                - cats_v2（对象列表，类目树）
                - certificate（列表）
                - baobeihan（列表，报备函，图片fileid，图片类型，最多不超过10张）
                - jingyingzhengming（列表，经营证明，图片fileid，图片类型，最多不超过10张）
                - daihuokoubei（列表，带货口碑，图片fileid，图片类型，最多不超过10张）
                - ruzhuzhizhi（列表，入住资质，图片fileid，图片类型，最多不超过10张）
                - jingyingliushui（列表，经营流水，图片fileid，图片类型，最多不超过10张）
                - buchongcailiao（列表，补充材料，图片fileid，图片类型，最多不超过10张）
                - jingyingpingtai（str）
                - zhanghaomingcheng（str，账号名称）
                - brand_list（对象列表）
                - license_group_list（对象列表，证照组）
                - is_new_apply_cat（bool，是否为新版证照组申请）

        Returns:
            AddCategoryResponse: audit_id 表示审核单id。

        Notes:
            https://developers.weixin.qq.com/doc/store/supplier/api/supply/supply-category/api_addcategory.md
        """
        return await self._arequest(
            "POST",
            "/channels/ec/category/add",
            json=AddCategoryRequest(category_info=category_info).to_payload(),
            result_processor=response_parser(AddCategoryResponse),
        )

    @validate_request
    async def cancel_audit_category(self, *, audit_id: str) -> StatusResponse:
        """接口英文名：cancelauditcategory.

        该接口用于撤销类目审核。

        Args:
            audit_id (str): 提交审核时返回的id，申请类目接口获得。

        Returns:
            StatusResponse: 记录微信返回的操作状态。errcode 为非零值时，客户端抛出接口异常。

        Notes:
            https://developers.weixin.qq.com/doc/store/supplier/api/supply/supply-category/api_cancelauditcategory.md
        """
        return await self._arequest(
            "POST",
            "/shop/ec/category/audit/cancel",
            json=CancelAuditCategoryRequest(audit_id=audit_id).to_payload(),
            result_processor=response_parser(StatusResponse),
        )

    @validate_request
    async def get_category_relation_list(
        self, *, is_filter_status: bool, status: Optional[int] = None
    ) -> GetCategoryRelationListResponse:
        """接口英文名：getcategoryrelationlist.

        该接口用于获取店铺的类目权限列表。

        Args:
            is_filter_status (bool): 是否过滤状态。
            status (Optional[int]): 当is_filter_status = true时，过滤的状态。

        Returns:
            GetCategoryRelationListResponse: list 表示店铺类目权限列表。

        Notes:
            https://developers.weixin.qq.com/doc/store/supplier/api/supply/supply-category/api_getcategoryrelationlist.md
        """
        return await self._arequest(
            "POST",
            "/shop/ec/category/get_category_relation_list",
            json=GetCategoryRelationListRequest(
                is_filter_status=is_filter_status, status=status
            ).to_payload(),
            result_processor=response_parser(GetCategoryRelationListResponse),
        )

    @validate_request
    async def get_category_relation_detail(
        self, *, category_id: int
    ) -> GetCategoryRelationDetailResponse:
        """接口英文名：getcategoryrelationdetail.

        该接口用于获取店铺的类目权限详情。

        Args:
            category_id (int): 类目 ID。

        Returns:
            GetCategoryRelationDetailResponse: 包含 category_id、status、uneffective_reason、audit_info 等字段。

        Notes:
            https://developers.weixin.qq.com/doc/store/supplier/api/supply/supply-category/api_getcategoryrelationdetail.md
        """
        return await self._arequest(
            "POST",
            "/shop/ec/category/get_category_relation_detail",
            json=GetCategoryRelationDetailRequest(category_id=category_id).to_payload(),
            result_processor=response_parser(GetCategoryRelationDetailResponse),
        )

    @validate_request
    async def get_biz_cat_flow_list(
        self,
        *,
        is_filter_status: bool,
        offset: int,
        limit: int,
        status: Optional[int] = None,
    ) -> GetBizCatFlowListResponse:
        """接口英文名：getbizcatflowlist.

        该接口用于获取店铺的类目审核单列表。

        Args:
            is_filter_status (bool): 是否过滤状态。
            offset (int): 从首条记录起计算的分页偏移量。
            limit (int): 每次请求的记录数上限。
            status (Optional[int]): 当is_filter_status = true时，过滤的状态。

        Returns:
            GetBizCatFlowListResponse: list 属性可为 GetBizCatFlowListList 对象的列表，缺省为 None。
                每项可读取 cat_id（类目id）、status（审核单状态，1审核中，2审核驳回，3审核成功，4取消审核单）、audit_id（审核单id）、qua_id（资质id）。

        Notes:
            https://developers.weixin.qq.com/doc/store/supplier/api/supply/supply-category/api_getbizcatflowlist.md
        """
        return await self._arequest(
            "POST",
            "/shop/ec/category/getbizcatflowlist",
            json=GetBizCatFlowListRequest(
                is_filter_status=is_filter_status,
                status=status,
                offset=offset,
                limit=limit,
            ).to_payload(),
            result_processor=response_parser(GetBizCatFlowListResponse),
        )

    @validate_request
    async def get_biz_cat_flow_detail(
        self, *, audit_id: int
    ) -> GetBizCatFlowDetailResponse:
        """接口英文名：getbizcatflowdetail.

        该接口用于获取店铺的类目审核单详情。

        Args:
            audit_id (int): 审核单id。

        Returns:
            GetBizCatFlowDetailResponse: info 表示类目审核单详情。

        Notes:
            https://developers.weixin.qq.com/doc/store/supplier/api/supply/supply-category/api_getbizcatflowdetail.md
        """
        return await self._arequest(
            "POST",
            "/shop/ec/category/getbizcatflowdetail",
            json=GetBizCatFlowDetailRequest(audit_id=audit_id).to_payload(),
            result_processor=response_parser(GetBizCatFlowDetailResponse),
        )
