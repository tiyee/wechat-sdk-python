from typing import List, Optional, Union

from pydantic import Field

from .....core.models import (
    BaseRequest,
    BaseResponse,
    JSONNumber,
    RequestFields,
    RequestObject,
)
from .....core.models import StatusResponse as StatusResponse


class SubOrderListFields(RequestFields, total=False):
    order_id: Optional[str]
    openid: Optional[str]


class CreateTimeRangeFields(RequestFields, total=False):
    start_time: Optional[JSONNumber]
    end_time: Optional[JSONNumber]


class UpdateTimeRangeFields(RequestFields, total=False):
    start_time: Optional[JSONNumber]
    end_time: Optional[JSONNumber]


class ListPresentActivityList(BaseResponse):
    shop_app_id: Optional[str] = Field(
        None, alias="shop_appid", description="小店appid"
    )
    shop_nickname: Optional[str] = Field(None, description="小店昵称")
    activity_id: Optional[Union[int, str]] = Field(None, description="小店活动id")
    status: Optional[int] = Field(None, description="活动状态")
    type: Optional[int] = Field(None, description="类型")


class ListPresentActivityResponse(BaseResponse):
    list: Optional[List[ListPresentActivityList]] = Field(None, description="信息列表")
    total_num: Optional[int] = Field(None, description="总数")


class GetActivityActivityInfoBasicInfoShopInfo(BaseResponse):
    nickname: Optional[str] = Field(None, description="小店昵称")
    app_id: Optional[str] = Field(None, alias="appid", description="小店appid")


class GetActivityActivityInfoBasicInfo(BaseResponse):
    activity_start_time: Optional[Union[int, str]] = Field(
        None, description="活动开始时间，单位为秒"
    )
    activity_end_time: Optional[Union[int, str]] = Field(
        None, description="活动结束时间，单位为秒"
    )
    shop_info: Optional[GetActivityActivityInfoBasicInfoShopInfo] = Field(
        None, description="小店信息"
    )


class GetActivityActivityInfoPrizeInfoProductInfoList(BaseResponse):
    product_id: Optional[Union[int, str]] = Field(None, description="商品spuid")
    sku_id: Optional[Union[int, str]] = Field(None, description="商品skuid")
    product_img_url: Optional[str] = Field(None, description="商品图片url")
    product_name: Optional[str] = Field(None, description="商品名称")
    price: Optional[Union[int, str]] = Field(None, description="售卖单价，单位为分")
    sku_name: Optional[str] = Field(None, description="商品sku名称")
    stock_num: Optional[Union[int, str]] = Field(None, description="活动sku总库存")
    can_use_stock_num: Optional[Union[int, str]] = Field(
        None, description="活动sku剩余库存，小店授权类型才有"
    )


class GetActivityActivityInfoPrizeInfo(BaseResponse):
    product_info_list: Optional[
        list[GetActivityActivityInfoPrizeInfoProductInfoList]
    ] = Field(None, description="商品信息列表")
    present_order_id: Optional[int] = Field(
        None, description="礼物订单号，自购类型才有"
    )


class GetActivityActivityInfo(BaseResponse):
    basic_info: Optional[GetActivityActivityInfoBasicInfo] = Field(
        None, description="活动基础信息"
    )
    prize_info: Optional[GetActivityActivityInfoPrizeInfo] = Field(
        None, description="活动礼物商品信息"
    )


class GetActivityActivity(BaseResponse):
    activity_id: Optional[Union[int, str]] = Field(None, description="活动id")
    info: Optional[GetActivityActivityInfo] = Field(None, description="活动信息")
    status: Optional[int] = Field(None, description="活动状态")


class GetActivityResponse(BaseResponse):
    activity: Optional[GetActivityActivity] = Field(None, description="活动信息")


class CreatePresentOrderResponse(BaseResponse):
    present_order_id: Optional[Union[int, str]] = Field(None, description="礼物单id")
    business_type: Optional[str] = Field(
        None, description="外部app跳转业务类型(仅外部应用身份调用返回)"
    )
    query: Optional[str] = Field(
        None, description="外部app跳转参数(仅外部应用身份调用返回)"
    )


class GetPresentListPresentOrderList(BaseResponse):
    present_order_id: Optional[str] = Field(None, description="礼物订单号")


class GetPresentListResponse(BaseResponse):
    present_order_list: Optional[list[GetPresentListPresentOrderList]] = Field(
        None, description="本页礼物订单记录，每项包含对应的礼物单号"
    )
    next_key: Optional[str] = Field(None, description="分页参数，下一页请求时传入")


class GetReceiverOrderListOrderList(BaseResponse):
    present_order_id: Optional[str] = Field(None, description="礼物单ID")
    order_id: Optional[str] = Field(None, description="订单ID")


class GetReceiverOrderListResponse(BaseResponse):
    order_list: Optional[list[GetReceiverOrderListOrderList]] = Field(
        None, description="订单列表"
    )
    next_key: Optional[str] = Field(None, description="分页参数")


class GetPresentPresentPresentDetailPriceInfo(BaseResponse):
    order_price: Optional[int] = Field(None, description="礼物单价格")


class GetPresentPresentPresentDetailPayInfo(BaseResponse):
    pay_time: Optional[int] = Field(None, description="礼物单支付时间")


class GetPresentPresentPresentDetail(BaseResponse):
    price_info: Optional[GetPresentPresentPresentDetailPriceInfo] = Field(
        None, description="价格信息"
    )
    pay_info: Optional[GetPresentPresentPresentDetailPayInfo] = Field(
        None, description="支付信息"
    )
    wish_message: Optional[str] = Field(None, alias="wishmessage", description="祝福语")


class GetPresentPresentSubOrderList(BaseResponse):
    order_id: Optional[str] = Field(None, description="子单订单ID")
    open_id: Optional[str] = Field(None, alias="openid", description="收礼者openid")
    status: Optional[int] = Field(None, description="子单订单状态")


class GetPresentPresent(BaseResponse):
    present_order_id: Optional[str] = Field(None, description="礼物单ID")
    create_time: Optional[int] = Field(None, description="创建时间，秒级时间戳")
    present_detail: Optional[GetPresentPresentPresentDetail] = Field(
        None, description="礼物单详情"
    )
    sub_order_list: Optional[list[GetPresentPresentSubOrderList]] = Field(
        None, description="礼物单中的子单列表"
    )
    is_b2c_free_present: Optional[bool] = Field(
        None, description="礼物单是否付款 0：已付款 1：无需付款"
    )
    activity_id: Optional[str] = Field(None, description="礼物单关联的活动ID")


class GetPresentResponse(BaseResponse):
    present: Optional[GetPresentPresent] = Field(None, description="礼物单结构")


class ListPresentActivityRequest(BaseRequest):
    offset: int = Field(description="偏移量。")
    limit: int = Field(le=100, description="单次请求个数，最大为100。")
    shop_app_id: Optional[str] = Field(
        None, alias="shop_appid", description="小店appid。"
    )
    status: Optional[int] = Field(
        None, description="活动状态：1 未开始，2 进行中，4 已开奖，5 失效。"
    )
    type: Optional[int] = Field(
        0, description="类型：0 小店授权，1 自购，2 全部，默认为0。"
    )


class GetActivityRequest(BaseRequest):
    shop_app_id: str = Field(alias="shop_appid", description="小店appid。")
    activity_id: int = Field(description="小店活动id。")


class SetPresentReceiverRequest(BaseRequest):
    present_order_id: str = Field(description="礼物单ID。")
    sub_order_list: List[RequestObject[SubOrderListFields]] = Field(
        description="礼物单子单列表。"
    )


class CreatePresentOrderRequest(BaseRequest):
    activity_id: int = Field(description="活动id。")
    open_id: str = Field(alias="openid", description="用户openid。")
    shop_app_id: str = Field(alias="shop_appid", description="合作小店appid。")
    wish_message: str = Field(
        max_length=100, alias="wishmessage", description="礼物祝福语信息，最大100字符。"
    )
    product_id: int = Field(description="指定活动商品。")
    sku_id: int = Field(description="指定活动sku。")
    idempotent_id: Optional[str] = Field(None, description="幂等id。")


class GetPresentListRequest(BaseRequest):
    create_time_range: Optional[RequestObject[CreateTimeRangeFields]] = Field(
        None, description="礼物单创建时间范围，时间范围至少填一个。"
    )
    update_time_range: Optional[RequestObject[UpdateTimeRangeFields]] = Field(
        None, description="礼物单更新时间范围，时间范围至少填一个。"
    )
    shop_app_id: str = Field(alias="shop_appid", description="小店appid。")
    page_size: int = Field(le=100, description="每页数量(不超过100)。")
    next_key: Optional[str] = Field(
        None, description="分页参数，上一页请求返回，首次置空即可。"
    )


class GetReceiverOrderListRequest(BaseRequest):
    create_time_range: Optional[RequestObject[CreateTimeRangeFields]] = Field(
        None, description="订单创建时间范围，时间范围至少填一个。"
    )
    update_time_range: Optional[RequestObject[UpdateTimeRangeFields]] = Field(
        None, description="订单更新时间范围，时间范围至少填一个。"
    )
    shop_app_id: str = Field(alias="shop_appid", description="小店appid。")
    open_id: str = Field(alias="openid", description="收礼者openid。")
    page_size: int = Field(le=100, description="每页数量(不超过100)。")
    next_key: Optional[str] = Field(
        None, description="分页参数，上一页请求返回，首次置空即可。"
    )


class GetPresentRequest(BaseRequest):
    present_order_id: str = Field(description="礼物单ID。")


class SetPresentWishMessageRequest(BaseRequest):
    present_order_id: str = Field(description="礼物单ID。")
    wish_message: str = Field(description="祝福语信息。")
