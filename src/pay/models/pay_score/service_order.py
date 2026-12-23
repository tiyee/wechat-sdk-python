"""微信支付分服务订单的数据模型."""

from typing import Optional

from pydantic import Field, field_validator

from ....core.models import (
    BaseRequest,
    BaseResponse,
    JSONValue,
    RequestFields,
    RequestObject,
)


class PostPaymentsFields(RequestFields, total=False):
    """后付费项目条目.

    Attributes:
        name: 名称。
        amount: 金额。
        description: 描述。
        count: 数量。
    """

    name: Optional[str]
    amount: Optional[int]
    description: Optional[str]
    count: Optional[int]


class PostDiscountsFields(RequestFields, total=False):
    """商户优惠条目.

    Attributes:
        name: 名称。
        description: 描述。
        count: 数量。
    """

    name: Optional[str]
    description: Optional[str]
    count: Optional[int]


class TimeRangeFields(RequestFields, total=False):
    """服务时间段的字段.

    Attributes:
        start_time: 服务开始时间。
        end_time: 服务结束时间。
        start_time_remark: 服务开始时间备注。
        end_time_remark: 服务结束时间备注。
    """

    start_time: Optional[str]
    end_time: Optional[str]
    start_time_remark: Optional[str]
    end_time_remark: Optional[str]


class LocationFields(RequestFields, total=False):
    """服务位置的字段.

    Attributes:
        start_location: 服务开始地点。
        end_location: 服务结束地点。
    """

    start_location: Optional[str]
    end_location: Optional[str]


class RiskFundFields(RequestFields, total=False):
    """服务风险金的字段.

    Attributes:
        name: 名称。
        amount: 金额。
        description: 描述。
    """

    name: Optional[str]
    amount: Optional[int]
    description: Optional[str]


class DeviceFields(RequestFields, total=False):
    """设备信息.

    Attributes:
        start_device_id: 服务开始的设备 ID。
        end_device_id: 服务结束的设备 ID。
        materiel_no: 物料编号。
    """

    start_device_id: Optional[str]
    end_device_id: Optional[str]
    materiel_no: Optional[str]


class CompletePostDiscountsFields(RequestFields, total=False):
    """商户优惠条目.

    Attributes:
        name: 名称。
        description: 描述。
        amount: 金额。
        count: 数量。
    """

    name: Optional[str]
    description: Optional[str]
    amount: Optional[int]
    count: Optional[int]


class CompleteLocationFields(RequestFields, total=False):
    """实际服务位置的字段.

    Attributes:
        end_location: 终点位置。
    """

    end_location: Optional[str]


class DetailFields(RequestFields, total=False):
    """内容信息详情.

    Attributes:
        paid_time: 收款成功时间。
    """

    paid_time: Optional[str]


class GetOrderParams(BaseRequest):
    """查询支付分订单的查询参数.

    Attributes:
        out_order_no: 商户服务订单号。
        service_id: 服务ID。
        app_id: 公众账号id。协议字段为 appid。
        query_id: 查单ID。
    """

    out_order_no: Optional[str] = Field(
        None, max_length=32, description="商户服务订单号"
    )
    service_id: str = Field(max_length=32, min_length=1, description="服务ID")
    app_id: str = Field(
        alias="appid", max_length=32, min_length=1, description="公众账号id"
    )
    query_id: Optional[str] = Field(None, max_length=512, description="查单ID")


class CreateOrderPostPayments(BaseResponse):
    """后付费项目条目.

    Attributes:
        name: 付费名称。
        amount: 付费金额，单位为分。
        description: 付费说明。
        count: 付费数量。
    """

    name: Optional[str] = Field(None, max_length=20, description="付费名称")
    amount: Optional[int] = Field(None, description="付费金额，单位为分")
    description: Optional[str] = Field(None, max_length=30, description="付费说明")
    count: Optional[int] = Field(None, description="付费数量")


class CreateOrderPostDiscounts(BaseResponse):
    """后付费商户优惠条目.

    Attributes:
        name: 优惠名称。
        description: 优惠说明。
        amount: 优惠金额。
        count: 优惠数量。
    """

    name: Optional[str] = Field(None, max_length=20, description="优惠名称")
    description: Optional[str] = Field(None, max_length=30, description="优惠说明")
    amount: Optional[int] = Field(None, description="优惠金额")
    count: Optional[int] = Field(None, description="优惠数量")


class CreateOrderRiskFund(BaseResponse):
    """服务风险金的字段.

    Attributes:
        name: 风险名称。
        amount: 风险金额，单位为分。
        description: 风险说明。
    """

    name: str = Field(max_length=30, description="风险名称")
    amount: int = Field(description="风险金额，单位为分")
    description: Optional[str] = Field(None, max_length=30, description="风险说明")


class CreateOrderTimeRange(BaseResponse):
    """服务时间段的字段.

    Attributes:
        start_time: 服务开始时间。
        end_time: 服务结束时间。
        start_time_remark: 服务开始时间备注。
        end_time_remark: 服务结束时间备注。
    """

    start_time: Optional[str] = Field(None, max_length=14, description="服务开始时间")
    end_time: Optional[str] = Field(None, max_length=14, description="服务结束时间")
    start_time_remark: Optional[str] = Field(
        None, max_length=20, description="服务开始时间备注"
    )
    end_time_remark: Optional[str] = Field(
        None, max_length=20, description="服务结束时间备注"
    )


class CreateOrderLocation(BaseResponse):
    """服务位置的字段.

    Attributes:
        start_location: 服务开始地点。
        end_location: 服务结束地点。
    """

    start_location: Optional[str] = Field(
        None, max_length=20, description="服务开始地点"
    )
    end_location: Optional[str] = Field(None, max_length=20, description="服务结束地点")


class CreateOrderResponse(BaseResponse):
    """创建支付分订单的响应数据.

    Attributes:
        app_id: 公众账号ID。协议字段为 appid。
        mch_id: 商户号。协议字段为 mchid。
        out_order_no: 商户服务订单号。
        service_id: 服务ID。
        service_introduction: 服务信息。
        state: 服务订单状态。
        state_description: 订单状态说明。
        post_payments: 后付费项目。
        post_discounts: 后付费商户优惠。
        risk_fund: 服务风险金。
        time_range: 服务时间段。
        location: 服务位置。
        attach: 商户数据包。
        notify_url: 商户回调地址。
        order_id: 微信支付服务订单号。
        package: 跳转微信侧小程序订单数据。
    """

    app_id: str = Field(alias="appid", max_length=32, description="公众账号ID")
    mch_id: str = Field(alias="mchid", max_length=32, description="商户号")
    out_order_no: str = Field(max_length=32, description="商户服务订单号")
    service_id: str = Field(max_length=32, description="服务ID")
    service_introduction: str = Field(max_length=20, description="服务信息")
    state: str = Field(max_length=32, description="服务订单状态")
    state_description: Optional[str] = Field(None, description="订单状态说明")
    post_payments: Optional[list[CreateOrderPostPayments]] = Field(
        None, description="后付费项目"
    )
    post_discounts: Optional[list[CreateOrderPostDiscounts]] = Field(
        None, max_length=30, description="后付费商户优惠"
    )
    risk_fund: Optional[CreateOrderRiskFund] = Field(None, description="服务风险金")
    time_range: Optional[CreateOrderTimeRange] = Field(None, description="服务时间段")
    location: Optional[CreateOrderLocation] = Field(None, description="服务位置")
    attach: Optional[str] = Field(None, max_length=256, description="商户数据包")
    notify_url: Optional[str] = Field(None, max_length=256, description="商户回调地址")
    order_id: str = Field(max_length=64, description="微信支付服务订单号")
    package: str = Field(max_length=300, description="跳转微信侧小程序订单数据")


class GetOrderCollectionDetailsPromotionDetailGoodsDetail(BaseResponse):
    """单品条目.

    Attributes:
        goods_id: 商品编码。
        quantity: 商品数量。
        unit_price: 商品价格。
        discount_amount: 商品优惠金额。
        goods_remark: 商品备注。
    """

    goods_id: str = Field(max_length=32, description="商品编码")
    quantity: Optional[int] = Field(None, description="商品数量")
    unit_price: Optional[int] = Field(None, ge=0, description="商品价格")
    discount_amount: Optional[int] = Field(None, ge=0, description="商品优惠金额")
    goods_remark: Optional[str] = Field(None, max_length=128, description="商品备注")


class GetOrderCollectionDetailsPromotionDetail(BaseResponse):
    """优惠功能条目.

    Attributes:
        coupon_id: 券ID。
        name: 优惠名称。
        scope: 优惠范围。
        type: 优惠类型。
        amount: 优惠券面额。
        stock_id: 活动ID。
        wechat_pay_contribute: 微信出资。协议字段为 wechatpay_contribute。
        merchant_contribute: 商户出资。
        other_contribute: 其他出资。
        currency: 优惠币种。
        goods_detail: 单品列表。
    """

    coupon_id: str = Field(max_length=32, description="券ID")
    name: Optional[str] = Field(None, max_length=64, description="优惠名称")
    scope: Optional[str] = Field(None, max_length=32, description="优惠范围")
    type: Optional[str] = Field(None, max_length=32, description="优惠类型")
    amount: int = Field(description="优惠券面额")
    stock_id: Optional[str] = Field(None, max_length=32, description="活动ID")
    wechat_pay_contribute: Optional[int] = Field(
        None, alias="wechatpay_contribute", description="微信出资"
    )
    merchant_contribute: Optional[int] = Field(None, description="商户出资")
    other_contribute: Optional[int] = Field(None, description="其他出资")
    currency: Optional[str] = Field(None, max_length=32, description="优惠币种")
    goods_detail: Optional[
        list[GetOrderCollectionDetailsPromotionDetailGoodsDetail]
    ] = Field(None, description="单品列表")


class GetOrderCollectionDetails(BaseResponse):
    """收款明细条目.

    Attributes:
        seq: 收款序号。
        amount: 单笔收款金额。
        paid_type: 收款成功渠道。
        paid_time: 收款成功时间。
        transaction_id: 微信支付交易单号。
        promotion_detail: 优惠功能。
    """

    seq: Optional[int] = Field(None, description="收款序号")
    amount: Optional[int] = Field(None, description="单笔收款金额")
    paid_type: Optional[str] = Field(None, max_length=32, description="收款成功渠道")
    paid_time: Optional[str] = Field(None, max_length=32, description="收款成功时间")
    transaction_id: Optional[str] = Field(
        None, max_length=64, description="微信支付交易单号"
    )
    promotion_detail: Optional[list[GetOrderCollectionDetailsPromotionDetail]] = Field(
        None, description="优惠功能"
    )


class GetOrderCollection(BaseResponse):
    """收款信息.

    Attributes:
        state: 收款状态。
        total_amount: 总收款金额，单位为分。
        paying_amount: 待收金额。
        paid_amount: 已收金额。
        details: 收款明细列表。
    """

    state: str = Field(max_length=32, description="收款状态")
    total_amount: Optional[int] = Field(None, description="总收款金额，单位为分")
    paying_amount: Optional[int] = Field(None, description="待收金额")
    paid_amount: Optional[int] = Field(None, description="已收金额")
    details: Optional[list[GetOrderCollectionDetails]] = Field(
        None, description="收款明细列表"
    )


class _OrderWithPostPayments(BaseResponse):
    """包含后付费项目的服务订单."""

    @field_validator("post_payments", mode="before", check_fields=False)
    @classmethod
    def normalize_post_payments(cls, value):
        """将后付费项目统一为列表.

        Args:
            value: 单个后付费项目或项目列表。

        Returns:
            标准化后的后付费项目列表。
        """
        # 微信字段表使用数组，部分成功应答示例直接给出一项。
        return [value] if isinstance(value, dict) else value


class GetOrderResponse(_OrderWithPostPayments):
    """查询支付分订单的响应数据.

    Attributes:
        out_order_no: 商户服务订单号。
        service_id: 服务ID。
        app_id: 公众账号ID。协议字段为 appid。
        mch_id: 商户号。协议字段为 mchid。
        service_introduction: 服务信息。
        state: 服务订单状态。
        state_description: 订单状态说明。
        post_payments: 后付费项目。
        post_discounts: 商户优惠。
        risk_fund: 服务风险金。
        total_amount: 总金额，单位为分。
        need_collection: 是否需要收款。
        collection: 收款信息。
        time_range: 服务时间。
        location: 服务位置。
        attach: 附加数据。
        notify_url: 商户回调地址。
        open_id: 服务商公众号下的用户标识。协议字段为 openid。
        order_id: 微信支付服务订单号。
    """

    out_order_no: str = Field(max_length=32, description="商户服务订单号")
    service_id: str = Field(max_length=32, description="服务ID")
    app_id: str = Field(alias="appid", max_length=32, description="公众账号ID")
    mch_id: str = Field(alias="mchid", max_length=32, description="商户号")
    service_introduction: str = Field(max_length=20, description="服务信息")
    state: str = Field(max_length=32, description="服务订单状态")
    state_description: Optional[str] = Field(
        None, max_length=32, description="订单状态说明"
    )
    post_payments: Optional[list[CreateOrderPostPayments]] = Field(
        None, description="后付费项目"
    )
    post_discounts: Optional[list[CreateOrderPostDiscounts]] = Field(
        None, max_length=30, description="商户优惠"
    )
    risk_fund: Optional[CreateOrderRiskFund] = Field(None, description="服务风险金")
    total_amount: Optional[int] = Field(None, description="总金额，单位为分")
    need_collection: Optional[bool] = Field(None, description="是否需要收款")
    collection: Optional[GetOrderCollection] = Field(None, description="收款信息")
    time_range: Optional[CreateOrderTimeRange] = Field(None, description="服务时间")
    location: Optional[CreateOrderLocation] = Field(None, description="服务位置")
    attach: Optional[str] = Field(None, max_length=256, description="附加数据")
    notify_url: str = Field(max_length=256, description="商户回调地址")
    open_id: Optional[str] = Field(
        None, alias="openid", max_length=128, description="服务商公众号下的用户标识"
    )
    order_id: Optional[str] = Field(
        None, max_length=64, description="微信支付服务订单号"
    )


class CancelResponse(BaseResponse):
    """取消支付分订单的响应数据.

    Attributes:
        app_id: 公众账号ID。协议字段为 appid。
        mch_id: 商户号。协议字段为 mchid。
        out_order_no: 商户订单号。
        service_id: 服务ID。
        order_id: 微信支付服务订单号。
    """

    app_id: str = Field(alias="appid", max_length=32, description="公众账号ID")
    mch_id: str = Field(alias="mchid", max_length=32, description="商户号")
    out_order_no: str = Field(max_length=32, description="商户订单号")
    service_id: str = Field(max_length=32, description="服务ID")
    order_id: str = Field(max_length=128, description="微信支付服务订单号")


class CompleteLocation(BaseResponse):
    """服务位置的字段.

    Attributes:
        end_location: 服务结束地点。
    """

    end_location: Optional[str] = Field(None, max_length=20, description="服务结束地点")


class CompleteResponse(BaseResponse):
    """完结支付分订单的响应数据.

    Attributes:
        app_id: 公众账号ID。协议字段为 appid。
        mch_id: 商户号。协议字段为 mchid。
        out_order_no: 商户服务订单号。
        service_id: 服务ID。
        service_introduction: 服务信息。
        state: 服务订单状态。
        state_description: 订单状态说明。
        total_amount: 商户收款总金额，单位为分。
        post_payments: 后付费项目。
        post_discounts: 后付费商户优惠。
        risk_fund: 服务风险金。
        time_range: 服务时间段。
        location: 服务位置。
        order_id: 微信支付服务订单号。
        need_collection: 是否需要收款。
    """

    app_id: str = Field(alias="appid", max_length=32, description="公众账号ID")
    mch_id: str = Field(alias="mchid", max_length=32, description="商户号")
    out_order_no: str = Field(max_length=32, description="商户服务订单号")
    service_id: str = Field(max_length=32, description="服务ID")
    service_introduction: str = Field(max_length=20, description="服务信息")
    state: str = Field(max_length=32, description="服务订单状态")
    state_description: Optional[str] = Field(None, description="订单状态说明")
    total_amount: int = Field(description="商户收款总金额，单位为分")
    post_payments: Optional[list[CreateOrderPostPayments]] = Field(
        None, description="后付费项目"
    )
    post_discounts: Optional[list[CreateOrderPostDiscounts]] = Field(
        None, max_length=30, description="后付费商户优惠"
    )
    risk_fund: Optional[CreateOrderRiskFund] = Field(None, description="服务风险金")
    time_range: Optional[CreateOrderTimeRange] = Field(None, description="服务时间段")
    location: Optional[CompleteLocation] = Field(None, description="服务位置")
    order_id: Optional[str] = Field(
        None, max_length=64, description="微信支付服务订单号"
    )
    need_collection: Optional[bool] = Field(None, description="是否需要收款")


class UpdateAmountPostPayments(BaseResponse):
    """后付费项目条目.

    Attributes:
        name: 付费名称。
        amount: 付费金额，单位为分。
        description: 付费说明。
        count: 付费数量。
    """

    name: str = Field(max_length=20, description="付费名称")
    amount: Optional[int] = Field(None, description="付费金额，单位为分")
    description: Optional[str] = Field(None, max_length=30, description="付费说明")
    count: Optional[int] = Field(None, description="付费数量")


class UpdateAmountCollectionDetailsPromotionDetail(BaseResponse):
    """优惠功能条目.

    Attributes:
        coupon_id: 券ID。
        name: 优惠名称。
        scope: 优惠范围。
        type: 优惠类型。
        amount: 优惠券面额。
        stock_id: 活动ID。
        wechat_pay_contribute: 微信出资。协议字段为 wechatpay_contribute。
        merchant_contribute: 商户出资。
        other_contribute: 其他出资。
        currency: 优惠币种。
        goods_detail: 单品列表。
        quantity: 商品数量。
        unit_price: 商品价格。
        discount_amount: 商品优惠金额。
        goods_remark: 商品备注。
    """

    coupon_id: str = Field(max_length=32, description="券ID")
    name: Optional[str] = Field(None, max_length=64, description="优惠名称")
    scope: Optional[str] = Field(None, max_length=32, description="优惠范围")
    type: Optional[str] = Field(None, max_length=32, description="优惠类型")
    amount: int = Field(description="优惠券面额")
    stock_id: Optional[str] = Field(None, max_length=32, description="活动ID")
    wechat_pay_contribute: Optional[int] = Field(
        None, alias="wechatpay_contribute", description="微信出资"
    )
    merchant_contribute: Optional[int] = Field(None, description="商户出资")
    other_contribute: Optional[int] = Field(None, description="其他出资")
    currency: Optional[str] = Field(None, max_length=32, description="优惠币种")
    goods_detail: Optional[list[dict[str, JSONValue]]] = Field(
        None, description="单品列表"
    )
    quantity: Optional[int] = Field(None, description="商品数量")
    unit_price: Optional[int] = Field(None, ge=0, description="商品价格")
    discount_amount: Optional[int] = Field(None, ge=0, description="商品优惠金额")
    goods_remark: Optional[str] = Field(None, max_length=128, description="商品备注")


class UpdateAmountCollectionDetails(BaseResponse):
    """收款明细条目.

    Attributes:
        seq: 收款序号。
        amount: 单笔收款金额。
        paid_type: 收款成功渠道。
        paid_time: 收款成功时间。
        transaction_id: 微信支付交易单号。
        promotion_detail: 优惠功能。
    """

    seq: Optional[int] = Field(None, description="收款序号")
    amount: Optional[int] = Field(None, description="单笔收款金额")
    paid_type: Optional[str] = Field(None, max_length=32, description="收款成功渠道")
    paid_time: Optional[str] = Field(None, max_length=32, description="收款成功时间")
    transaction_id: Optional[str] = Field(
        None, max_length=64, description="微信支付交易单号"
    )
    promotion_detail: Optional[list[UpdateAmountCollectionDetailsPromotionDetail]] = (
        Field(None, description="优惠功能")
    )


class UpdateAmountCollection(BaseResponse):
    """收款信息.

    Attributes:
        state: 收款状态。
        total_amount: 总收款金额，单位为分。
        paying_amount: 待收金额。
        paid_amount: 已收金额。
        details: 收款明细列表。
    """

    state: str = Field(max_length=32, description="收款状态")
    total_amount: Optional[int] = Field(None, description="总收款金额，单位为分")
    paying_amount: Optional[int] = Field(None, description="待收金额")
    paid_amount: Optional[int] = Field(None, description="已收金额")
    details: Optional[list[UpdateAmountCollectionDetails]] = Field(
        None, description="收款明细列表"
    )


class UpdateAmountResponse(_OrderWithPostPayments):
    """修改订单金额的响应数据.

    Attributes:
        out_order_no: 商户服务订单号。
        service_id: 服务ID。
        app_id: 公众账号ID。协议字段为 appid。
        mch_id: 商户号。协议字段为 mchid。
        service_introduction: 服务信息。
        state: 服务订单状态。
        state_description: 订单状态说明。
        post_payments: 后付费项目。
        post_discounts: 商户优惠。
        risk_fund: 服务风险金。
        total_amount: 总金额，单位为分。
        need_collection: 是否需要收款。
        collection: 收款信息。
        time_range: 服务时间。
        location: 服务位置。
        attach: 附加数据。
        notify_url: 商户回调地址。
        order_id: 微信支付服务订单号。
    """

    out_order_no: str = Field(max_length=32, description="商户服务订单号")
    service_id: str = Field(max_length=32, description="服务ID")
    app_id: str = Field(alias="appid", max_length=32, description="公众账号ID")
    mch_id: str = Field(alias="mchid", max_length=32, description="商户号")
    service_introduction: str = Field(max_length=20, description="服务信息")
    state: str = Field(max_length=32, description="服务订单状态")
    state_description: Optional[str] = Field(
        None, max_length=32, description="订单状态说明"
    )
    post_payments: list[UpdateAmountPostPayments] = Field(description="后付费项目")
    post_discounts: Optional[list[CreateOrderPostDiscounts]] = Field(
        None, max_length=30, description="商户优惠"
    )
    risk_fund: Optional[CreateOrderRiskFund] = Field(None, description="服务风险金")
    total_amount: Optional[int] = Field(None, description="总金额，单位为分")
    need_collection: Optional[bool] = Field(None, description="是否需要收款")
    collection: Optional[UpdateAmountCollection] = Field(None, description="收款信息")
    time_range: Optional[CreateOrderTimeRange] = Field(None, description="服务时间")
    location: Optional[CreateOrderLocation] = Field(None, description="服务位置")
    attach: Optional[str] = Field(None, max_length=256, description="附加数据")
    notify_url: Optional[str] = Field(None, max_length=256, description="商户回调地址")
    order_id: Optional[str] = Field(
        None, max_length=64, description="微信支付服务订单号"
    )


class SyncPostDiscounts(BaseResponse):
    """商户优惠条目.

    Attributes:
        name: 优惠名称。
        description: 优惠说明。
        amount: 优惠金额。
    """

    name: Optional[str] = Field(None, max_length=20, description="优惠名称")
    description: Optional[str] = Field(None, max_length=30, description="优惠说明")
    amount: Optional[int] = Field(None, description="优惠金额")


class SyncCollection(BaseResponse):
    """收款信息.

    Attributes:
        state: 收款状态。
        total_amount: 总收款金额，单位为分。
        paying_amount: 待收金额。
        paid_amount: 已收金额。
        details: 收款明细列表。
        amount: 单笔收款金额。
        paid_type: 收款成功渠道。
        paid_time: 收款成功时间。
        transaction_id: 微信支付交易单号。
    """

    state: str = Field(max_length=32, description="收款状态")
    total_amount: Optional[int] = Field(None, description="总收款金额，单位为分")
    paying_amount: Optional[int] = Field(None, description="待收金额")
    paid_amount: Optional[int] = Field(None, description="已收金额")
    details: Optional[list[dict[str, JSONValue]]] = Field(
        None, description="收款明细列表"
    )
    amount: Optional[int] = Field(None, description="单笔收款金额")
    paid_type: Optional[str] = Field(None, max_length=32, description="收款成功渠道")
    paid_time: Optional[str] = Field(None, max_length=32, description="收款成功时间")
    transaction_id: Optional[str] = Field(
        None, max_length=64, description="微信支付交易单号"
    )


class SyncResponse(_OrderWithPostPayments):
    """同步订单状态的响应数据.

    Attributes:
        out_order_no: 商户服务订单号。
        service_id: 服务ID。
        app_id: 服务商公众号ID。协议字段为 appid。
        mch_id: 服务商商户号。协议字段为 mchid。
        service_introduction: 服务信息。
        state: 服务订单状态。
        state_description: 订单状态说明。
        post_payments: 后付费项目。
        post_discounts: 商户优惠。
        risk_fund: 服务风险金。
        total_amount: 总金额，单位为分。
        need_collection: 是否需要收款。
        collection: 收款信息。
        time_range: 服务时间。
        location: 服务位置。
        attach: 附加数据。
        notify_url: 商户回调地址。
        open_id: 服务商公众号下的用户标识。协议字段为 openid。
        order_id: 微信支付服务订单号。
    """

    out_order_no: str = Field(max_length=32, description="商户服务订单号")
    service_id: str = Field(max_length=32, description="服务ID")
    app_id: str = Field(alias="appid", max_length=32, description="服务商公众号ID")
    mch_id: str = Field(alias="mchid", max_length=32, description="服务商商户号")
    service_introduction: str = Field(max_length=20, description="服务信息")
    state: str = Field(max_length=32, description="服务订单状态")
    state_description: Optional[str] = Field(
        None, max_length=32, description="订单状态说明"
    )
    post_payments: Optional[list[CreateOrderPostPayments]] = Field(
        None, description="后付费项目"
    )
    post_discounts: Optional[list[SyncPostDiscounts]] = Field(
        None, max_length=30, description="商户优惠"
    )
    risk_fund: Optional[CreateOrderRiskFund] = Field(None, description="服务风险金")
    total_amount: Optional[int] = Field(None, description="总金额，单位为分")
    need_collection: Optional[bool] = Field(None, description="是否需要收款")
    collection: Optional[SyncCollection] = Field(None, description="收款信息")
    time_range: Optional[CreateOrderTimeRange] = Field(None, description="服务时间")
    location: Optional[CreateOrderLocation] = Field(None, description="服务位置")
    attach: Optional[str] = Field(None, max_length=256, description="附加数据")
    notify_url: Optional[str] = Field(None, max_length=256, description="商户回调地址")
    open_id: str = Field(
        alias="openid", max_length=128, description="服务商公众号下的用户标识"
    )
    order_id: str = Field(max_length=64, description="微信支付服务订单号")


class CreateOrderRequest(BaseRequest):
    """创建支付分订单的请求参数.

    Attributes:
        out_order_no: 商户服务订单号。
        app_id: 调用账号的 AppID。协议字段为 appid。
        service_id: 服务ID。
        service_introduction: 服务信息。
        post_payments: 后付费项目。
        post_discounts: 商户优惠。
        time_range: 服务时间段。
        location: 服务位置。
        risk_fund: 服务风险金。
        attach: 商户数据包。
        notify_url: 商户回调地址。
        need_user_confirm: 是否需要用户确认。
        device: 设备信息。
    """

    out_order_no: str = Field(description="商户服务订单号。")
    app_id: str = Field(alias="appid", description="调用账号的 AppID")
    service_id: str = Field(description="服务ID。")
    service_introduction: str = Field(description="服务信息。")
    post_payments: Optional[list[RequestObject[PostPaymentsFields]]] = Field(
        None, description="后付费项目。"
    )
    post_discounts: Optional[list[RequestObject[PostDiscountsFields]]] = Field(
        None, description="商户优惠。"
    )
    time_range: RequestObject[TimeRangeFields] = Field(description="服务时间段。")
    location: Optional[RequestObject[LocationFields]] = Field(
        None, description="服务位置。"
    )
    risk_fund: RequestObject[RiskFundFields] = Field(description="服务风险金。")
    attach: Optional[str] = Field(None, description="商户数据包。")
    notify_url: str = Field(description="商户回调地址。")
    need_user_confirm: Optional[bool] = Field(None, description="是否需要用户确认。")
    device: Optional[RequestObject[DeviceFields]] = Field(
        None, description="设备信息。"
    )


class CancelRequest(BaseRequest):
    """取消支付分订单的请求参数.

    Attributes:
        app_id: 调用账号的 AppID。协议字段为 appid。
        service_id: 服务ID。
        reason: 撤销原因。
    """

    app_id: str = Field(alias="appid", description="调用账号的 AppID")
    service_id: Optional[str] = Field(None, description="服务ID。")
    reason: str = Field(description="撤销原因。")


class CompleteRequest(BaseRequest):
    """完结支付分订单的请求参数.

    Attributes:
        app_id: 调用账号的 AppID。协议字段为 appid。
        service_id: 服务ID。
        post_payments: 后付费项目。
        post_discounts: 商户优惠。
        total_amount: 总金额，单位为分。
        time_range: 实际服务时间段。
        location: 实际服务位置。
        profit_sharing: 微信支付服务分账标记。
        goods_tag: 订单优惠标记。
        device: 设备信息。
    """

    app_id: str = Field(alias="appid", description="调用账号的 AppID")
    service_id: str = Field(description="服务ID。")
    post_payments: list[RequestObject[PostPaymentsFields]] = Field(
        description="后付费项目。"
    )
    post_discounts: Optional[list[RequestObject[CompletePostDiscountsFields]]] = Field(
        None, description="商户优惠。"
    )
    total_amount: int = Field(description="总金额，单位为分。")
    time_range: Optional[RequestObject[TimeRangeFields]] = Field(
        None, description="实际服务时间段。"
    )
    location: Optional[RequestObject[CompleteLocationFields]] = Field(
        None, description="实际服务位置。"
    )
    profit_sharing: Optional[bool] = Field(None, description="微信支付服务分账标记。")
    goods_tag: Optional[str] = Field(None, description="订单优惠标记。")
    device: Optional[RequestObject[DeviceFields]] = Field(
        None, description="设备信息。"
    )


class UpdateAmountRequest(BaseRequest):
    """修改订单金额的请求参数.

    Attributes:
        app_id: 调用账号的 AppID。协议字段为 appid。
        service_id: 服务ID。
        post_payments: 后付费项目。
        post_discounts: 后付费商户优惠。
        total_amount: 总金额，单位为分。
        reason: 修改原因。
        device: 设备信息。
    """

    app_id: str = Field(alias="appid", description="调用账号的 AppID")
    service_id: str = Field(description="服务ID。")
    post_payments: list[RequestObject[PostPaymentsFields]] = Field(
        description="后付费项目。"
    )
    post_discounts: Optional[list[RequestObject[CompletePostDiscountsFields]]] = Field(
        None, description="后付费商户优惠。"
    )
    total_amount: int = Field(description="总金额，单位为分。")
    reason: str = Field(description="修改原因。")
    device: Optional[RequestObject[DeviceFields]] = Field(
        None, description="设备信息。"
    )


class SyncRequest(BaseRequest):
    """同步订单状态的请求参数.

    Attributes:
        app_id: 调用账号的 AppID。协议字段为 appid。
        service_id: 服务ID。
        type: 场景类型。
        detail: 内容信息详情。
    """

    app_id: str = Field(alias="appid", description="调用账号的 AppID")
    service_id: str = Field(description="服务ID。")
    type: str = Field(description="场景类型。")
    detail: RequestObject[DetailFields] = Field(description="内容信息详情。")
