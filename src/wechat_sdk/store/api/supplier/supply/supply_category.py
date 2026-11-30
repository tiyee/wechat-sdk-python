from typing import Optional

from wechat_sdk.core.request import JSON, validate_request
from wechat_sdk.core.responses import (
    AccountResponse,
    account_response_parser,
    response_parser,
)
from wechat_sdk.store.api._api import StoreAPI
from wechat_sdk.store.models.supplier.supply.supply_category import (
    AddCategoryRequest,
    AddCategoryResponse,
    CancelauditcategoryRequest,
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


class SupplyCategoryAPI(StoreAPI):
    @validate_request
    def getallcategory(self) -> AccountResponse[GetAllCategoryResponse]:
        """接口英文名：getallcategory

        该接口用于获取所有类目。

        :returns: GetAllCategoryResponse 对象，包含 cats、cats_v2。仅返回操作状态时为 StatusResponse。
        :rtype: AccountResponse[GetAllCategoryResponse]

        https://developers.weixin.qq.com/doc/store/supplier/api/supply/supply-category/api_getallcategory.md
        """
        return self._request(
            "POST",
            "/shop/ec/category/all",
            result_processor=account_response_parser(GetAllCategoryResponse),
        )

    @validate_request
    def getcategorydetail(
        self, *, cat_id: int
    ) -> AccountResponse[GetCategoryDetailResponse]:
        """接口英文名：getcategorydetail

        该接口用于获取类目信息。

        :param cat_id: 品类ID（叶子类目ID）。
        :type cat_id: int
        :returns: GetCategoryDetailResponse 对象，包含 info、attr、product_qua_list。仅返回操作状态时为 StatusResponse。
        :rtype: AccountResponse[GetCategoryDetailResponse]

        https://developers.weixin.qq.com/doc/store/supplier/api/supply/supply-category/api_getcategorydetail.md
        """
        return self._request(
            "POST",
            "/shop/ec/category/detail",
            json=GetCategoryDetailRequest(cat_id=cat_id).to_payload(),
            result_processor=account_response_parser(GetCategoryDetailResponse),
        )

    @validate_request
    def addcategory(
        self, *, category_info: JSON
    ) -> AccountResponse[AddCategoryResponse]:
        """接口英文名：addcategory

        该接口用于申请类目。

        :param category_info: 商品类目信息。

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

        :type category_info: JSON
        :returns: AddCategoryResponse 对象中的 audit_id 表示审核单id。仅返回操作状态时为 StatusResponse。
        :rtype: AccountResponse[AddCategoryResponse]

        https://developers.weixin.qq.com/doc/store/supplier/api/supply/supply-category/api_addcategory.md
        """
        return self._request(
            "POST",
            "/channels/ec/category/add",
            json=AddCategoryRequest(category_info=category_info).to_payload(),
            result_processor=account_response_parser(AddCategoryResponse),
        )

    @validate_request
    def cancelauditcategory(self, *, audit_id: str) -> StatusResponse:
        """接口英文名：cancelauditcategory

        该接口用于撤销类目审核。

        :param audit_id: 提交审核时返回的id，申请类目接口获得。
        :type audit_id: str
        :returns: StatusResponse 对象，记录微信返回的操作状态。errcode 为非零值时，客户端抛出接口异常。
        :rtype: StatusResponse

        https://developers.weixin.qq.com/doc/store/supplier/api/supply/supply-category/api_cancelauditcategory.md
        """
        return self._request(
            "POST",
            "/shop/ec/category/audit/cancel",
            json=CancelauditcategoryRequest(audit_id=audit_id).to_payload(),
            result_processor=response_parser(StatusResponse),
        )

    @validate_request
    def getcategoryrelationlist(
        self, *, is_filter_status: bool, status: Optional[int] = None
    ) -> AccountResponse[GetCategoryRelationListResponse]:
        """接口英文名：getcategoryrelationlist

        该接口用于获取店铺的类目权限列表。

        :param is_filter_status: 是否过滤状态。
        :type is_filter_status: bool
        :param status: 当is_filter_status = true时，过滤的状态。
        :type status: Optional[int]
        :returns: GetCategoryRelationListResponse 对象中的 list 表示店铺类目权限列表。仅返回操作状态时为 StatusResponse。
        :rtype: AccountResponse[GetCategoryRelationListResponse]

        https://developers.weixin.qq.com/doc/store/supplier/api/supply/supply-category/api_getcategoryrelationlist.md
        """
        return self._request(
            "POST",
            "/shop/ec/category/get_category_relation_list",
            json=GetCategoryRelationListRequest(
                is_filter_status=is_filter_status, status=status
            ).to_payload(),
            result_processor=account_response_parser(GetCategoryRelationListResponse),
        )

    @validate_request
    def getcategoryrelationdetail(
        self, *, category_id: int
    ) -> AccountResponse[GetCategoryRelationDetailResponse]:
        """接口英文名：getcategoryrelationdetail

        该接口用于获取店铺的类目权限详情。

        :param category_id: 类目 ID。
        :type category_id: int
        :returns: GetCategoryRelationDetailResponse 对象，包含 category_id、status、uneffective_reason、audit_info 等字段。仅返回操作状态时为 StatusResponse。
        :rtype: AccountResponse[GetCategoryRelationDetailResponse]

        https://developers.weixin.qq.com/doc/store/supplier/api/supply/supply-category/api_getcategoryrelationdetail.md
        """
        return self._request(
            "POST",
            "/shop/ec/category/get_category_relation_detail",
            json=GetCategoryRelationDetailRequest(category_id=category_id).to_payload(),
            result_processor=account_response_parser(GetCategoryRelationDetailResponse),
        )

    @validate_request
    def getbizcatflowlist(
        self,
        *,
        is_filter_status: bool,
        offset: int,
        limit: int,
        status: Optional[int] = None,
    ) -> AccountResponse[GetBizCatFlowListResponse]:
        """接口英文名：getbizcatflowlist

        该接口用于获取店铺的类目审核单列表。

        :param is_filter_status: 是否过滤状态。
        :type is_filter_status: bool
        :param offset: 从首条记录起计算的分页偏移量。
        :type offset: int
        :param limit: 每次请求的记录数上限。
        :type limit: int
        :param status: 当is_filter_status = true时，过滤的状态。
        :type status: Optional[int]
        :returns: GetBizCatFlowListResponse 对象。list 属性可为 GetBizCatFlowListList 对象的列表，缺省为 None。仅返回操作状态时为 StatusResponse。
            每项可读取 cat_id（类目id）、status（审核单状态，1审核中，2审核驳回，3审核成功，4取消审核单）、audit_id（审核单id）、qua_id（资质id）。
        :rtype: AccountResponse[GetBizCatFlowListResponse]

        https://developers.weixin.qq.com/doc/store/supplier/api/supply/supply-category/api_getbizcatflowlist.md
        """
        return self._request(
            "POST",
            "/shop/ec/category/getbizcatflowlist",
            json=GetBizCatFlowListRequest(
                is_filter_status=is_filter_status,
                status=status,
                offset=offset,
                limit=limit,
            ).to_payload(),
            result_processor=account_response_parser(GetBizCatFlowListResponse),
        )

    @validate_request
    def getbizcatflowdetail(
        self, *, audit_id: int
    ) -> AccountResponse[GetBizCatFlowDetailResponse]:
        """接口英文名：getbizcatflowdetail

        该接口用于获取店铺的类目审核单详情。

        :param audit_id: 审核单id。
        :type audit_id: int
        :returns: GetBizCatFlowDetailResponse 对象中的 info 表示类目审核单详情。仅返回操作状态时为 StatusResponse。
        :rtype: AccountResponse[GetBizCatFlowDetailResponse]

        https://developers.weixin.qq.com/doc/store/supplier/api/supply/supply-category/api_getbizcatflowdetail.md
        """
        return self._request(
            "POST",
            "/shop/ec/category/getbizcatflowdetail",
            json=GetBizCatFlowDetailRequest(audit_id=audit_id).to_payload(),
            result_processor=account_response_parser(GetBizCatFlowDetailResponse),
        )
