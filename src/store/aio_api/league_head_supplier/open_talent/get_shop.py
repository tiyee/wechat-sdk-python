# Generated from src/store/api/league_head_supplier/open_talent/get_shop.py by tools/generate_aio_api.py.
from typing import Optional

from wechat_sdk.core.request import JSON, renamed_keywords, validate_request
from wechat_sdk.core.responses import response_parser
from wechat_sdk.store.aio_api._api import StoreAPI
from wechat_sdk.store.models.league_head_supplier.open_talent.get_shop import (
    AddCooperativeItemRequest,
    AddCooperativeItemResponse,
    AddSecondHeadSupplierItemRequest,
    AddSubItemRequest,
    AddSubItemResponse,
    GetCooperativeItemListRequest,
    GetCooperativeItemListResponse,
    GetItemPromotionDetailRequest,
    GetItemPromotionDetailResponse,
    GetSecondHeadSupplierItemListRequest,
    GetSecondHeadSupplierItemListResponse,
    GetSubItemListRequest,
    GetSubItemListResponse,
    ListSelectionProductsRequest,
    ListSelectionProductsResponse,
    StatusResponse,
    UpdateSecondHeadSupplierItemRequest,
)


class GetShopAPI(StoreAPI):
    @validate_request
    async def get_cooperative_item_list(
        self,
        *,
        commission_type: int,
        page_size: int,
        listing_time_range: Optional[JSON] = None,
        next_key: Optional[str] = None,
    ) -> GetCooperativeItemListResponse:
        """接口英文名：getcooperativeitemlist

        该接口用于获取合作商品列表。

        :param commission_type: 佣金分配类型 0：商家指定达人佣金, 1：机构指定达人佣金。
        :type commission_type: int
        :param page_size: 一页获取多少个商品，最大 20。
        :type page_size: int
        :param listing_time_range: 合作商品上架时间范围。

            - min（数值，区间最小值）
            - max（数值，区间最大值）

        :type listing_time_range: Optional[JSON]
        :param next_key: 分页参数，第一页为空，后面返回前面一页返回的数据。
        :type next_key: Optional[str]
        :returns: GetCooperativeItemListResponse 对象，包含 list、next_key。
        :rtype: GetCooperativeItemListResponse

        https://developers.weixin.qq.com/doc/store/leagueheadsupplier/api/opentalent/getshop/api_getcooperativeitemlist.md
        """
        return await self._arequest(
            "POST",
            "/channels/ec/league/headsupplier/cooperativeitem/list/get",
            json=GetCooperativeItemListRequest(
                commission_type=commission_type,
                listing_time_range=listing_time_range,
                page_size=page_size,
                next_key=next_key,
            ).to_payload(),
            result_processor=response_parser(GetCooperativeItemListResponse),
        )

    @renamed_keywords(from_head_supplier_appid="from_head_supplier_app_id")
    @validate_request
    async def list_selection_products(
        self,
        *,
        plan_type: Optional[int] = None,
        spu_item_condition: Optional[JSON] = None,
        category: Optional[JSON] = None,
        keyword: Optional[str] = None,
        spu_source: Optional[int] = 1,
        commission_type: Optional[int] = None,
        page_size: Optional[int] = None,
        next_key: Optional[str] = None,
        from_head_supplier_app_id: Optional[str] = None,
    ) -> ListSelectionProductsResponse:
        """接口英文名：listselectionproducts

        该接口用于获取机构选品广场商品列表。

        :param plan_type: 商品的计划类型 1：定向计划 2：公开计划。
        :type plan_type: Optional[int]
        :param spu_item_condition: 商品查询条件。

            - selling_price_range（对象，售卖价区间，单位是分）
            - monthly_sales_range（对象，月销量区间）
            - flags（列表）
            - service_fee_rate_range（对象，服务费率区间，单位是10万分之）
            - commission_rate_range（对象，佣金率区间，单位是10万分之）
            - promote_time_range（对象，推广时间范围）
            - create_time_range（对象，创建时间范围（与 keyword 不能共用））

        :type spu_item_condition: Optional[JSON]
        :param category: 商品类目查询条件，定向计划不支持。

            - category_id（数值，商品类目）
            - category_name（str，商品类目名称，可填空）
            - category_ids_1（数值列表，一级类目列表）
            - category_ids_2（数值列表，二级类目列表）
            - category_ids_3（数值列表，三级类目列表）

        :type category: Optional[JSON]
        :param keyword: 搜索关键词。
        :type keyword: Optional[str]
        :param spu_source: 1-商家供货；2-机构供货，默认值1。
        :type spu_source: Optional[int]
        :param commission_type: 佣金类型查询条件 1-商家指定达人佣金；2-机构指定达人佣金。
        :type commission_type: Optional[int]
        :param page_size: 一页获取多少个商品，最大 20。
        :type page_size: Optional[int]
        :param next_key: 分页参数，第一页为空，后面返回前面一页返回的数据。
        :type next_key: Optional[str]
        :param from_head_supplier_app_id: 来源带货机构的 AppID。
        :type from_head_supplier_app_id: Optional[str]
        :returns: ListSelectionProductsResponse 对象，包含 product_list、next_key。
        :rtype: ListSelectionProductsResponse

        https://developers.weixin.qq.com/doc/store/leagueheadsupplier/api/opentalent/getshop/api_listselectionproducts.md
        """
        return await self._arequest(
            "POST",
            "/channels/ec/league/headsupplier/selectionproducts/list/get",
            json=ListSelectionProductsRequest(
                plan_type=plan_type,
                spu_item_condition=spu_item_condition,
                category=category,
                keyword=keyword,
                spu_source=spu_source,
                commission_type=commission_type,
                page_size=page_size,
                next_key=next_key,
                from_head_supplier_appid=from_head_supplier_app_id,
            ).to_payload(),
            result_processor=response_parser(ListSelectionProductsResponse),
        )

    @validate_request
    async def get_item_promotion_detail(
        self, *, head_supplier_item_link: str
    ) -> GetItemPromotionDetailResponse:
        """接口英文名：getitempromotiondetail

        该接口用于获取商品推广参数详情。

        :param head_supplier_item_link: 机构推广商品链接。
        :type head_supplier_item_link: str
        :returns: GetItemPromotionDetailResponse 对象中的 item 表示商品推广详情。
        :rtype: GetItemPromotionDetailResponse

        https://developers.weixin.qq.com/doc/store/leagueheadsupplier/api/opentalent/getshop/api_getitempromotiondetail.md
        """
        return await self._arequest(
            "POST",
            "/channels/ec/league/headsupplier/item/promotiondetail/get",
            json=GetItemPromotionDetailRequest(
                head_supplier_item_link=head_supplier_item_link
            ).to_payload(),
            result_processor=response_parser(GetItemPromotionDetailResponse),
        )

    @validate_request
    async def add_sub_item(
        self,
        *,
        cooperative_item_id: int,
        ratio_ext: Optional[int] = None,
        ratio: Optional[int] = None,
    ) -> AddSubItemResponse:
        """接口英文名：addsubitem

        该接口用于配置达人佣金率。

        :param cooperative_item_id: 机构合作计划id。
        :type cooperative_item_id: int
        :param ratio_ext: 达人精确佣金率[0, 900000]，配置含小数点佣金率时使用，10000 = 1%，【二选一】。
        :type ratio_ext: Optional[int]
        :param ratio: 达人佣金率[0, 90]%，配置整数佣金率时使用，【二选一】。
        :type ratio: Optional[int]
        :returns: AddSubItemResponse 对象中的 sub_item_id 表示机构配置达人佣金计划id。
        :rtype: AddSubItemResponse

        https://developers.weixin.qq.com/doc/store/leagueheadsupplier/api/opentalent/getshop/api_addsubitem.md
        """
        return await self._arequest(
            "POST",
            "/channels/ec/league/headsupplier/subitem/add",
            json=AddSubItemRequest(
                cooperative_item_id=cooperative_item_id,
                ratio_ext=ratio_ext,
                ratio=ratio,
            ).to_payload(),
            result_processor=response_parser(AddSubItemResponse),
        )

    @validate_request
    async def get_sub_item_list(
        self,
        *,
        cooperative_item_id: int,
        page_size: int,
        next_key: Optional[str] = None,
        need_qr_code: Optional[bool] = None,
    ) -> GetSubItemListResponse:
        """接口英文名：getsubitemlist

        该接口用于获取机构配置达人佣金计划列表。

        :param cooperative_item_id: 机构合作计划id。
        :type cooperative_item_id: int
        :param page_size: 一页获取多少个计划id，最大 20。
        :type page_size: int
        :param next_key: 分页参数，第一页为空，后面返回前面一页返回的数据。
        :type next_key: Optional[str]
        :param need_qr_code: 是否需要推广二维码（如不确定需不需要则不填，因为会增加耗时）。
        :type need_qr_code: Optional[bool]
        :returns: GetSubItemListResponse 对象。list 属性可为 GetSubItemListList 对象的列表，缺省为 None。
            每项可读取 sub_item_id（机构配置达人佣金计划id）、head_supplier_item_link（机构配置达人佣金计划链接）、status（机构配置达人佣金计划状态，1：上架中，2：已下架）、ratio_to_service_rate（相对于服务费的达人佣金率[0, 90]%）。
        :rtype: GetSubItemListResponse

        https://developers.weixin.qq.com/doc/store/leagueheadsupplier/api/opentalent/getshop/api_getsubitemlist.md
        """
        return await self._arequest(
            "POST",
            "/channels/ec/league/headsupplier/subitem/list/get",
            json=GetSubItemListRequest(
                cooperative_item_id=cooperative_item_id,
                page_size=page_size,
                next_key=next_key,
                need_qr_code=need_qr_code,
            ).to_payload(),
            result_processor=response_parser(GetSubItemListResponse),
        )

    @validate_request
    async def add_cooperative_item(
        self, *, head_supplier_item_link: str, hidden_flag: Optional[int] = None
    ) -> AddCooperativeItemResponse:
        """接口英文名：addcooperativeitem

        该接口用于机构添加合作商品。

        :param head_supplier_item_link: 机构推广商品链接。
        :type head_supplier_item_link: str
        :param hidden_flag: 是否在机构主页隐藏。
        :type hidden_flag: Optional[int]
        :returns: AddCooperativeItemResponse 对象中的 cooperative_item_id 表示机构合作计划id。
        :rtype: AddCooperativeItemResponse

        https://developers.weixin.qq.com/doc/store/leagueheadsupplier/api/opentalent/getshop/api_addcooperativeitem.md
        """
        return await self._arequest(
            "POST",
            "/channels/ec/league/headsupplier/cooperativeitem/add",
            json=AddCooperativeItemRequest(
                head_supplier_item_link=head_supplier_item_link, hidden_flag=hidden_flag
            ).to_payload(),
            result_processor=response_parser(AddCooperativeItemResponse),
        )

    @renamed_keywords(to_head_supplier_appid="to_head_supplier_app_id")
    @validate_request
    async def add_second_head_supplier_item(
        self,
        *,
        cooperative_item_id: int,
        head_supplier_item_link: str,
        plan_type: int,
        service_ratio: int,
        to_head_supplier_app_id: Optional[str] = None,
        start_time: Optional[int] = None,
        end_time: Optional[int] = None,
    ) -> StatusResponse:
        """接口英文名：add_secondheadsupplier_item

        该接口用于机构给帮卖机构供货。

        :param cooperative_item_id: cooperative_item_id和head_supplier_item_link必填其一。
        :type cooperative_item_id: int
        :param head_supplier_item_link: cooperative_item_id和head_supplier_item_link必填其一。
        :type head_supplier_item_link: str
        :param plan_type: 给帮卖机构设置的计划类型，1：定向计划 2：公开计划 （请注意，设置定向计划之前要先设置公开计划！！）。
        :type plan_type: int
        :param service_ratio: 商品帮卖服务费率，百万分之N，例如10000表示1%，数值需要能被1000整除。
        :type service_ratio: int
        :param to_head_supplier_app_id: 定向给该机构。
        :type to_head_supplier_app_id: Optional[str]
        :param start_time: 开始时间戳（秒），如果plan_type是定向计划，则可填。
        :type start_time: Optional[int]
        :param end_time: 结束时间戳（秒），如果plan_type是定向计划，则可填。
        :type end_time: Optional[int]
        :returns: StatusResponse 对象，记录微信返回的操作状态。errcode 为非零值时，客户端抛出接口异常。
        :rtype: StatusResponse

        https://developers.weixin.qq.com/doc/store/leagueheadsupplier/api/opentalent/getshop/api_add_secondheadsupplier_item.md
        """
        return await self._arequest(
            "POST",
            "/channels/ec/league/headsupplier/secondheadsupplieritem/add",
            json=AddSecondHeadSupplierItemRequest(
                cooperative_item_id=cooperative_item_id,
                head_supplier_item_link=head_supplier_item_link,
                plan_type=plan_type,
                service_ratio=service_ratio,
                to_head_supplier_appid=to_head_supplier_app_id,
                start_time=start_time,
                end_time=end_time,
            ).to_payload(),
            result_processor=response_parser(StatusResponse),
        )

    @renamed_keywords(to_head_supplier_appid="to_head_supplier_app_id")
    @validate_request
    async def get_second_head_supplier_item_list(
        self,
        *,
        plan_type: int,
        limit: int,
        offset: int,
        to_head_supplier_app_id: Optional[str] = None,
        title: Optional[str] = None,
        spu_id: Optional[int] = None,
        status: Optional[int] = None,
    ) -> GetSecondHeadSupplierItemListResponse:
        """接口英文名：get_secondheadsupplier_itemlist

        该接口用于机构获取已添加的推广计划。

        :param plan_type: 要拉取的计划类型。1：定向计划 2：公开计划。
        :type plan_type: int
        :param limit: 翻页参数，一页数量。
        :type limit: int
        :param offset: 翻页参数，页起始位置。
        :type offset: int
        :param to_head_supplier_app_id: 如果是定向计划，需要填定向的机构appid。
        :type to_head_supplier_app_id: Optional[str]
        :param title: 商品标题筛选，不填则不筛选（注：定向计划还不支持标题筛选）。
        :type title: Optional[str]
        :param spu_id: 商品id筛选，不填则不筛选。
        :type spu_id: Optional[int]
        :param status: 计划状态筛选，不填则不筛选。 1: 推广中 2：已结束 3： 暂停推广。
        :type status: Optional[int]
        :returns: GetSecondHeadSupplierItemListResponse 对象，包含 item_list、total_num。
        :rtype: GetSecondHeadSupplierItemListResponse

        https://developers.weixin.qq.com/doc/store/leagueheadsupplier/api/opentalent/getshop/api_get_secondheadsupplier_itemlist.md
        """
        return await self._arequest(
            "POST",
            "/channels/ec/league/headsupplier/secondheadsupplieritem/getlist",
            json=GetSecondHeadSupplierItemListRequest(
                plan_type=plan_type,
                to_head_supplier_appid=to_head_supplier_app_id,
                title=title,
                spu_id=spu_id,
                status=status,
                limit=limit,
                offset=offset,
            ).to_payload(),
            result_processor=response_parser(GetSecondHeadSupplierItemListResponse),
        )

    @renamed_keywords(to_head_supplier_appid="to_head_supplier_app_id")
    @validate_request
    async def update_second_head_supplier_item(
        self,
        *,
        plan_type: int,
        update_type: int,
        cooperative_item_id: int,
        head_supplier_item_link: str,
        service_ratio: Optional[int] = None,
        to_head_supplier_app_id: Optional[str] = None,
    ) -> StatusResponse:
        """接口英文名：update_secondheadsupplier_item

        该接口用于机构更新或删除已添加的推广计划。

        :param plan_type: 要拉取的计划类型。1：定向计划 2：公开计划。
        :type plan_type: int
        :param update_type: 1：更新佣金率 2：结束推广。
        :type update_type: int
        :param cooperative_item_id: cooperative_item_id和head_supplier_item_link必填其一。
        :type cooperative_item_id: int
        :param head_supplier_item_link: cooperative_item_id和head_supplier_item_link必填其一。
        :type head_supplier_item_link: str
        :param service_ratio: 更新的情况必填，单位是百万分之N，如10000是1%。
        :type service_ratio: Optional[int]
        :param to_head_supplier_app_id: 定向计划的情况必填，定向到的机构appid。
        :type to_head_supplier_app_id: Optional[str]
        :returns: StatusResponse 对象，记录微信返回的操作状态。errcode 为非零值时，客户端抛出接口异常。
        :rtype: StatusResponse

        https://developers.weixin.qq.com/doc/store/leagueheadsupplier/api/opentalent/getshop/api_update_secondheadsupplier_item.md
        """
        return await self._arequest(
            "POST",
            "/channels/ec/league/headsupplier/secondheadsupplieritem/update",
            json=UpdateSecondHeadSupplierItemRequest(
                plan_type=plan_type,
                update_type=update_type,
                cooperative_item_id=cooperative_item_id,
                head_supplier_item_link=head_supplier_item_link,
                service_ratio=service_ratio,
                to_head_supplier_appid=to_head_supplier_app_id,
            ).to_payload(),
            result_processor=response_parser(StatusResponse),
        )
