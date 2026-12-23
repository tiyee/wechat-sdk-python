"""微信小店达人订单的数据模型."""

from typing import Optional

from pydantic import Field

from ....core.models import BaseRequest, BaseResponse, JSONNumber
from ....core.models import StatusResponse as StatusResponse


class GetOrderListOrderList(BaseResponse):
    """佣金单信息条目.

    Attributes:
        order_id: 订单id。
        sku_id: SKU 标识。
        special_id: 佣金单特殊标识【目前主要用于本地生活】。
    """

    order_id: Optional[str] = Field(None, description="订单id")
    sku_id: Optional[str] = Field(None, description="skuid")
    special_id: Optional[str] = Field(
        None, description="佣金单特殊标识【目前主要用于本地生活】"
    )


class GetOrderListResponse(BaseResponse):
    """获取佣金单列表的响应数据.

    Attributes:
        order_list: 佣金单信息。
        has_more: 是否还有下一页。
        next_key: 本次翻页的上下文，用于顺序翻页请求。
    """

    order_list: Optional[list[GetOrderListOrderList]] = Field(
        None, description="佣金单信息"
    )
    has_more: Optional[bool] = Field(None, description="是否还有剩余订单")
    next_key: Optional[str] = Field(
        None, description="本次翻页的上下文，用于顺序翻页请求"
    )


class GetOrderDetailBaseInfoBuyerInfo(BaseResponse):
    """下单用户的字段.

    Attributes:
        open_id: 下单用户的openid。
        union_id: 下单用户的unionid。
    """

    open_id: Optional[str] = Field(None, description="下单用户的openid")
    union_id: Optional[str] = Field(None, description="下单用户的unionid")


class GetOrderDetailBaseInfo(BaseResponse):
    """订单基础信息.

    Attributes:
        order_id: 订单id。
        spu_id: 商品spuid。
        sku_id: 商品skuid。
        special_id: 特殊id【针对本地生活】。
        order_status: 订单状态。
        actual_payment: 实际支付金额【单位：分】。
        order_create_time: 订单创建时间。
        order_update_time: 订单更新时间。
        buyer_info: 下单用户。
        order_pay_time: 订单支付时间。
        settle_payment: 订单的分佣基数【单位：分】。
    """

    order_id: Optional[str] = Field(None, description="订单id")
    spu_id: Optional[str] = Field(None, description="商品spuid")
    sku_id: Optional[str] = Field(None, description="商品skuid")
    special_id: Optional[str] = Field(None, description="特殊id【针对本地生活】")
    order_status: Optional[int] = Field(None, description="订单状态")
    actual_payment: Optional[str] = Field(None, description="实际支付金额【单位：分】")
    order_create_time: Optional[int] = Field(None, description="订单创建时间")
    order_update_time: Optional[int] = Field(None, description="订单更新时间")
    buyer_info: Optional[GetOrderDetailBaseInfoBuyerInfo] = Field(
        None, description="下单用户"
    )
    order_pay_time: Optional[int] = Field(None, description="订单支付时间")
    settle_payment: Optional[str] = Field(
        None, description="订单的分佣基数【单位：分】"
    )


class GetOrderDetailCommissionInfo(BaseResponse):
    """订单佣金信息.

    Attributes:
        state: 佣金单状态。
        ratio: 佣金比例。
        expect_settle_time: 预期结算时间。
        expect_settlement: 预期结算金额。
        actual_settle_time: 实际结算时间。
        actual_settlement: 实际结算金额。
    """

    state: Optional[JSONNumber] = Field(None, description="佣金单状态")
    ratio: Optional[str] = Field(None, description="佣金比例")
    expect_settle_time: Optional[int] = Field(None, description="预期结算时间")
    expect_settlement: Optional[str] = Field(None, description="预期结算金额")
    actual_settle_time: Optional[int] = Field(None, description="实际结算时间")
    actual_settlement: Optional[str] = Field(None, description="实际结算金额")


class GetOrderDetailChannelInfo(BaseResponse):
    """下单通道信息.

    Attributes:
        channel_type: 渠道类型【1: 视频号。
        channel_id: 渠道id。
        channel_name: 渠道名称。
    """

    channel_type: Optional[int] = Field(None, description="渠道类型【1: 视频号")
    channel_id: Optional[str] = Field(None, description="渠道id")
    channel_name: Optional[str] = Field(None, description="渠道名称")


class GetOrderDetailPromotionHeadSupplierInfo(BaseResponse):
    """内容推广推客机构信息.

    Attributes:
        id: 机构id。
        name: 机构名称。
        ratio: 佣金单比例。
        fee: 佣金。
    """

    id: Optional[str] = Field(None, description="机构id")
    name: Optional[str] = Field(None, description="机构名称")
    ratio: Optional[str] = Field(None, description="佣金单比例")
    fee: Optional[str] = Field(None, description="佣金")


class GetOrderDetailProductInfo(BaseResponse):
    """商品信息.

    Attributes:
        title: 商品的标题。
        thumb_img: 商品的头图。
    """

    title: Optional[str] = Field(None, description="商品的标题")
    thumb_img: Optional[str] = Field(None, description="商品的头图")


class GetOrderDetailResponse(BaseResponse):
    """获取佣金单详情的响应数据.

    Attributes:
        base_info: 订单基础信息。
        commission_info: 订单佣金信息。
        channel_info: 下单通道信息。
        promotion_head_supplier_info: 内容推广推客机构信息。
        product_info: 商品信息。
    """

    base_info: Optional[GetOrderDetailBaseInfo] = Field(
        None, description="订单基础信息"
    )
    commission_info: Optional[GetOrderDetailCommissionInfo] = Field(
        None, description="订单佣金信息"
    )
    channel_info: Optional[GetOrderDetailChannelInfo] = Field(
        None, description="下单通道信息"
    )
    promotion_head_supplier_info: Optional[GetOrderDetailPromotionHeadSupplierInfo] = (
        Field(None, description="内容推广推客机构信息")
    )
    product_info: Optional[GetOrderDetailProductInfo] = Field(
        None, description="商品信息"
    )


class GetOrderListRequest(BaseRequest):
    """获取佣金单列表的请求参数.

    Attributes:
        create_time_gt: 佣金单创建时间范围之开始时间【和更新时间范围二选一】。
        create_time_lt: 佣金单创建时间范围之结束时间【和更新时间范围二选一】。
        order_id: 订单 ID 过滤。
        spu_id: 商品 id 过滤。
        update_time_gt: 佣金单更新时间范围之开始时间【和创建时间范围二选一】。
        update_time_lt: 佣金单更新时间范围之结束时间【和创建时间范围二选一】。
        page_size: 单页佣金单数（不超过10）。
        next_key: 由上次请求返回，顺序翻页时需要传入, 会从上次返回的结果往后翻一页。
    """

    create_time_gt: Optional[int] = Field(
        None, description="佣金单创建时间范围之开始时间【和更新时间范围二选一】。"
    )
    create_time_lt: Optional[int] = Field(
        None, description="佣金单创建时间范围之结束时间【和更新时间范围二选一】。"
    )
    order_id: Optional[str] = Field(None, description="订单 ID 过滤。")
    spu_id: Optional[str] = Field(None, description="商品 id 过滤。")
    update_time_gt: Optional[int] = Field(
        None, description="佣金单更新时间范围之开始时间【和创建时间范围二选一】。"
    )
    update_time_lt: Optional[int] = Field(
        None, description="佣金单更新时间范围之结束时间【和创建时间范围二选一】。"
    )
    page_size: int = Field(le=10, description="单页佣金单数（不超过10）。")
    next_key: Optional[str] = Field(
        None,
        description="由上次请求返回，顺序翻页时需要传入, 会从上次返回的结果往后翻一页。",
    )


class GetOrderDetailRequest(BaseRequest):
    """获取佣金单详情的请求参数.

    Attributes:
        order_id: 订单号，可从获取佣金单列表接口获得。
        sku_id: 商品skuid，可从获取佣金单列表接口获得。
        special_id: 订单额外参数【在订单列表里面返回的参数回传】。
    """

    order_id: str = Field(description="订单号，可从获取佣金单列表接口获得。")
    sku_id: str = Field(description="商品skuid，可从获取佣金单列表接口获得。")
    special_id: Optional[str] = Field(
        None, description="订单额外参数【在订单列表里面返回的参数回传】。"
    )
