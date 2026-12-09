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


class CreateTimeRangeFields(RequestFields, total=False):
    start_time: Optional[JSONNumber]
    end_time: Optional[JSONNumber]


class GetClueCommssionClueClueDetailShopInfo(BaseResponse):
    app_id: Optional[str] = Field(None, alias="appid", description="所属小店appid")


class GetClueCommssionClueClueDetailProductInfo(BaseResponse):
    product_id: Optional[str] = Field(None, description="商品id")
    thumb_img: Optional[str] = Field(None, description="sku小图")
    title: Optional[str] = Field(None, description="商品标题")
    actual_payment: Optional[JSONNumber] = Field(None, description="可分佣金额")


class GetClueCommssionClueClueDetailOrderInfo(BaseResponse):
    order_status: Optional[int] = Field(
        None, description="订单状态，枚举值详情请参考下文"
    )


class GetClueCommssionClueClueDetailSharerInfo(BaseResponse):
    sharer_app_id: Optional[str] = Field(
        None, alias="sharer_appid", description="推客appid"
    )
    nickname: Optional[str] = Field(None, description="推客昵称")
    open_sharer_id: Optional[str] = Field(
        None, alias="opensharerid", description="分享者和机构的关系信息"
    )


class GetClueCommssionClueClueDetailBuyerInfo(BaseResponse):
    open_id: Optional[str] = Field(None, description="购买者的openid")
    union_id: Optional[str] = Field(None, description="购买者的unionid")


class GetClueCommssionClueClueDetailBuyer(BaseResponse):
    open_id: Optional[str] = Field(None, description="用户在当前应用的 OpenID")
    union_id: Optional[str] = Field(
        None, description="用户在同一开放平台账号下的 UnionID"
    )


class GetClueCommssionClueClueDetail(BaseResponse):
    shop_info: Optional[GetClueCommssionClueClueDetailShopInfo] = Field(
        None, description="小店商家信息"
    )
    product_info: Optional[GetClueCommssionClueClueDetailProductInfo] = Field(
        None, description="佣金单商品信息"
    )
    order_info: Optional[GetClueCommssionClueClueDetailOrderInfo] = Field(
        None, description="订单信息"
    )
    sharer_info: Optional[GetClueCommssionClueClueDetailSharerInfo] = Field(
        None, description="推客信息"
    )
    buyer_info: Optional[GetClueCommssionClueClueDetailBuyerInfo] = Field(
        None, description="买家信息"
    )
    buyer: Optional[GetClueCommssionClueClueDetailBuyer] = Field(
        None, description="买家信息"
    )


class GetClueCommssionClue(BaseResponse):
    order_id: Optional[str] = Field(None, description="订单号")
    sku_id: Optional[Union[int, str]] = Field(None, description="商品skuid")
    create_time: Optional[int] = Field(None, description="秒级时间戳")
    update_time: Optional[int] = Field(None, description="秒级时间戳")
    clue_detail: Optional[GetClueCommssionClueClueDetail] = Field(
        None, description="线索订单详情"
    )
    status: Optional[int] = Field(None, description="处理状态")


class GetClueResponse(BaseResponse):
    commssion_clue: Optional[GetClueCommssionClue] = Field(
        None, description="线索订单结构"
    )


class GetClueListList(BaseResponse):
    order_id: Optional[Union[int, str]] = Field(None, description="订单id")
    sku_id: Optional[Union[int, str]] = Field(None, description="skuid")


class GetClueListResponse(BaseResponse):
    list: Optional[List[GetClueListList]] = Field(None, description="结果列表")
    next_key: Optional[str] = Field(
        None, description="本次翻页的上下文，用于顺序翻页请求"
    )
    has_more: Optional[bool] = Field(None, description="是否还有剩余商品")


class GetClueRequest(BaseRequest):
    order_id: str = Field(
        description="订单号，可从推客机构获取内容推广的自营商品订单列表获得。"
    )
    sku_id: str = Field(
        description="商品skuid，可从推客机构获取内容推广的自营商品订单列表获得。"
    )


class GetClueListRequest(BaseRequest):
    app_id: Optional[str] = Field(
        None, alias="appid", description="线索订单所属小店appid。"
    )
    sharer_app_id: Optional[str] = Field(
        None,
        alias="sharer_appid",
        description="用于查询推客，或者达人平台产生的订单数据。",
    )
    create_time_range: RequestObject[CreateTimeRangeFields] = Field(
        description="佣金单创建时间范围。"
    )
    page_size: int = Field(le=100, description="单页数量（不超过100）。")
    next_key: Optional[str] = Field(
        None,
        description="由上次请求返回，顺序翻页时需要传入, 会从上次返回的结果往后翻一页。",
    )
