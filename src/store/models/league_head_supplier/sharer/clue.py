"""微信小店分享员线索的数据模型."""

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
    """佣金单创建时间范围的字段.

    Attributes:
        start_time: 开始时间，秒级时间戳。
        end_time: 结束时间，秒级时间戳。
    """

    start_time: Optional[JSONNumber]
    end_time: Optional[JSONNumber]


class GetClueCommssionClueClueDetailShopInfo(BaseResponse):
    """小店商家信息.

    Attributes:
        app_id: 所属小店appid。
    """

    app_id: Optional[str] = Field(None, alias="appid", description="所属小店appid")


class GetClueCommssionClueClueDetailProductInfo(BaseResponse):
    """佣金单商品信息.

    Attributes:
        product_id: 商品id。
        thumb_img: sku小图。
        title: 商品标题。
        actual_payment: 可分佣金额。
    """

    product_id: Optional[str] = Field(None, description="商品id")
    thumb_img: Optional[str] = Field(None, description="sku小图")
    title: Optional[str] = Field(None, description="商品标题")
    actual_payment: Optional[JSONNumber] = Field(None, description="可分佣金额")


class GetClueCommssionClueClueDetailOrderInfo(BaseResponse):
    """订单信息.

    Attributes:
        order_status: 订单状态，枚举值详情请参考下文。
    """

    order_status: Optional[int] = Field(
        None, description="订单状态，枚举值详情请参考下文"
    )


class GetClueCommssionClueClueDetailSharerInfo(BaseResponse):
    """推客信息.

    Attributes:
        sharer_app_id: 推客appid。协议字段为 sharer_appid。
        nickname: 推客昵称。
        open_sharer_id: 分享者和机构的关系信息。协议字段为 opensharerid。
    """

    sharer_app_id: Optional[str] = Field(
        None, alias="sharer_appid", description="推客appid"
    )
    nickname: Optional[str] = Field(None, description="推客昵称")
    open_sharer_id: Optional[str] = Field(
        None, alias="opensharerid", description="分享者和机构的关系信息"
    )


class GetClueCommssionClueClueDetailBuyerInfo(BaseResponse):
    """买家信息.

    Attributes:
        open_id: 购买者的openid。
        union_id: 购买者的unionid。
    """

    open_id: Optional[str] = Field(None, description="购买者的openid")
    union_id: Optional[str] = Field(None, description="购买者的unionid")


class GetClueCommssionClueClueDetailBuyer(BaseResponse):
    """买家信息.

    Attributes:
        open_id: 用户在当前应用的 OpenID。
        union_id: 用户在同一开放平台账号下的 UnionID。
    """

    open_id: Optional[str] = Field(None, description="用户在当前应用的 OpenID")
    union_id: Optional[str] = Field(
        None, description="用户在同一开放平台账号下的 UnionID"
    )


class GetClueCommssionClueClueDetail(BaseResponse):
    """线索订单详情.

    Attributes:
        shop_info: 小店商家信息。
        product_info: 佣金单商品信息。
        order_info: 订单信息。
        sharer_info: 推客信息。
        buyer_info: 买家信息。
        buyer: 买家信息。
    """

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
    """线索订单结构的字段.

    Attributes:
        order_id: 订单号。
        sku_id: 商品skuid。
        create_time: 秒级时间戳。
        update_time: 秒级时间戳。
        clue_detail: 线索订单详情。
        status: 处理状态。
    """

    order_id: Optional[str] = Field(None, description="订单号")
    sku_id: Optional[Union[int, str]] = Field(None, description="商品skuid")
    create_time: Optional[int] = Field(None, description="秒级时间戳")
    update_time: Optional[int] = Field(None, description="秒级时间戳")
    clue_detail: Optional[GetClueCommssionClueClueDetail] = Field(
        None, description="线索订单详情"
    )
    status: Optional[int] = Field(None, description="处理状态")


class GetClueResponse(BaseResponse):
    """推客机构获取内容推广的自营商品订单详情的响应数据.

    Attributes:
        commssion_clue: 线索订单结构。
    """

    commssion_clue: Optional[GetClueCommssionClue] = Field(
        None, description="线索订单结构"
    )


class GetClueListList(BaseResponse):
    """结果条目.

    Attributes:
        order_id: 订单id。
        sku_id: SKU 标识。
    """

    order_id: Optional[Union[int, str]] = Field(None, description="订单id")
    sku_id: Optional[Union[int, str]] = Field(None, description="skuid")


class GetClueListResponse(BaseResponse):
    """推客机构获取内容推广的自营商品订单列表的响应数据.

    Attributes:
        list: 结果列表。
        next_key: 本次翻页的上下文，用于顺序翻页请求。
        has_more: 是否还有下一页。
    """

    list: Optional[List[GetClueListList]] = Field(None, description="结果列表")
    next_key: Optional[str] = Field(
        None, description="本次翻页的上下文，用于顺序翻页请求"
    )
    has_more: Optional[bool] = Field(None, description="是否还有剩余商品")


class GetClueRequest(BaseRequest):
    """推客机构获取内容推广的自营商品订单详情的请求参数.

    Attributes:
        order_id: 订单号，可从推客机构获取内容推广的自营商品订单列表获得。
        sku_id: 商品skuid，可从推客机构获取内容推广的自营商品订单列表获得。
    """

    order_id: str = Field(
        description="订单号，可从推客机构获取内容推广的自营商品订单列表获得。"
    )
    sku_id: str = Field(
        description="商品skuid，可从推客机构获取内容推广的自营商品订单列表获得。"
    )


class GetClueListRequest(BaseRequest):
    """推客机构获取内容推广的自营商品订单列表的请求参数.

    Attributes:
        app_id: 线索订单所属小店appid。
        sharer_app_id: 用于查询推客，或者达人平台产生的订单数据。协议字段为 sharer_appid。
        create_time_range: 佣金单创建时间范围。
        page_size: 单页数量（不超过100）。
        next_key: 由上次请求返回，顺序翻页时需要传入, 会从上次返回的结果往后翻一页。
    """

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
