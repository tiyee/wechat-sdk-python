"""微信小店团长与供货商订单的数据模型."""

from typing import List, Optional, Union

from pydantic import Field

from ....core.models import (
    BaseRequest,
    BaseResponse,
    JSONNumber,
    RequestFields,
    RequestObject,
)
from ....core.models import StatusResponse as StatusResponse


class CreateTimeRangeFields(RequestFields, total=False):
    """创建时间范围.

    Attributes:
        start_time: 开始时间，秒级时间戳。
        end_time: 结束时间，秒级时间戳。
    """

    start_time: Optional[JSONNumber]
    end_time: Optional[JSONNumber]


class UpdateTimeRangeFields(RequestFields, total=False):
    """更新时间范围.

    Attributes:
        start_time: 开始时间，秒级时间戳。
        end_time: 结束时间，秒级时间戳。
    """

    start_time: Optional[JSONNumber]
    end_time: Optional[JSONNumber]


class GetOrderCommssionOrderOrderDetailShopInfo(BaseResponse):
    """小店商家信息.

    Attributes:
        app_id: 所属小店appid。
        shop_name: 小店名称。
    """

    app_id: Optional[str] = Field(None, alias="appid", description="所属小店appid")
    shop_name: Optional[str] = Field(None, description="小店名称")


class GetOrderCommssionOrderOrderDetailProductInfo(BaseResponse):
    """佣金单商品信息.

    Attributes:
        product_id: 商品id。
        thumb_img: sku小图。
        title: 商品标题。
        actual_payment: 订单实付金额【单位：分】。
        product_cnt: 商品数量。
    """

    product_id: Optional[Union[int, str]] = Field(None, description="商品id")
    thumb_img: Optional[str] = Field(None, description="sku小图")
    title: Optional[str] = Field(None, description="商品标题")
    actual_payment: Optional[int] = Field(None, description="订单实付金额【单位：分】")
    product_cnt: Optional[int] = Field(None, description="商品数量")


class GetOrderCommssionOrderOrderDetailOrderInfo(BaseResponse):
    """订单信息.

    Attributes:
        status: 订单状态，枚举值详情请参考下文。
        create_time: 订单创建时间。
        pay_time: 订单支付时间。
        update_time: 订单更新时间。
        order_status: 订单状态。
    """

    status: Optional[int] = Field(None, description="订单状态，枚举值详情请参考下文")
    create_time: Optional[int] = Field(None, description="订单创建时间")
    pay_time: Optional[int] = Field(None, description="订单支付时间")
    update_time: Optional[int] = Field(None, description="订单更新时间")
    order_status: Optional[int] = Field(None, description="订单状态")


class GetOrderCommssionOrderOrderDetailCommissionInfoFinderInfo(BaseResponse):
    """视频号达人信息.

    Attributes:
        nickname: 视频号昵称。
        ratio: 佣金率[0, 1000000]。
        amount: 佣金。
        open_finder_id: 视频号openfinderid。
        head_img_url: 头像。
    """

    nickname: Optional[str] = Field(None, description="视频号昵称")
    ratio: Optional[JSONNumber] = Field(None, description="佣金率[0, 1000000]")
    amount: Optional[JSONNumber] = Field(None, description="佣金")
    open_finder_id: Optional[str] = Field(
        None, alias="openfinderid", description="视频号openfinderid"
    )
    head_img_url: Optional[str] = Field(None, description="头像")


class GetOrderCommssionOrderOrderDetailCommissionInfoSharerInfo(BaseResponse):
    """推客分佣信息.

    Attributes:
        sharer_app_id: 推客appid。协议字段为 sharer_appid。
        nickname: 推客昵称。
        ratio: 佣金率[0, 1000000]。
        amount: 佣金。
        open_sharer_id: 推客的opensharerid。
        head_img_url: 头像。
    """

    sharer_app_id: Optional[str] = Field(
        None, alias="sharer_appid", description="推客appid"
    )
    nickname: Optional[str] = Field(None, description="推客昵称")
    ratio: Optional[JSONNumber] = Field(None, description="佣金率[0, 1000000]")
    amount: Optional[JSONNumber] = Field(None, description="佣金")
    open_sharer_id: Optional[str] = Field(
        None, alias="opensharerid", description="推客的opensharerid"
    )
    head_img_url: Optional[str] = Field(None, description="头像")


class GetOrderCommssionOrderOrderDetailCommissionInfoTalentInfo(BaseResponse):
    """新带货达人信息.

    Attributes:
        talent_app_id: 新带货达人appid。协议字段为 talent_appid。
        nickname: 达人昵称。
        ratio: 佣金率[0, 1000000]。
        amount: 佣金。
        open_talent_id: 带货助手的opentalentid。
        head_img_url: 头像。
    """

    talent_app_id: Optional[str] = Field(
        None, alias="talent_appid", description="新带货达人appid"
    )
    nickname: Optional[str] = Field(None, description="达人昵称")
    ratio: Optional[JSONNumber] = Field(None, description="佣金率[0, 1000000]")
    amount: Optional[JSONNumber] = Field(None, description="佣金")
    open_talent_id: Optional[str] = Field(
        None, alias="opentalentid", description="带货助手的opentalentid"
    )
    head_img_url: Optional[str] = Field(None, description="头像")


class GetOrderCommssionOrderOrderDetailCommissionInfoPromotionInfoFinderInfo(
    BaseResponse
):
    """推广渠道来自视频号时的视频号信息.

    Attributes:
        finder_id: 视频号 id。
        nickname: 昵称。
        open_finder_id: 视频号的openfinderid。
    """

    finder_id: Optional[str] = Field(None, description="视频号 id")
    nickname: Optional[str] = Field(None, description="昵称")
    open_finder_id: Optional[str] = Field(
        None, alias="openfinderid", description="视频号的openfinderid"
    )


class GetOrderCommssionOrderOrderDetailCommissionInfoPromotionInfoMpInfo(BaseResponse):
    """推广渠道来自公众号的公众号信息.

    Attributes:
        app_id: 公众号的 appid。
        nickname: 昵称。
    """

    app_id: Optional[str] = Field(None, alias="appid", description="公众号的 appid")
    nickname: Optional[str] = Field(None, description="昵称")


class GetOrderCommssionOrderOrderDetailCommissionInfoPromotionInfoTalentInfo(
    BaseResponse
):
    """推广渠道来自带货内容推广时的带货助手信息.

    Attributes:
        talent_app_id: 带货助手的appid。协议字段为 talent_appid。
        nickname: 达人昵称。
        open_talent_id: 带货助手的opentalentid。
    """

    talent_app_id: Optional[str] = Field(
        None, alias="talent_appid", description="带货助手的appid"
    )
    nickname: Optional[str] = Field(None, description="达人昵称")
    open_talent_id: Optional[str] = Field(
        None, alias="opentalentid", description="带货助手的opentalentid"
    )


class GetOrderCommssionOrderOrderDetailCommissionInfoPromotionInfo(BaseResponse):
    """推客的佣金推广信息.

    Attributes:
        channel_type: 推客推广的类型 【0：无 3:私域商品推广 4:带货内容推广 6:自营内容推广】。
        finder_info: 推广渠道来自视频号时的视频号信息。
        mp_info: 推广渠道来自公众号的公众号信息。
        talent_info: 推广渠道来自带货内容推广时的带货助手信息。
        custom_token: 机构自定义关联参数【针对推客带货的商品卡分享直接成交场景】。
    """

    channel_type: Optional[int] = Field(
        None,
        description="推客推广的类型 【0：无 3:私域商品推广 4:带货内容推广 6:自营内容推广】",
    )
    finder_info: Optional[
        GetOrderCommssionOrderOrderDetailCommissionInfoPromotionInfoFinderInfo
    ] = Field(None, description="推广渠道来自视频号时的视频号信息")
    mp_info: Optional[
        GetOrderCommssionOrderOrderDetailCommissionInfoPromotionInfoMpInfo
    ] = Field(None, description="推广渠道来自公众号的公众号信息")
    talent_info: Optional[
        GetOrderCommssionOrderOrderDetailCommissionInfoPromotionInfoTalentInfo
    ] = Field(None, description="推广渠道来自带货内容推广时的带货助手信息")
    custom_token: Optional[str] = Field(
        None, description="机构自定义关联参数【针对推客带货的商品卡分享直接成交场景】"
    )


class GetOrderCommssionOrderOrderDetailCommissionInfoSubAgencyInfo(BaseResponse):
    """帮卖机构分佣的字段.

    Attributes:
        app_id: 机构appid。
        nickname: 帮卖机构昵称。
        ratio: 服务费率[0, 1000000]。
        amount: 服务费。
        profit_sharding_suc_time: 服务费结算时间。
        head_img_url: 头像。
    """

    app_id: Optional[str] = Field(None, alias="appid", description="机构appid")
    nickname: Optional[str] = Field(None, description="帮卖机构昵称")
    ratio: Optional[JSONNumber] = Field(None, description="服务费率[0, 1000000]")
    amount: Optional[JSONNumber] = Field(None, description="服务费")
    profit_sharding_suc_time: Optional[int] = Field(None, description="服务费结算时间")
    head_img_url: Optional[str] = Field(None, description="头像")


class GetOrderCommssionOrderOrderDetailCommissionInfoPromoterAgencyInfo(BaseResponse):
    """推客机构分佣的字段.

    Attributes:
        app_id: 机构appid。
        nickname: 帮卖机构昵称。
        ratio: 服务费率[0, 1000000]。
        amount: 服务费。
        profit_sharding_suc_time: 服务费结算时间。
        head_img_url: 头像。
    """

    app_id: Optional[str] = Field(None, alias="appid", description="机构appid")
    nickname: Optional[str] = Field(None, description="帮卖机构昵称")
    ratio: Optional[JSONNumber] = Field(None, description="服务费率[0, 1000000]")
    amount: Optional[JSONNumber] = Field(None, description="服务费")
    profit_sharding_suc_time: Optional[int] = Field(None, description="服务费结算时间")
    head_img_url: Optional[str] = Field(None, description="头像")


class GetOrderCommssionOrderOrderDetailCommissionInfoHeadAgencyInfo(BaseResponse):
    """供货机构分佣的字段.

    Attributes:
        app_id: 机构appid。
        nickname: 帮卖机构昵称。
        ratio: 服务费率[0, 1000000]。
        amount: 服务费。
        profit_sharding_suc_time: 服务费结算时间。
        head_img_url: 头像。
    """

    app_id: Optional[str] = Field(None, alias="appid", description="机构appid")
    nickname: Optional[str] = Field(None, description="帮卖机构昵称")
    ratio: Optional[JSONNumber] = Field(None, description="服务费率[0, 1000000]")
    amount: Optional[JSONNumber] = Field(None, description="服务费")
    profit_sharding_suc_time: Optional[int] = Field(None, description="服务费结算时间")
    head_img_url: Optional[str] = Field(None, description="头像")


class GetOrderCommssionOrderOrderDetailCommissionInfo(BaseResponse):
    """分佣信息.

    Attributes:
        finder_info: 视频号达人信息。
        service_ratio: 服务费率[0, 1000000]。
        service_amount: 实际结算服务费。
        profit_sharding_suc_time: 服务费结算时间。
        promotion_channel: 0-橱窗带货，1-推客带货。
        sharer_info: 推客分佣信息。
        talent_info: 新带货达人信息。
        promotion_info: 作为推客的时候，推广的一些参数。
        sub_agency_info: 帮卖机构分佣。
        promoter_agency_info: 推客机构分佣。
        head_agency_info: 供货机构分佣。
        platform_amount: 联盟技术服务费金额。
        platform_commission_status: 联盟技术服务费计算状态，枚举值请参考下文。
        service_total_amount: 服务费总额，包含技术服务费。
    """

    finder_info: Optional[GetOrderCommssionOrderOrderDetailCommissionInfoFinderInfo] = (
        Field(None, description="视频号达人信息")
    )
    service_ratio: Optional[JSONNumber] = Field(
        None, description="服务费率[0, 1000000]"
    )
    service_amount: Optional[JSONNumber] = Field(None, description="实际结算服务费")
    profit_sharding_suc_time: Optional[int] = Field(None, description="服务费结算时间")
    promotion_channel: Optional[JSONNumber] = Field(
        None, description="0-橱窗带货，1-推客带货"
    )
    sharer_info: Optional[GetOrderCommssionOrderOrderDetailCommissionInfoSharerInfo] = (
        Field(None, description="推客分佣信息")
    )
    talent_info: Optional[GetOrderCommssionOrderOrderDetailCommissionInfoTalentInfo] = (
        Field(None, description="新带货达人信息")
    )
    promotion_info: Optional[
        GetOrderCommssionOrderOrderDetailCommissionInfoPromotionInfo
    ] = Field(None, description="作为推客的时候，推广的一些参数")
    sub_agency_info: Optional[
        GetOrderCommssionOrderOrderDetailCommissionInfoSubAgencyInfo
    ] = Field(None, description="帮卖机构分佣")
    promoter_agency_info: Optional[
        GetOrderCommssionOrderOrderDetailCommissionInfoPromoterAgencyInfo
    ] = Field(None, description="推客机构分佣")
    head_agency_info: Optional[
        GetOrderCommssionOrderOrderDetailCommissionInfoHeadAgencyInfo
    ] = Field(None, description="供货机构分佣")
    platform_amount: Optional[JSONNumber] = Field(
        None, description="联盟技术服务费金额"
    )
    platform_commission_status: Optional[int] = Field(
        None, description="联盟技术服务费计算状态，枚举值请参考下文"
    )
    service_total_amount: Optional[int] = Field(
        None, description="服务费总额，包含技术服务费"
    )


class GetOrderCommssionOrderOrderDetailBuyerInfo(BaseResponse):
    """买家信息.

    Attributes:
        open_id: 购买者的openid。
        union_id: 购买者的unionid。
    """

    open_id: Optional[str] = Field(None, description="购买者的openid")
    union_id: Optional[str] = Field(None, description="购买者的unionid")


class GetOrderCommssionOrderOrderDetail(BaseResponse):
    """订单详情.

    Attributes:
        shop_info: 小店商家信息。
        product_info: 佣金单商品信息。
        order_info: 订单信息。
        commission_info: 分佣信息。
        buyer_info: 买家信息。
    """

    shop_info: Optional[GetOrderCommssionOrderOrderDetailShopInfo] = Field(
        None, description="小店商家信息"
    )
    product_info: Optional[GetOrderCommssionOrderOrderDetailProductInfo] = Field(
        None, description="佣金单商品信息"
    )
    order_info: Optional[GetOrderCommssionOrderOrderDetailOrderInfo] = Field(
        None, description="订单信息"
    )
    commission_info: Optional[GetOrderCommssionOrderOrderDetailCommissionInfo] = Field(
        None, description="分佣信息"
    )
    buyer_info: Optional[GetOrderCommssionOrderOrderDetailBuyerInfo] = Field(
        None, description="买家信息"
    )


class GetOrderCommssionOrder(BaseResponse):
    """佣金单结构的字段.

    Attributes:
        order_id: 订单号。
        sku_id: 商品skuid。
        create_time: 秒级时间戳。
        update_time: 秒级时间戳。
        status: 佣金单状态，枚举值详情请参考下文。
        order_detail: 订单详情。
    """

    order_id: Optional[str] = Field(None, description="订单号")
    sku_id: Optional[Union[int, str]] = Field(None, description="商品skuid")
    create_time: Optional[int] = Field(None, description="秒级时间戳")
    update_time: Optional[int] = Field(None, description="秒级时间戳")
    status: Optional[int] = Field(None, description="佣金单状态，枚举值详情请参考下文")
    order_detail: Optional[GetOrderCommssionOrderOrderDetail] = Field(
        None, description="订单详情"
    )


class GetOrderResponse(BaseResponse):
    """获取佣金单详情的响应数据.

    Attributes:
        commssion_order: 佣金单结构。
    """

    commssion_order: Optional[GetOrderCommssionOrder] = Field(
        None, description="佣金单结构"
    )


class GetOrderListList(BaseResponse):
    """结果条目.

    Attributes:
        order_id: 订单id。
        sku_id: SKU 标识。
    """

    order_id: Optional[str] = Field(None, description="订单id")
    sku_id: Optional[int] = Field(None, description="skuid")


class GetOrderListResponse(BaseResponse):
    """获取佣金单列表的响应数据.

    Attributes:
        list: 结果列表。
        next_key: 本次翻页的上下文，用于顺序翻页请求。
        has_more: 是否还有下一页。
    """

    list: Optional[Union[List[GetOrderListList], GetOrderListList]] = Field(
        None, description="结果列表"
    )
    next_key: Optional[str] = Field(
        None, description="本次翻页的上下文，用于顺序翻页请求"
    )
    has_more: Optional[bool] = Field(None, description="是否还有剩余商品")


class GetOrderRequest(BaseRequest):
    """获取佣金单详情的请求参数.

    Attributes:
        order_id: 订单号，可从获取佣金单列表接口获得。
        sku_id: 商品skuid，可从获取佣金单列表接口获得。
    """

    order_id: int = Field(description="订单号，可从获取佣金单列表接口获得。")
    sku_id: int = Field(description="商品skuid，可从获取佣金单列表接口获得。")


class GetOrderListRequest(BaseRequest):
    """获取佣金单列表的请求参数.

    Attributes:
        app_id: 佣金单所属小店appid。
        finder_id: 视频号finder_id。
        page_size: 单页佣金单数（不超过30）。
        next_key: 由上次请求返回，顺序翻页时需要传入, 会从上次返回的结果往后翻一页。
        create_time_range: 佣金单创建时间范围，填了佣金单更新时间范围则不填该时间，创建时间和更新时间必填一个。
        update_time_range: 佣金单更新时间范围，填了佣金单创建时间范围则不填该时间，创建时间和更新时间必填一个。
        order_id: 订单ID，填此参数后其他过滤参数无。
        open_finder_id: 视频号openfinderid。
        sharer_app_id: 用于查询推客，或者达人平台产生的订单数据。协议字段为 sharer_appid。
    """

    app_id: Optional[str] = Field(
        None, alias="appid", description="佣金单所属小店appid。"
    )
    finder_id: Optional[str] = Field(None, description="视频号finder_id。")
    page_size: int = Field(le=30, description="单页佣金单数（不超过30）。")
    next_key: Optional[str] = Field(
        None,
        description="由上次请求返回，顺序翻页时需要传入, 会从上次返回的结果往后翻一页。",
    )
    create_time_range: Optional[RequestObject[CreateTimeRangeFields]] = Field(
        None,
        description="佣金单创建时间范围，填了佣金单更新时间范围则不填该时间，创建时间和更新时间必填一个。",
    )
    update_time_range: Optional[RequestObject[UpdateTimeRangeFields]] = Field(
        None,
        description="佣金单更新时间范围，填了佣金单创建时间范围则不填该时间，创建时间和更新时间必填一个。",
    )
    order_id: Optional[str] = Field(
        None, description="订单ID，填此参数后其他过滤参数无。"
    )
    open_finder_id: Optional[str] = Field(
        None, alias="openfinderid", description="视频号openfinderid。"
    )
    sharer_app_id: Optional[str] = Field(
        None,
        alias="sharer_appid",
        description="用于查询推客，或者达人平台产生的订单数据。",
    )
