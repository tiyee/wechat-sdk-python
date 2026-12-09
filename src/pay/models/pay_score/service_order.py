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
    name: Optional[str]
    amount: Optional[int]
    description: Optional[str]
    count: Optional[int]


class PostDiscountsFields(RequestFields, total=False):
    name: Optional[str]
    description: Optional[str]
    count: Optional[int]


class TimeRangeFields(RequestFields, total=False):
    start_time: Optional[str]
    end_time: Optional[str]
    start_time_remark: Optional[str]
    end_time_remark: Optional[str]


class LocationFields(RequestFields, total=False):
    start_location: Optional[str]
    end_location: Optional[str]


class RiskFundFields(RequestFields, total=False):
    name: Optional[str]
    amount: Optional[int]
    description: Optional[str]


class DeviceFields(RequestFields, total=False):
    start_device_id: Optional[str]
    end_device_id: Optional[str]
    materiel_no: Optional[str]


class CompletePostDiscountsFields(RequestFields, total=False):
    name: Optional[str]
    description: Optional[str]
    amount: Optional[int]
    count: Optional[int]


class CompleteLocationFields(RequestFields, total=False):
    end_location: Optional[str]


class DetailFields(RequestFields, total=False):
    paid_time: Optional[str]


class GetOrderParams(BaseRequest):
    out_order_no: Optional[str] = Field(
        None, max_length=32, description="商户服务订单号"
    )
    service_id: str = Field(max_length=32, min_length=1, description="服务ID")
    app_id: str = Field(
        alias="appid", max_length=32, min_length=1, description="公众账号id"
    )
    query_id: Optional[str] = Field(None, max_length=512, description="查单ID")


class CreateOrderPostPayments(BaseResponse):
    name: Optional[str] = Field(None, max_length=20, description="付费名称")
    amount: Optional[int] = Field(None, description="付费金额，单位为分")
    description: Optional[str] = Field(None, max_length=30, description="付费说明")
    count: Optional[int] = Field(None, description="付费数量")


class CreateOrderPostDiscounts(BaseResponse):
    name: Optional[str] = Field(None, max_length=20, description="优惠名称")
    description: Optional[str] = Field(None, max_length=30, description="优惠说明")
    amount: Optional[int] = Field(None, description="优惠金额")
    count: Optional[int] = Field(None, description="优惠数量")


class CreateOrderRiskFund(BaseResponse):
    name: str = Field(max_length=30, description="风险名称")
    amount: int = Field(description="风险金额，单位为分")
    description: Optional[str] = Field(None, max_length=30, description="风险说明")


class CreateOrderTimeRange(BaseResponse):
    start_time: Optional[str] = Field(None, max_length=14, description="服务开始时间")
    end_time: Optional[str] = Field(None, max_length=14, description="服务结束时间")
    start_time_remark: Optional[str] = Field(
        None, max_length=20, description="服务开始时间备注"
    )
    end_time_remark: Optional[str] = Field(
        None, max_length=20, description="服务结束时间备注"
    )


class CreateOrderLocation(BaseResponse):
    start_location: Optional[str] = Field(
        None, max_length=20, description="服务开始地点"
    )
    end_location: Optional[str] = Field(None, max_length=20, description="服务结束地点")


class CreateOrderResponse(BaseResponse):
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
    goods_id: str = Field(max_length=32, description="商品编码")
    quantity: Optional[int] = Field(None, description="商品数量")
    unit_price: Optional[int] = Field(None, ge=0, description="商品价格")
    discount_amount: Optional[int] = Field(None, ge=0, description="商品优惠金额")
    goods_remark: Optional[str] = Field(None, max_length=128, description="商品备注")


class GetOrderCollectionDetailsPromotionDetail(BaseResponse):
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
    state: str = Field(max_length=32, description="收款状态")
    total_amount: Optional[int] = Field(None, description="总收款金额，单位为分")
    paying_amount: Optional[int] = Field(None, description="待收金额")
    paid_amount: Optional[int] = Field(None, description="已收金额")
    details: Optional[list[GetOrderCollectionDetails]] = Field(
        None, description="收款明细列表"
    )


class _OrderWithPostPayments(BaseResponse):
    @field_validator("post_payments", mode="before", check_fields=False)
    @classmethod
    def normalize_post_payments(cls, value):
        # 微信字段表使用数组，部分成功应答示例直接给出一项。
        return [value] if isinstance(value, dict) else value


class GetOrderResponse(_OrderWithPostPayments):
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
    app_id: str = Field(alias="appid", max_length=32, description="公众账号ID")
    mch_id: str = Field(alias="mchid", max_length=32, description="商户号")
    out_order_no: str = Field(max_length=32, description="商户订单号")
    service_id: str = Field(max_length=32, description="服务ID")
    order_id: str = Field(max_length=128, description="微信支付服务订单号")


class CompleteLocation(BaseResponse):
    end_location: Optional[str] = Field(None, max_length=20, description="服务结束地点")


class CompleteResponse(BaseResponse):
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
    name: str = Field(max_length=20, description="付费名称")
    amount: Optional[int] = Field(None, description="付费金额，单位为分")
    description: Optional[str] = Field(None, max_length=30, description="付费说明")
    count: Optional[int] = Field(None, description="付费数量")


class UpdateAmountCollectionDetailsPromotionDetail(BaseResponse):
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
    state: str = Field(max_length=32, description="收款状态")
    total_amount: Optional[int] = Field(None, description="总收款金额，单位为分")
    paying_amount: Optional[int] = Field(None, description="待收金额")
    paid_amount: Optional[int] = Field(None, description="已收金额")
    details: Optional[list[UpdateAmountCollectionDetails]] = Field(
        None, description="收款明细列表"
    )


class UpdateAmountResponse(_OrderWithPostPayments):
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
    name: Optional[str] = Field(None, max_length=20, description="优惠名称")
    description: Optional[str] = Field(None, max_length=30, description="优惠说明")
    amount: Optional[int] = Field(None, description="优惠金额")


class SyncCollection(BaseResponse):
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
    app_id: str = Field(alias="appid", description="调用账号的 AppID")
    service_id: Optional[str] = Field(None, description="服务ID。")
    reason: str = Field(description="撤销原因。")


class CompleteRequest(BaseRequest):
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
    app_id: str = Field(alias="appid", description="调用账号的 AppID")
    service_id: str = Field(description="服务ID。")
    type: str = Field(description="场景类型。")
    detail: RequestObject[DetailFields] = Field(description="内容信息详情。")
