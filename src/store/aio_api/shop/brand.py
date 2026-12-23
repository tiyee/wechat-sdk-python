# Generated from src/store/api/shop/brand.py by tools/generate_aio_api.py.
"""微信小店品牌接口."""

from typing import Optional

from ....core.request import JSON, validate_request
from ....core.responses import response_parser
from ...models.shop.brand import (
    AddBrandLogicRequest,
    AddBrandLogicResponse,
    CancelAuditBrandLogicRequest,
    DeleteBrandLogicRequest,
    GetAllBrandsLogicRequest,
    GetAllBrandsLogicResponse,
    GetBrandListLogicRequest,
    GetBrandListLogicResponse,
    GetBrandLogicRequest,
    GetBrandLogicResponse,
    GetValidBrandListLogicRequest,
    GetValidBrandListLogicResponse,
    StatusResponse,
    UpdateBrandLogicRequest,
    UpdateBrandLogicResponse,
)
from .._api import StoreAPI


class BrandAPI(StoreAPI):
    """微信小店品牌接口."""

    @validate_request
    async def add_brand_logic(self, *, brand: JSON) -> AddBrandLogicResponse:
        """接口英文名：addbrandlogic.

        该接口用于新增品牌资质。

        Args:
            brand (JSON): 品牌详情。

                - brand_id（数值，品牌库中的品牌编号）
                - ch_name（str，品牌商标中文名，从品牌库获取）
                - en_name（str，品牌商标英文名，从品牌库获取）
                - classification_no（str，商标分类号，取值范围 1-45）
                - trade_mark_symbol（数值，商标类型）
                - register_details（对象，注册信息）
                - application_details（对象，申请信息）
                - grant_type（数值，商标授权类型）
                - grant_details（对象，品牌信息）

        Returns:
            AddBrandLogicResponse: audit_id 表示审核单 ID，提交审核成功后返回。

        Notes:
            https://developers.weixin.qq.com/doc/store/shop/API/brand/api_addbrandlogic.md
        """
        return await self._arequest(
            "POST",
            "/shop/ec/brand/add",
            json=AddBrandLogicRequest(brand=brand).to_payload(),
            result_processor=response_parser(AddBrandLogicResponse),
        )

    @validate_request
    async def get_all_brands_logic(
        self, *, page_size: int = 10, next_key: Optional[str] = None
    ) -> GetAllBrandsLogicResponse:
        """接口英文名：getallbrandslogic.

        该接口用于获取品牌库列表。

        Args:
            page_size (int): 每页数量，默认 10，不超过 50。
            next_key (Optional[str]): 由上次请求返回，记录翻页的上下文，传入时会从上次返回的结果往后翻一页，不传则默认获取第一页数据。

        Returns:
            GetAllBrandsLogicResponse: 包含 brands、next_key、continue_flag。

        Notes:
            https://developers.weixin.qq.com/doc/store/shop/API/brand/api_getallbrandslogic.md
        """
        return await self._arequest(
            "POST",
            "/shop/ec/brand/all",
            json=GetAllBrandsLogicRequest(
                page_size=page_size, next_key=next_key
            ).to_payload(),
            result_processor=response_parser(GetAllBrandsLogicResponse),
        )

    @validate_request
    async def cancel_audit_brand_logic(
        self, *, brand_id: str, audit_id: str
    ) -> StatusResponse:
        """接口英文名：cancelauditbrandlogic.

        该接口用于撤回品牌资质审核。

        Args:
            brand_id (str): 品牌库中的品牌编号。
            audit_id (str): 要撤销的审核单 ID，提交审核成功后返回。

        Returns:
            StatusResponse: 记录微信返回的操作状态。errcode 为非零值时，客户端抛出接口异常。

        Notes:
            https://developers.weixin.qq.com/doc/store/shop/API/brand/api_cancelauditbrandlogic.md
        """
        return await self._arequest(
            "POST",
            "/shop/ec/brand/audit/cancel",
            json=CancelAuditBrandLogicRequest(
                brand_id=brand_id, audit_id=audit_id
            ).to_payload(),
            result_processor=response_parser(StatusResponse),
        )

    @validate_request
    async def delete_brand_logic(self, *, brand_id: str) -> StatusResponse:
        """接口英文名：deletebrandlogic.

        该接口用于删除品牌资质。

        Args:
            brand_id (str): 品牌库中的品牌编号。

        Returns:
            StatusResponse: 记录微信返回的操作状态。errcode 为非零值时，客户端抛出接口异常。

        Notes:
            https://developers.weixin.qq.com/doc/store/shop/API/brand/api_deletebrandlogic.md
        """
        return await self._arequest(
            "POST",
            "/channels/ec/brand/delete",
            json=DeleteBrandLogicRequest(brand_id=brand_id).to_payload(),
            result_processor=response_parser(StatusResponse),
        )

    @validate_request
    async def get_brand_logic(self, *, brand_id: str) -> GetBrandLogicResponse:
        """接口英文名：getbrandlogic.

        该接口用于获取品牌资质申请详情。

        Args:
            brand_id (str): 品牌库中的品牌编号。

        Returns:
            GetBrandLogicResponse: brand 表示品牌资质详情。

        Notes:
            https://developers.weixin.qq.com/doc/store/shop/API/brand/api_getbrandlogic.md
        """
        return await self._arequest(
            "POST",
            "/channels/ec/brand/get",
            json=GetBrandLogicRequest(brand_id=brand_id).to_payload(),
            result_processor=response_parser(GetBrandLogicResponse),
        )

    @validate_request
    async def get_brand_list_logic(
        self,
        *,
        page_size: int = 10,
        status: Optional[int] = 0,
        next_key: Optional[str] = None,
    ) -> GetBrandListLogicResponse:
        """接口英文名：getbrandlistlogic.

        该接口用于获取品牌资质申请列表。

        Args:
            page_size (int): 每页数量，默认 10，不超过 50。
            status (Optional[int]): 品牌资质申请单状态筛选，不传或传 0 时返回全部。
            next_key (Optional[str]): 翻页游标，首次请求传空，后续传上一次返回的 next_key，当 next_key 返回空时表示已到最后一页。

        Returns:
            GetBrandListLogicResponse: 包含 brands、total_num、next_key。

        Notes:
            https://developers.weixin.qq.com/doc/store/shop/API/brand/api_getbrandlistlogic.md
        """
        return await self._arequest(
            "POST",
            "/channels/ec/brand/list/get",
            json=GetBrandListLogicRequest(
                page_size=page_size, status=status, next_key=next_key
            ).to_payload(),
            result_processor=response_parser(GetBrandListLogicResponse),
        )

    @validate_request
    async def update_brand_logic(self, *, brand: JSON) -> UpdateBrandLogicResponse:
        """接口英文名：updatebrandlogic.

        该接口用于更新品牌资质。

        Args:
            brand (JSON): 品牌详情。

                - brand_id（数值，品牌库中的品牌编号）
                - ch_name（str，品牌商标中文名，从品牌库获取）
                - en_name（str，品牌商标英文名，从品牌库获取）
                - classification_no（str，商标分类号，取值范围 1-45）
                - trade_mark_symbol（数值，商标类型）
                - register_details（对象，注册信息）
                - application_details（对象，申请信息）
                - grant_type（数值，商标授权类型）
                - grant_details（对象，品牌信息）

        Returns:
            UpdateBrandLogicResponse: audit_id 表示审核单 ID，提交审核成功后返回。

        Notes:
            https://developers.weixin.qq.com/doc/store/shop/API/brand/api_updatebrandlogic.md
        """
        return await self._arequest(
            "POST",
            "/channels/ec/brand/update",
            json=UpdateBrandLogicRequest(brand=brand).to_payload(),
            result_processor=response_parser(UpdateBrandLogicResponse),
        )

    @validate_request
    async def get_valid_brand_list_logic(
        self, *, page_size: int = 10, next_key: Optional[str] = None
    ) -> GetValidBrandListLogicResponse:
        """接口英文名：getvalidbrandlistlogic.

        该接口用于获取生效中的品牌资质列表。

        Args:
            page_size (int): 每页数量，默认 10，不超过 50。
            next_key (Optional[str]): 翻页游标，由上次请求返回，传入时从上次返回的结果往后翻一页，不传则默认获取第一页。

        Returns:
            GetValidBrandListLogicResponse: 包含 brands、total_num、next_key。

        Notes:
            https://developers.weixin.qq.com/doc/store/shop/API/brand/api_getvalidbrandlistlogic.md
        """
        return await self._arequest(
            "POST",
            "/channels/ec/brand/valid/list/get",
            json=GetValidBrandListLogicRequest(
                page_size=page_size, next_key=next_key
            ).to_payload(),
            result_processor=response_parser(GetValidBrandListLogicResponse),
        )
