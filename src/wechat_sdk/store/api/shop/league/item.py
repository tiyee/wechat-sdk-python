from typing import Any, List, Optional

from wechat_sdk.core.request import JSON, validate_request
from wechat_sdk.core.responses import (
    AccountResponse,
    account_response_parser,
)
from wechat_sdk.store.api._api import StoreAPI
from wechat_sdk.store.models.shop.league.item import (
    BatchAddHeadSupplierItemRequest,
    BatchAddHeadSupplierItemResponse,
    BatchAddItemRequest,
    BatchAddItemResponse,
    GetItemListRequest,
    GetItemListResponse,
    GetItemRequest,
    GetItemResponse,
    ListSpupromotionplansRequest,
    ListSpupromotionplansResponse,
    ListSpupromotiontalentsRequest,
    ListSpupromotiontalentsResponse,
    UpditemRequest,
    UpditemResponse,
)


class ItemAPI(StoreAPI):
    @validate_request
    def batchadditem(
        self,
        *,
        type: int,
        list: List[JSON],
        begin_time: Optional[int] = None,
        end_time: Optional[int] = None,
        is_forerver: Optional[bool] = None,
        talent_appids: Optional[List[Any]] = None,
        promoter_ids: Optional[List[Any]] = None,
    ) -> AccountResponse[BatchAddItemResponse]:
        """接口英文名：batchadditem

        该接口用于批量新增联盟商品。

        :param type: 获取商品推广类别。
        :type type: int
        :param list: 商品列表。
            每个元素使用以下字段。

            - product_id（数值，商品id，不可重复数量不超过20）
            - ratio（数值）

        :type list: List[JSON]
        :param begin_time: 推广开始时间戳。
        :type begin_time: Optional[int]
        :param end_time: 推广结束时间戳。
        :type end_time: Optional[int]
        :param is_forerver: 是否永久推广。
        :type is_forerver: Optional[bool]
        :param talent_appids: 带货者appid列表。
        :type talent_appids: Optional[List[Any]]
        :param promoter_ids: 推广者标识列表。
        :type promoter_ids: Optional[List[Any]]
        :returns: BatchAddItemResponse 对象。result_info_list 是各商品的添加结果，每项含 product_id、errcode 和 errmsg，可据此判断对应商品是否添加成功。仅返回操作状态时为 StatusResponse。
        :rtype: AccountResponse[BatchAddItemResponse]

        https://developers.weixin.qq.com/doc/store/shop/API/league/item/api_batchadditem.md
        """
        return self._request(
            "POST",
            "/channels/ec/league/item/batchadd",
            json=BatchAddItemRequest(
                type=type,
                list=list,
                begin_time=begin_time,
                end_time=end_time,
                is_forerver=is_forerver,
                talent_appids=talent_appids,
                promoter_ids=promoter_ids,
            ).to_payload(),
            result_processor=account_response_parser(BatchAddItemResponse),
        )

    @validate_request
    def getitem(
        self, *, type: int, product_id: int, promotion_plan_id: Optional[int] = None
    ) -> AccountResponse[GetItemResponse]:
        """接口英文名：getitem

        该接口用于获取联盟推广计划详情。

        :param type: 获取商品推广类别。
        :type type: int
        :param product_id: 商品id。
        :type product_id: int
        :param promotion_plan_id: 推广计划id。
        :type promotion_plan_id: Optional[int]
        :returns: GetItemResponse 对象中的 item 表示推广计划信息。仅返回操作状态时为 StatusResponse。
        :rtype: AccountResponse[GetItemResponse]

        https://developers.weixin.qq.com/doc/store/shop/API/league/item/api_getitem.md
        """
        return self._request(
            "POST",
            "/channels/ec/league/item/get",
            json=GetItemRequest(
                type=type, product_id=product_id, promotion_plan_id=promotion_plan_id
            ).to_payload(),
            result_processor=account_response_parser(GetItemResponse),
        )

    @validate_request
    def batchaddheadsupplieritem(
        self,
        *,
        headsupplier_appid: str,
        list: List[JSON],
        begin_time: Optional[int] = None,
        end_time: Optional[int] = None,
        is_forerver: Optional[bool] = None,
    ) -> AccountResponse[BatchAddHeadSupplierItemResponse]:
        """接口英文名：batchaddheadsupplieritem

        该接口用于批量新增联盟机构推广。

        :param headsupplier_appid: 机构开放唯一凭证，即 账号ID，机构可在「微信小店·联盟带货机构管理平台 - 设置 - 开放信息」中获得。
        :type headsupplier_appid: str
        :param list: 商品列表。
            每个元素使用以下字段。

            - product_id（数值，商品id，不可重复数量不超过20）
            - ratio（数值）
            - service_ratio（数值）
            - commission_type（数值，机构计划类型）

        :type list: List[JSON]
        :param begin_time: 推广开始时间戳。
        :type begin_time: Optional[int]
        :param end_time: 推广结束时间戳。
        :type end_time: Optional[int]
        :param is_forerver: 是否永久推广。
        :type is_forerver: Optional[bool]
        :returns: BatchAddHeadSupplierItemResponse 对象。result_info_list 是各商品的添加结果，每项含 product_id、errcode 和 errmsg，可据此判断对应商品是否添加成功。仅返回操作状态时为 StatusResponse。
        :rtype: AccountResponse[BatchAddHeadSupplierItemResponse]

        https://developers.weixin.qq.com/doc/store/shop/API/league/item/api_batchaddheadsupplieritem.md
        """
        return self._request(
            "POST",
            "/channels/ec/league/item/headsupplier/batchadd",
            json=BatchAddHeadSupplierItemRequest(
                headsupplier_appid=headsupplier_appid,
                list=list,
                begin_time=begin_time,
                end_time=end_time,
                is_forerver=is_forerver,
            ).to_payload(),
            result_processor=account_response_parser(BatchAddHeadSupplierItemResponse),
        )

    @validate_request
    def getitemlist(
        self,
        *,
        page_size: int,
        page_index: Optional[int] = 1,
        product_id: Optional[int] = None,
        need_total_num: Optional[bool] = None,
        type: Optional[int] = None,
    ) -> AccountResponse[GetItemListResponse]:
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
        :param type: 业务类型。
        :type type: Optional[int]
        :returns: GetItemListResponse 对象，包含 items、has_more、total_num。仅返回操作状态时为 StatusResponse。
        :rtype: AccountResponse[GetItemListResponse]

        https://developers.weixin.qq.com/doc/store/shop/API/league/item/api_getitemlist.md
        """
        return self._request(
            "POST",
            "/channels/ec/league/item/list/get",
            json=GetItemListRequest(
                page_size=page_size,
                page_index=page_index,
                product_id=product_id,
                need_total_num=need_total_num,
                type=type,
            ).to_payload(),
            result_processor=account_response_parser(GetItemListResponse),
        )

    @validate_request
    def upditem(
        self,
        *,
        type: int,
        product_id: int,
        promotion_plan_id: int,
        operate_type: int,
        ratio: Optional[int] = None,
        exclusive_info: Optional[JSON] = None,
    ) -> AccountResponse[UpditemResponse]:
        """接口英文名：upditem

        该接口用于更新联盟推广计划信息。

        :param type: 获取商品推广类别。
        :type type: int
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
        :returns: UpditemResponse 对象，包含 promotion_plan_id、fail_talent_appids。仅返回操作状态时为 StatusResponse。
        :rtype: AccountResponse[UpditemResponse]

        https://developers.weixin.qq.com/doc/store/shop/API/league/item/api_upditem.md
        """
        return self._request(
            "POST",
            "/channels/ec/league/item/upd",
            json=UpditemRequest(
                type=type,
                product_id=product_id,
                promotion_plan_id=promotion_plan_id,
                operate_type=operate_type,
                ratio=ratio,
                exclusive_info=exclusive_info,
            ).to_payload(),
            result_processor=account_response_parser(UpditemResponse),
        )

    @validate_request
    def listspupromotionplans(
        self,
        *,
        product_id: int,
        page_index: int = 1,
        page_size: int,
        promotion_plan_type: Optional[int] = None,
    ) -> AccountResponse[ListSpupromotionplansResponse]:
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
        :returns: ListSpupromotionplansResponse 对象，包含 total_num、continue_flag、list。仅返回操作状态时为 StatusResponse。
        :rtype: AccountResponse[ListSpupromotionplansResponse]

        https://developers.weixin.qq.com/doc/store/shop/API/league/item/api_listspupromotionplans.md
        """
        return self._request(
            "POST",
            "/channels/ec/league/promotion/plan/list",
            json=ListSpupromotionplansRequest(
                product_id=product_id,
                page_index=page_index,
                page_size=page_size,
                promotion_plan_type=promotion_plan_type,
            ).to_payload(),
            result_processor=account_response_parser(ListSpupromotionplansResponse),
        )

    @validate_request
    def listspupromotiontalents(
        self,
        *,
        product_id: int,
        page_index: int = 1,
        page_size: int,
        promotion_plan_id: int,
        talent_appid: Optional[str] = None,
    ) -> AccountResponse[ListSpupromotiontalentsResponse]:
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
        :param talent_appid: 带货者appid。
        :type talent_appid: Optional[str]
        :returns: ListSpupromotiontalentsResponse 对象，包含 total_num、continue_flag、list。仅返回操作状态时为 StatusResponse。
        :rtype: AccountResponse[ListSpupromotiontalentsResponse]

        https://developers.weixin.qq.com/doc/store/shop/API/league/item/api_listspupromotiontalents.md
        """
        return self._request(
            "POST",
            "/channels/ec/league/promotion/talent/list",
            json=ListSpupromotiontalentsRequest(
                product_id=product_id,
                page_index=page_index,
                page_size=page_size,
                promotion_plan_id=promotion_plan_id,
                talent_appid=talent_appid,
            ).to_payload(),
            result_processor=account_response_parser(ListSpupromotiontalentsResponse),
        )
