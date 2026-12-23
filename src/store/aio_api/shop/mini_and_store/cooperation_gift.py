# Generated from src/store/api/shop/mini_and_store/cooperation_gift.py by tools/generate_aio_api.py.
"""微信小店小程序合作礼物活动接口."""

from typing import List, Optional

from .....core.request import JSON, renamed_keywords, validate_request
from .....core.responses import response_parser
from ....models.shop.mini_and_store.cooperation_gift import (
    CreatePresentOrderRequest,
    CreatePresentOrderResponse,
    GetActivityRequest,
    GetActivityResponse,
    GetPresentListRequest,
    GetPresentListResponse,
    GetPresentRequest,
    GetPresentResponse,
    GetReceiverOrderListRequest,
    GetReceiverOrderListResponse,
    ListPresentActivityRequest,
    ListPresentActivityResponse,
    SetPresentReceiverRequest,
    SetPresentWishMessageRequest,
    StatusResponse,
)
from ..._api import StoreAPI


class CooperationGiftAPI(StoreAPI):
    """微信小店小程序合作礼物活动接口."""

    @renamed_keywords(type="activity_type", shop_appid="shop_app_id")
    @validate_request
    async def list_present_activity(
        self,
        *,
        offset: int,
        limit: int,
        shop_app_id: Optional[str] = None,
        status: Optional[int] = None,
        activity_type: Optional[int] = 0,
    ) -> ListPresentActivityResponse:
        """接口英文名：list_present_activity.

        该接口用于查询小店礼物活动列表。

        Args:
            offset (int): 偏移量。
            limit (int): 单次请求个数，最大为100。
            shop_app_id (Optional[str]): 小店appid。
            status (Optional[int]): 活动状态：1 未开始，2 进行中，4 已开奖，5 失效。
            activity_type (Optional[int]): 类型：0 小店授权，1 自购，2 全部，默认为0。

        Returns:
            ListPresentActivityResponse: 包含 list、total_num。

        Notes:
            https://developers.weixin.qq.com/doc/store/shop/API/miniandstore/cooperation_gift/api_list_present_activity.md
        """
        return await self._arequest(
            "POST",
            "/channels/ec/b2c/activity/list/promoter/get",
            json=ListPresentActivityRequest(
                offset=offset,
                limit=limit,
                shop_appid=shop_app_id,
                status=status,
                type=activity_type,
            ).to_payload(),
            result_processor=response_parser(ListPresentActivityResponse),
        )

    @renamed_keywords(shop_appid="shop_app_id")
    @validate_request
    async def get_activity(
        self, *, shop_app_id: str, activity_id: int
    ) -> GetActivityResponse:
        """接口英文名：get_activity.

        该接口用于查询礼物活动详情。

        Args:
            shop_app_id (str): 小店appid。
            activity_id (int): 小店活动id。

        Returns:
            GetActivityResponse: activity 表示活动信息。

        Notes:
            https://developers.weixin.qq.com/doc/store/shop/API/miniandstore/cooperation_gift/api_get_activity.md
        """
        return await self._arequest(
            "POST",
            "/channels/ec/b2c/activity/info/promoter/get",
            json=GetActivityRequest(
                shop_appid=shop_app_id, activity_id=activity_id
            ).to_payload(),
            result_processor=response_parser(GetActivityResponse),
        )

    @validate_request
    async def set_present_receiver(
        self, *, present_order_id: str, sub_order_list: List[JSON]
    ) -> StatusResponse:
        """接口英文名：set_present_receiver.

        该接口用于指定礼物收礼者。

        Args:
            present_order_id (str): 礼物单ID。
            sub_order_list (List[JSON]): 礼物单子单列表。
                每个元素使用以下字段。

                - order_id（str，礼物单子单订单ID）
                - openid（str，收礼者openid）

        Returns:
            StatusResponse: 记录微信返回的操作状态。errcode 为非零值时，客户端抛出接口异常。

        Notes:
            https://developers.weixin.qq.com/doc/store/shop/API/miniandstore/cooperation_gift/api_set_present_receiver.md
        """
        return await self._arequest(
            "POST",
            "/channels/ec/order/presentorder/receiver/set",
            json=SetPresentReceiverRequest(
                present_order_id=present_order_id, sub_order_list=sub_order_list
            ).to_payload(),
            result_processor=response_parser(StatusResponse),
        )

    @renamed_keywords(
        openid="open_id", shop_appid="shop_app_id", wishmessage="wish_message"
    )
    @validate_request
    async def create_present_order(
        self,
        *,
        activity_id: int,
        open_id: str,
        shop_app_id: str,
        wish_message: str,
        product_id: int,
        sku_id: int,
        idempotent_id: Optional[str] = None,
    ) -> CreatePresentOrderResponse:
        """接口英文名：create_present_order.

        该接口用于创建并发送礼物。

        Args:
            activity_id (int): 活动id。
            open_id (str): 用户openid。
            shop_app_id (str): 合作小店appid。
            wish_message (str): 礼物祝福语信息，最大100字符。
            product_id (int): 指定活动商品。
            sku_id (int): 指定活动sku。
            idempotent_id (Optional[str]): 幂等id。

        Returns:
            CreatePresentOrderResponse: 包含 present_order_id、business_type、query。

        Notes:
            https://developers.weixin.qq.com/doc/store/shop/API/miniandstore/cooperation_gift/api_create_present_order.md
        """
        return await self._arequest(
            "POST",
            "/channels/ec/order/presentorder/create",
            json=CreatePresentOrderRequest(
                activity_id=activity_id,
                openid=open_id,
                shop_appid=shop_app_id,
                wishmessage=wish_message,
                product_id=product_id,
                sku_id=sku_id,
                idempotent_id=idempotent_id,
            ).to_payload(),
            result_processor=response_parser(CreatePresentOrderResponse),
        )

    @renamed_keywords(shop_appid="shop_app_id")
    @validate_request
    async def get_present_list(
        self,
        *,
        shop_app_id: str,
        page_size: int,
        create_time_range: Optional[JSON] = None,
        update_time_range: Optional[JSON] = None,
        next_key: Optional[str] = None,
    ) -> GetPresentListResponse:
        """接口英文名：get_present_list.

        该接口用于查询礼物订单列表。

        Args:
            shop_app_id (str): 小店appid。
            page_size (int): 每页数量(不超过100)。
            create_time_range (Optional[JSON]): 礼物单创建时间范围，时间范围至少填一个。

                - start_time（数值，开始时间，秒级时间戳（距离end_time不可超过7天））
                - end_time（数值，结束时间，秒级时间戳（距离start_time不可超过7天））
            update_time_range (Optional[JSON]): 礼物单更新时间范围，时间范围至少填一个。

                - start_time（数值，开始时间，秒级时间戳（距离end_time不可超过7天））
                - end_time（数值，结束时间，秒级时间戳（距离start_time不可超过7天））
            next_key (Optional[str]): 分页参数，上一页请求返回，首次置空即可。

        Returns:
            GetPresentListResponse: present_order_list（Optional[list[GetPresentListPresentOrderList]]）中每项的 present_order_id 为礼物单号，next_key（Optional[str]）用于读取下一页。

        Notes:
            https://developers.weixin.qq.com/doc/store/shop/API/miniandstore/cooperation_gift/api_get_present_list.md
        """
        return await self._arequest(
            "POST",
            "/channels/ec/order/presentlist/get",
            json=GetPresentListRequest(
                create_time_range=create_time_range,
                update_time_range=update_time_range,
                shop_appid=shop_app_id,
                page_size=page_size,
                next_key=next_key,
            ).to_payload(),
            result_processor=response_parser(GetPresentListResponse),
        )

    @renamed_keywords(shop_appid="shop_app_id", openid="open_id")
    @validate_request
    async def get_receiver_order_list(
        self,
        *,
        shop_app_id: str,
        open_id: str,
        page_size: int,
        create_time_range: Optional[JSON] = None,
        update_time_range: Optional[JSON] = None,
        next_key: Optional[str] = None,
    ) -> GetReceiverOrderListResponse:
        """接口英文名：get_receiver_order_list.

        该接口用于查询收礼者订单列表。

        Args:
            shop_app_id (str): 小店appid。
            open_id (str): 收礼者openid。
            page_size (int): 每页数量(不超过100)。
            create_time_range (Optional[JSON]): 订单创建时间范围，时间范围至少填一个。

                - start_time（数值，开始时间，秒级时间戳（距离end_time不可超过7天））
                - end_time（数值，结束时间，秒级时间戳（距离start_time不可超过7天））
            update_time_range (Optional[JSON]): 订单更新时间范围，时间范围至少填一个。

                - start_time（数值，开始时间，秒级时间戳（距离end_time不可超过7天））
                - end_time（数值，结束时间，秒级时间戳（距离start_time不可超过7天））
            next_key (Optional[str]): 分页参数，上一页请求返回，首次置空即可。

        Returns:
            GetReceiverOrderListResponse: 包含 order_list、next_key。

        Notes:
            https://developers.weixin.qq.com/doc/store/shop/API/miniandstore/cooperation_gift/api_get_receiver_order_list.md
        """
        return await self._arequest(
            "POST",
            "/channels/ec/order/receiverorderlist/get",
            json=GetReceiverOrderListRequest(
                create_time_range=create_time_range,
                update_time_range=update_time_range,
                shop_appid=shop_app_id,
                openid=open_id,
                page_size=page_size,
                next_key=next_key,
            ).to_payload(),
            result_processor=response_parser(GetReceiverOrderListResponse),
        )

    @validate_request
    async def get_present(self, *, present_order_id: str) -> GetPresentResponse:
        """接口英文名：get_present.

        该接口用于查询礼物订单详情。

        Args:
            present_order_id (str): 礼物单ID。

        Returns:
            GetPresentResponse: present 表示礼物单结构。

        Notes:
            https://developers.weixin.qq.com/doc/store/shop/API/miniandstore/cooperation_gift/api_get_present.md
        """
        return await self._arequest(
            "POST",
            "/channels/ec/order/present/get",
            json=GetPresentRequest(present_order_id=present_order_id).to_payload(),
            result_processor=response_parser(GetPresentResponse),
        )

    @validate_request
    async def set_present_wish_message(
        self, *, present_order_id: str, wish_message: str
    ) -> StatusResponse:
        """接口英文名：set_present_wishmessage.

        该接口用于指定礼物单祝福语。

        Args:
            present_order_id (str): 礼物单ID。
            wish_message (str): 祝福语信息。

        Returns:
            StatusResponse: 记录微信返回的操作状态。errcode 为非零值时，客户端抛出接口异常。

        Notes:
            https://developers.weixin.qq.com/doc/store/shop/API/miniandstore/cooperation_gift/api_set_present_wishmessage.md
        """
        return await self._arequest(
            "POST",
            "/channels/ec/order/presentorder/wishmessage/set",
            json=SetPresentWishMessageRequest(
                present_order_id=present_order_id, wish_message=wish_message
            ).to_payload(),
            result_processor=response_parser(StatusResponse),
        )
