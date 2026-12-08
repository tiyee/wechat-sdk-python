# Generated from src/store/api/shop/league/item.py by tools/generate_aio_api.py.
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
        """接口英文名：batchadditem

        该接口用于批量新增联盟商品。

        :param promotion_type: 获取商品推广类别。
        :type promotion_type: int
        :param products: 商品列表。
            每个元素使用以下字段。

            - product_id（数值，商品id，不可重复数量不超过20）
            - ratio（数值）

        :type products: List[JSON]
        :param begin_time: 推广开始时间戳。
        :type begin_time: Optional[int]
        :param end_time: 推广结束时间戳。
        :type end_time: Optional[int]
        :param is_forerver: 是否永久推广。
        :type is_forerver: Optional[bool]
        :param talent_app_ids: 带货者appid列表。
        :type talent_app_ids: Optional[List[Any]]
        :param promoter_ids: 推广者标识列表。
        :type promoter_ids: Optional[List[Any]]
        :returns: BatchAddItemResponse 对象。result_info_list 是各商品的添加结果，每项含 product_id、errcode 和 errmsg，可据此判断对应商品是否添加成功。
        :rtype: BatchAddItemResponse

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
        """接口英文名：getitem

        该接口用于获取联盟推广计划详情。

        :param promotion_type: 获取商品推广类别。
        :type promotion_type: int
        :param product_id: 商品id。
        :type product_id: int
        :param promotion_plan_id: 推广计划id。
        :type promotion_plan_id: Optional[int]
        :returns: GetItemResponse 对象中的 item 表示推广计划信息。
        :rtype: GetItemResponse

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
        """接口英文名：batchaddheadsupplieritem

        该接口用于批量新增联盟机构推广。

        :param head_supplier_app_id: 机构开放唯一凭证，即 账号ID，机构可在「微信小店·联盟带货机构管理平台 - 设置 - 开放信息」中获得。
        :type head_supplier_app_id: str
        :param products: 商品列表。
            每个元素使用以下字段。

            - product_id（数值，商品id，不可重复数量不超过20）
            - ratio（数值）
            - service_ratio（数值）
            - commission_type（数值，机构计划类型）

        :type products: List[JSON]
        :param begin_time: 推广开始时间戳。
        :type begin_time: Optional[int]
        :param end_time: 推广结束时间戳。
        :type end_time: Optional[int]
        :param is_forerver: 是否永久推广。
        :type is_forerver: Optional[bool]
        :returns: BatchAddHeadSupplierItemResponse 对象。result_info_list 是各商品的添加结果，每项含 product_id、errcode 和 errmsg，可据此判断对应商品是否添加成功。
        :rtype: BatchAddHeadSupplierItemResponse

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
        """接口英文名：getitemlist

        该接口用于获取联盟商品列表。

        :param page_size: 单页商品数（不超过100）。
        :type page_size: int
        :param page_index: 页面下标，下标从1开始，默认为1。
        :type page_index: Optional[int]
        :param product_id: 商品id，获取特殊推广商品时有效。
        :type product_id: Optional[int]
        :param need_total_num: 是否需要返回满足筛选条件的商品总数（填last_buffer后该值无效）。
        :type need_total_num: Optional[bool]
        :param business_type: 业务类型。
        :type business_type: Optional[int]
        :returns: GetItemListResponse 对象，包含 items、has_more、total_num。
        :rtype: GetItemListResponse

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
        """接口英文名：upditem

        该接口用于更新联盟推广计划信息。

        :param promotion_type: 获取商品推广类别。
        :type promotion_type: int
        :param product_id: 商品id，可从获取联盟商品推广列表接口中获取。
        :type product_id: int
        :param promotion_plan_id: 推广计划id。
        :type promotion_plan_id: int
        :param operate_type: 更新操作类别。
        :type operate_type: int
        :param ratio: 推广佣金[0, 90]%，操作为编辑时必填。
        :type ratio: Optional[int]
        :param exclusive_info: 特殊推广信息。

            - begin_time（数值，推广开始时间戳）
            - end_time（数值，推广结束时间戳）
            - is_forerver（bool，是否永久推广）
            - add_talent_appids（列表，用于新增推广达人列表，不超过20个）
            - del_talent_appids（列表，删除推广达人列表，不超过20个）

        :type exclusive_info: Optional[JSON]
        :returns: UpdItemResponse 对象，包含 promotion_plan_id、fail_talent_app_ids。
        :rtype: UpdItemResponse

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
        """接口英文名：listspupromotionplans

        该接口用于获取商品推广计划列表。

        :param product_id: 商品id。
        :type product_id: int
        :param page_index: 页面下标，下标从1开始，默认为1。
        :type page_index: int
        :param page_size: 单页带货者数（不超过20）。
        :type page_size: int
        :param promotion_plan_type: 推广计划类型。
        :type promotion_plan_type: Optional[int]
        :returns: ListSpuPromotionPlansResponse 对象，包含 total_num、continue_flag、list。
        :rtype: ListSpuPromotionPlansResponse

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
        """接口英文名：listspupromotiontalents

        该接口用于获取商品推广带货者列表。

        :param product_id: 商品id。
        :type product_id: int
        :param page_index: 页面下标，下标从1开始，默认为1。
        :type page_index: int
        :param page_size: 单页带货者数（不超过10）。
        :type page_size: int
        :param promotion_plan_id: 推广计划id。
        :type promotion_plan_id: int
        :param talent_app_id: 带货者appid。
        :type talent_app_id: Optional[str]
        :returns: ListSpuPromotionTalentsResponse 对象，包含 total_num、continue_flag、list。
        :rtype: ListSpuPromotionTalentsResponse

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
