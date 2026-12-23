# Generated from src/store/api/shop/league/item.py by tools/generate_aio_api.py.
"""微信小店优选联盟商品接口."""

from typing import Any, List, Optional

from .....core.request import JSON, renamed_keywords, validate_request
from .....core.responses import response_parser
from ....models.shop.league.item import (
    BatchAddHeadSupplierItemRequest,
    BatchAddHeadSupplierItemResponse,
    BatchAddItemRequest,
    BatchAddItemResponse,
    GetItemListRequest,
    GetItemListResponse,
    GetItemRequest,
    GetItemResponse,
    ListSpuPromotionPlansRequest,
    ListSpuPromotionPlansResponse,
    ListSpuPromotionTalentsRequest,
    ListSpuPromotionTalentsResponse,
    UpdItemRequest,
    UpdItemResponse,
)
from ..._api import StoreAPI


class ItemAPI(StoreAPI):
    """微信小店优选联盟商品接口."""

    @renamed_keywords(
        type="promotion_type", list="products", talent_appids="talent_app_ids"
    )
    @validate_request
    async def batch_add_item(
        self,
        *,
        promotion_type: int,
        products: List[JSON],
        begin_time: Optional[int] = None,
        end_time: Optional[int] = None,
        is_forerver: Optional[bool] = None,
        talent_app_ids: Optional[List[Any]] = None,
        promoter_ids: Optional[List[Any]] = None,
    ) -> BatchAddItemResponse:
        """接口英文名：batchadditem.

        该接口用于批量新增联盟商品。

        Args:
            promotion_type (int): 获取商品推广类别。
            products (List[JSON]): 商品列表。
                每个元素使用以下字段。

                - product_id（数值，商品id，不可重复数量不超过20）
                - ratio（数值）
            begin_time (Optional[int]): 推广开始时间戳。
            end_time (Optional[int]): 推广结束时间戳。
            is_forerver (Optional[bool]): 是否永久推广。
            talent_app_ids (Optional[List[Any]]): 带货者appid列表。
            promoter_ids (Optional[List[Any]]): 推广者标识列表。

        Returns:
            BatchAddItemResponse: result_info_list 是各商品的添加结果，每项含 product_id、errcode 和 errmsg，可据此判断对应商品是否添加成功。

        Notes:
            https://developers.weixin.qq.com/doc/store/shop/API/league/item/api_batchadditem.md
        """
        return await self._arequest(
            "POST",
            "/channels/ec/league/item/batchadd",
            json=BatchAddItemRequest(
                type=promotion_type,
                list=products,
                begin_time=begin_time,
                end_time=end_time,
                is_forerver=is_forerver,
                talent_appids=talent_app_ids,
                promoter_ids=promoter_ids,
            ).to_payload(),
            result_processor=response_parser(BatchAddItemResponse),
        )

    @renamed_keywords(type="promotion_type")
    @validate_request
    async def get_item(
        self,
        *,
        promotion_type: int,
        product_id: int,
        promotion_plan_id: Optional[int] = None,
    ) -> GetItemResponse:
        """接口英文名：getitem.

        该接口用于获取联盟推广计划详情。

        Args:
            promotion_type (int): 获取商品推广类别。
            product_id (int): 商品id。
            promotion_plan_id (Optional[int]): 推广计划id。

        Returns:
            GetItemResponse: item 表示推广计划信息。

        Notes:
            https://developers.weixin.qq.com/doc/store/shop/API/league/item/api_getitem.md
        """
        return await self._arequest(
            "POST",
            "/channels/ec/league/item/get",
            json=GetItemRequest(
                type=promotion_type,
                product_id=product_id,
                promotion_plan_id=promotion_plan_id,
            ).to_payload(),
            result_processor=response_parser(GetItemResponse),
        )

    @renamed_keywords(list="products", headsupplier_appid="head_supplier_app_id")
    @validate_request
    async def batch_add_head_supplier_item(
        self,
        *,
        head_supplier_app_id: str,
        products: List[JSON],
        begin_time: Optional[int] = None,
        end_time: Optional[int] = None,
        is_forerver: Optional[bool] = None,
    ) -> BatchAddHeadSupplierItemResponse:
        """接口英文名：batchaddheadsupplieritem.

        该接口用于批量新增联盟机构推广。

        Args:
            head_supplier_app_id (str): 机构开放唯一凭证，即 账号ID，机构可在「微信小店·联盟带货机构管理平台 - 设置 - 开放信息」中获得。
            products (List[JSON]): 商品列表。
                每个元素使用以下字段。

                - product_id（数值，商品id，不可重复数量不超过20）
                - ratio（数值）
                - service_ratio（数值）
                - commission_type（数值，机构计划类型）
            begin_time (Optional[int]): 推广开始时间戳。
            end_time (Optional[int]): 推广结束时间戳。
            is_forerver (Optional[bool]): 是否永久推广。

        Returns:
            BatchAddHeadSupplierItemResponse: result_info_list 是各商品的添加结果，每项含 product_id、errcode 和 errmsg，可据此判断对应商品是否添加成功。

        Notes:
            https://developers.weixin.qq.com/doc/store/shop/API/league/item/api_batchaddheadsupplieritem.md
        """
        return await self._arequest(
            "POST",
            "/channels/ec/league/item/headsupplier/batchadd",
            json=BatchAddHeadSupplierItemRequest(
                headsupplier_appid=head_supplier_app_id,
                list=products,
                begin_time=begin_time,
                end_time=end_time,
                is_forerver=is_forerver,
            ).to_payload(),
            result_processor=response_parser(BatchAddHeadSupplierItemResponse),
        )

    @renamed_keywords(type="business_type")
    @validate_request
    async def get_item_list(
        self,
        *,
        page_size: int,
        page_index: Optional[int] = 1,
        product_id: Optional[int] = None,
        need_total_num: Optional[bool] = None,
        business_type: Optional[int] = None,
    ) -> GetItemListResponse:
        """接口英文名：getitemlist.

        该接口用于获取联盟商品列表。

        Args:
            page_size (int): 单页商品数（不超过100）。
            page_index (Optional[int]): 页面下标，下标从1开始，默认为1。
            product_id (Optional[int]): 商品id，获取特殊推广商品时有效。
            need_total_num (Optional[bool]): 是否需要返回满足筛选条件的商品总数（填last_buffer后该值无效）。
            business_type (Optional[int]): 业务类型。

        Returns:
            GetItemListResponse: 包含 items、has_more、total_num。

        Notes:
            https://developers.weixin.qq.com/doc/store/shop/API/league/item/api_getitemlist.md
        """
        return await self._arequest(
            "POST",
            "/channels/ec/league/item/list/get",
            json=GetItemListRequest(
                page_size=page_size,
                page_index=page_index,
                product_id=product_id,
                need_total_num=need_total_num,
                type=business_type,
            ).to_payload(),
            result_processor=response_parser(GetItemListResponse),
        )

    @renamed_keywords(type="promotion_type")
    @validate_request
    async def upd_item(
        self,
        *,
        promotion_type: int,
        product_id: int,
        promotion_plan_id: int,
        operate_type: int,
        ratio: Optional[int] = None,
        exclusive_info: Optional[JSON] = None,
    ) -> UpdItemResponse:
        """接口英文名：upditem.

        该接口用于更新联盟推广计划信息。

        Args:
            promotion_type (int): 获取商品推广类别。
            product_id (int): 商品id，可从获取联盟商品推广列表接口中获取。
            promotion_plan_id (int): 推广计划id。
            operate_type (int): 更新操作类别。
            ratio (Optional[int]): 推广佣金[0, 90]%，操作为编辑时必填。
            exclusive_info (Optional[JSON]): 特殊推广信息。

                - begin_time（数值，推广开始时间戳）
                - end_time（数值，推广结束时间戳）
                - is_forerver（bool，是否永久推广）
                - add_talent_appids（列表，用于新增推广达人列表，不超过20个）
                - del_talent_appids（列表，删除推广达人列表，不超过20个）

        Returns:
            UpdItemResponse: 包含 promotion_plan_id、fail_talent_app_ids。

        Notes:
            https://developers.weixin.qq.com/doc/store/shop/API/league/item/api_upditem.md
        """
        return await self._arequest(
            "POST",
            "/channels/ec/league/item/upd",
            json=UpdItemRequest(
                type=promotion_type,
                product_id=product_id,
                promotion_plan_id=promotion_plan_id,
                operate_type=operate_type,
                ratio=ratio,
                exclusive_info=exclusive_info,
            ).to_payload(),
            result_processor=response_parser(UpdItemResponse),
        )

    @validate_request
    async def list_spu_promotion_plans(
        self,
        *,
        product_id: int,
        page_index: int = 1,
        page_size: int,
        promotion_plan_type: Optional[int] = None,
    ) -> ListSpuPromotionPlansResponse:
        """接口英文名：listspupromotionplans.

        该接口用于获取商品推广计划列表。

        Args:
            product_id (int): 商品id。
            page_index (int): 页面下标，下标从1开始，默认为1。
            page_size (int): 单页带货者数（不超过20）。
            promotion_plan_type (Optional[int]): 推广计划类型。

        Returns:
            ListSpuPromotionPlansResponse: 包含 total_num、continue_flag、list。

        Notes:
            https://developers.weixin.qq.com/doc/store/shop/API/league/item/api_listspupromotionplans.md
        """
        return await self._arequest(
            "POST",
            "/channels/ec/league/promotion/plan/list",
            json=ListSpuPromotionPlansRequest(
                product_id=product_id,
                page_index=page_index,
                page_size=page_size,
                promotion_plan_type=promotion_plan_type,
            ).to_payload(),
            result_processor=response_parser(ListSpuPromotionPlansResponse),
        )

    @renamed_keywords(talent_appid="talent_app_id")
    @validate_request
    async def list_spu_promotion_talents(
        self,
        *,
        product_id: int,
        page_index: int = 1,
        page_size: int,
        promotion_plan_id: int,
        talent_app_id: Optional[str] = None,
    ) -> ListSpuPromotionTalentsResponse:
        """接口英文名：listspupromotiontalents.

        该接口用于获取商品推广带货者列表。

        Args:
            product_id (int): 商品id。
            page_index (int): 页面下标，下标从1开始，默认为1。
            page_size (int): 单页带货者数（不超过10）。
            promotion_plan_id (int): 推广计划id。
            talent_app_id (Optional[str]): 带货者appid。

        Returns:
            ListSpuPromotionTalentsResponse: 包含 total_num、continue_flag、list。

        Notes:
            https://developers.weixin.qq.com/doc/store/shop/API/league/item/api_listspupromotiontalents.md
        """
        return await self._arequest(
            "POST",
            "/channels/ec/league/promotion/talent/list",
            json=ListSpuPromotionTalentsRequest(
                product_id=product_id,
                page_index=page_index,
                page_size=page_size,
                promotion_plan_id=promotion_plan_id,
                talent_appid=talent_app_id,
            ).to_payload(),
            result_processor=response_parser(ListSpuPromotionTalentsResponse),
        )
