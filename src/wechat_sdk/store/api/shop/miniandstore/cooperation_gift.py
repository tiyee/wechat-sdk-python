from typing import List, Optional

from wechat_sdk.core.request import JSON, validate_request
from wechat_sdk.core.responses import (
    AccountResponse,
    account_response_parser,
    response_parser,
)
from wechat_sdk.store.api._api import StoreAPI
from wechat_sdk.store.models.shop.miniandstore.cooperation_gift import (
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
    SetPresentWishmessageRequest,
    StatusResponse,
)


class CooperationGiftAPI(StoreAPI):
    @validate_request
    def list_present_activity(
        self,
        *,
        offset: int,
        limit: int,
        shop_appid: Optional[str] = None,
        status: Optional[int] = None,
        type: Optional[int] = 0,
    ) -> AccountResponse[ListPresentActivityResponse]:
        """接口英文名：list_present_activity

        该接口用于查询小店礼物活动列表。

        :param offset: 偏移量。
        :type offset: int
        :param limit: 单次请求个数，最大为100。
        :type limit: int
        :param shop_appid: 小店appid。
        :type shop_appid: Optional[str]
        :param status: 活动状态：1 未开始，2 进行中，4 已开奖，5 失效。
        :type status: Optional[int]
        :param type: 类型：0 小店授权，1 自购，2 全部，默认为0。
        :type type: Optional[int]
        :returns: ListPresentActivityResponse 对象，包含 list、total_num。仅返回操作状态时为 StatusResponse。
        :rtype: AccountResponse[ListPresentActivityResponse]

        https://developers.weixin.qq.com/doc/store/shop/API/miniandstore/cooperation_gift/api_list_present_activity.md
        """
        return self._request(
            "POST",
            "/channels/ec/b2c/activity/list/promoter/get",
            json=ListPresentActivityRequest(
                offset=offset,
                limit=limit,
                shop_appid=shop_appid,
                status=status,
                type=type,
            ).to_payload(),
            result_processor=account_response_parser(ListPresentActivityResponse),
        )

    @validate_request
    def get_activity(
        self, *, shop_appid: str, activity_id: int
    ) -> AccountResponse[GetActivityResponse]:
        """接口英文名：get_activity

        该接口用于查询礼物活动详情。

        :param shop_appid: 小店appid。
        :type shop_appid: str
        :param activity_id: 小店活动id。
        :type activity_id: int
        :returns: GetActivityResponse 对象中的 activity 表示活动信息。仅返回操作状态时为 StatusResponse。
        :rtype: AccountResponse[GetActivityResponse]

        https://developers.weixin.qq.com/doc/store/shop/API/miniandstore/cooperation_gift/api_get_activity.md
        """
        return self._request(
            "POST",
            "/channels/ec/b2c/activity/info/promoter/get",
            json=GetActivityRequest(
                shop_appid=shop_appid, activity_id=activity_id
            ).to_payload(),
            result_processor=account_response_parser(GetActivityResponse),
        )

    @validate_request
    def set_present_receiver(
        self, *, present_order_id: str, sub_order_list: List[JSON]
    ) -> StatusResponse:
        """接口英文名：set_present_receiver

        该接口用于指定礼物收礼者。

        :param present_order_id: 礼物单ID。
        :type present_order_id: str
        :param sub_order_list: 礼物单子单列表。
            每个元素使用以下字段。

            - order_id（str，礼物单子单订单ID）
            - openid（str，收礼者openid）

        :type sub_order_list: List[JSON]
        :returns: StatusResponse 对象，记录微信返回的操作状态。errcode 为非零值时，客户端抛出接口异常。
        :rtype: StatusResponse

        https://developers.weixin.qq.com/doc/store/shop/API/miniandstore/cooperation_gift/api_set_present_receiver.md
        """
        return self._request(
            "POST",
            "/channels/ec/order/presentorder/receiver/set",
            json=SetPresentReceiverRequest(
                present_order_id=present_order_id, sub_order_list=sub_order_list
            ).to_payload(),
            result_processor=response_parser(StatusResponse),
        )

    @validate_request
    def create_present_order(
        self,
        *,
        activity_id: int,
        openid: str,
        shop_appid: str,
        wishmessage: str,
        product_id: int,
        sku_id: int,
        idempotent_id: Optional[str] = None,
    ) -> AccountResponse[CreatePresentOrderResponse]:
        """接口英文名：create_present_order

        该接口用于创建并发送礼物。

        :param activity_id: 活动id。
        :type activity_id: int
        :param openid: 用户openid。
        :type openid: str
        :param shop_appid: 合作小店appid。
        :type shop_appid: str
        :param wishmessage: 礼物祝福语信息，最大100字符。
        :type wishmessage: str
        :param product_id: 指定活动商品。
        :type product_id: int
        :param sku_id: 指定活动sku。
        :type sku_id: int
        :param idempotent_id: 幂等id。
        :type idempotent_id: Optional[str]
        :returns: CreatePresentOrderResponse 对象，包含 present_order_id、business_type、query。仅返回操作状态时为 StatusResponse。
        :rtype: AccountResponse[CreatePresentOrderResponse]

        https://developers.weixin.qq.com/doc/store/shop/API/miniandstore/cooperation_gift/api_create_present_order.md
        """
        return self._request(
            "POST",
            "/channels/ec/order/presentorder/create",
            json=CreatePresentOrderRequest(
                activity_id=activity_id,
                openid=openid,
                shop_appid=shop_appid,
                wishmessage=wishmessage,
                product_id=product_id,
                sku_id=sku_id,
                idempotent_id=idempotent_id,
            ).to_payload(),
            result_processor=account_response_parser(CreatePresentOrderResponse),
        )

    @validate_request
    def get_present_list(
        self,
        *,
        shop_appid: str,
        page_size: int,
        create_time_range: Optional[JSON] = None,
        update_time_range: Optional[JSON] = None,
        next_key: Optional[str] = None,
    ) -> AccountResponse[GetPresentListResponse]:
        """接口英文名：get_present_list

        该接口用于查询礼物订单列表。

        :param shop_appid: 小店appid。
        :type shop_appid: str
        :param page_size: 每页数量(不超过100)。
        :type page_size: int
        :param create_time_range: 礼物单创建时间范围，时间范围至少填一个。

            - start_time（数值，开始时间，秒级时间戳（距离end_time不可超过7天））
            - end_time（数值，结束时间，秒级时间戳（距离start_time不可超过7天））

        :type create_time_range: Optional[JSON]
        :param update_time_range: 礼物单更新时间范围，时间范围至少填一个。

            - start_time（数值，开始时间，秒级时间戳（距离end_time不可超过7天））
            - end_time（数值，结束时间，秒级时间戳（距离start_time不可超过7天））

        :type update_time_range: Optional[JSON]
        :param next_key: 分页参数，上一页请求返回，首次置空即可。
        :type next_key: Optional[str]
        :returns: GetPresentListResponse 对象。present_order_list（Optional[list[GetPresentListPresentOrderList]]）中每项的 present_order_id 为礼物单号，next_key（Optional[str]）用于读取下一页。仅返回操作状态时为 StatusResponse。
        :rtype: AccountResponse[GetPresentListResponse]

        https://developers.weixin.qq.com/doc/store/shop/API/miniandstore/cooperation_gift/api_get_present_list.md
        """
        return self._request(
            "POST",
            "/channels/ec/order/presentlist/get",
            json=GetPresentListRequest(
                create_time_range=create_time_range,
                update_time_range=update_time_range,
                shop_appid=shop_appid,
                page_size=page_size,
                next_key=next_key,
            ).to_payload(),
            result_processor=account_response_parser(GetPresentListResponse),
        )

    @validate_request
    def get_receiver_order_list(
        self,
        *,
        shop_appid: str,
        openid: str,
        page_size: int,
        create_time_range: Optional[JSON] = None,
        update_time_range: Optional[JSON] = None,
        next_key: Optional[str] = None,
    ) -> AccountResponse[GetReceiverOrderListResponse]:
        """接口英文名：get_receiver_order_list

        该接口用于查询收礼者订单列表。

        :param shop_appid: 小店appid。
        :type shop_appid: str
        :param openid: 收礼者openid。
        :type openid: str
        :param page_size: 每页数量(不超过100)。
        :type page_size: int
        :param create_time_range: 订单创建时间范围，时间范围至少填一个。

            - start_time（数值，开始时间，秒级时间戳（距离end_time不可超过7天））
            - end_time（数值，结束时间，秒级时间戳（距离start_time不可超过7天））

        :type create_time_range: Optional[JSON]
        :param update_time_range: 订单更新时间范围，时间范围至少填一个。

            - start_time（数值，开始时间，秒级时间戳（距离end_time不可超过7天））
            - end_time（数值，结束时间，秒级时间戳（距离start_time不可超过7天））

        :type update_time_range: Optional[JSON]
        :param next_key: 分页参数，上一页请求返回，首次置空即可。
        :type next_key: Optional[str]
        :returns: GetReceiverOrderListResponse 对象，包含 order_list、next_key。仅返回操作状态时为 StatusResponse。
        :rtype: AccountResponse[GetReceiverOrderListResponse]

        https://developers.weixin.qq.com/doc/store/shop/API/miniandstore/cooperation_gift/api_get_receiver_order_list.md
        """
        return self._request(
            "POST",
            "/channels/ec/order/receiverorderlist/get",
            json=GetReceiverOrderListRequest(
                create_time_range=create_time_range,
                update_time_range=update_time_range,
                shop_appid=shop_appid,
                openid=openid,
                page_size=page_size,
                next_key=next_key,
            ).to_payload(),
            result_processor=account_response_parser(GetReceiverOrderListResponse),
        )

    @validate_request
    def get_present(
        self, *, present_order_id: str
    ) -> AccountResponse[GetPresentResponse]:
        """接口英文名：get_present

        该接口用于查询礼物订单详情。

        :param present_order_id: 礼物单ID。
        :type present_order_id: str
        :returns: GetPresentResponse 对象中的 present 表示礼物单结构。仅返回操作状态时为 StatusResponse。
        :rtype: AccountResponse[GetPresentResponse]

        https://developers.weixin.qq.com/doc/store/shop/API/miniandstore/cooperation_gift/api_get_present.md
        """
        return self._request(
            "POST",
            "/channels/ec/order/present/get",
            json=GetPresentRequest(present_order_id=present_order_id).to_payload(),
            result_processor=account_response_parser(GetPresentResponse),
        )

    @validate_request
    def set_present_wishmessage(
        self, *, present_order_id: str, wish_message: str
    ) -> StatusResponse:
        """接口英文名：set_present_wishmessage

        该接口用于指定礼物单祝福语。

        :param present_order_id: 礼物单ID。
        :type present_order_id: str
        :param wish_message: 祝福语信息。
        :type wish_message: str
        :returns: StatusResponse 对象，记录微信返回的操作状态。errcode 为非零值时，客户端抛出接口异常。
        :rtype: StatusResponse

        https://developers.weixin.qq.com/doc/store/shop/API/miniandstore/cooperation_gift/api_set_present_wishmessage.md
        """
        return self._request(
            "POST",
            "/channels/ec/order/presentorder/wishmessage/set",
            json=SetPresentWishmessageRequest(
                present_order_id=present_order_id, wish_message=wish_message
            ).to_payload(),
            result_processor=response_parser(StatusResponse),
        )
