from typing import Annotated, Optional, Union

from pydantic import Field

from ....core.models import (
    BaseRequest,
    BaseResponse,
    JSONNumber,
    JSONValue,
    RequestFields,
    RequestObject,
    text_width,
)
from ....core.models import StatusResponse as StatusResponse


class PromoteInfoFields(RequestFields, total=False):
    promote_type: Optional[JSONNumber]


class DiscountConditionFields(RequestFields, total=False):
    product_cnt: Optional[JSONNumber]
    product_price: Optional[JSONNumber]
    product_ids: Optional[list[JSONValue]]


class DiscountInfoFields(RequestFields, total=False):
    discount_condition: Optional[DiscountConditionFields]
    discount_num: Optional[JSONNumber]
    discount_fee: Optional[JSONNumber]


class ReceiveInfoFields(RequestFields, total=False):
    start_time: Optional[JSONNumber]
    end_time: Optional[JSONNumber]
    limit_num_one_person: Optional[JSONNumber]
    total_num: Optional[JSONNumber]


class ValidInfoFields(RequestFields, total=False):
    valid_type: Optional[JSONNumber]
    valid_day_num: Optional[JSONNumber]
    start_time: Optional[JSONNumber]
    end_time: Optional[JSONNumber]


class ExtInfoFields(RequestFields, total=False):
    jump_product_id: Optional[JSONNumber]
    notes: Optional[str]


class AutoValidInfoFields(RequestFields, total=False):
    auto_valid_type: Optional[JSONNumber]


class UpdateCouponExtInfoFields(RequestFields, total=False):
    jump_product_id: Optional[str]
    notes: Optional[str]


class CreateCouponData(BaseResponse):
    coupon_id: Optional[str] = Field(None, description="优惠券 ID")


class CreateCouponResponse(BaseResponse):
    data: Optional[CreateCouponData] = Field(None, description="返回数据")


class GetCouponCouponCouponInfoPromoteInfo(BaseResponse):
    promote_type: Optional[int] = Field(
        None, description="推广类型。1=小店内推广，9=会员券，10=会员开卡礼券"
    )


class GetCouponCouponCouponInfoDiscountInfoDiscountCondition(BaseResponse):
    product_cnt: Optional[JSONNumber] = Field(None, description="件数门槛")
    product_price: Optional[int] = Field(None, description="价格门槛，单位为分")
    product_ids: Optional[list[JSONValue]] = Field(None, description="指定商品 id 列表")


class GetCouponCouponCouponInfoDiscountInfo(BaseResponse):
    discount_condition: Optional[
        GetCouponCouponCouponInfoDiscountInfoDiscountCondition
    ] = Field(None, description="优惠门槛")
    discount_num: Optional[int] = Field(None, description="折扣数，5000=5折")
    discount_fee: Optional[int] = Field(None, description="减免金额，单位为分")


class GetCouponCouponCouponInfoReceiveInfo(BaseResponse):
    start_time: Optional[int] = Field(None, description="领用开始时间（秒级时间戳）")
    end_time: Optional[int] = Field(None, description="领用结束时间（秒级时间戳）")
    limit_num_one_person: Optional[int] = Field(None, description="单人限领张数")
    total_num: Optional[int] = Field(None, description="领用总数")


class GetCouponCouponCouponInfoValidInfo(BaseResponse):
    valid_type: Optional[int] = Field(
        None, description="有效期类型。1=指定时间范围，2=生效天数"
    )
    valid_day_num: Optional[int] = Field(
        None, description="有效天数，valid_type=2 时有意义"
    )
    start_time: Optional[Union[str, int]] = Field(
        None, description="有效期开始时间，valid_type=1 时有意义"
    )
    end_time: Optional[Union[str, int]] = Field(
        None, description="有效期结束时间，valid_type=1 时有意义"
    )


class GetCouponCouponCouponInfoExtInfo(BaseResponse):
    jump_product_id: Optional[str] = Field(None, description="领取后跳转的商品 id")
    notes: Optional[str] = Field(None, description="备注信息")
    valid_time: Optional[int] = Field(None, description="优惠券有效时间（秒级时间戳）")
    invalid_time: Optional[int] = Field(
        None, description="优惠券失效时间（秒级时间戳）"
    )


class GetCouponCouponCouponInfo(BaseResponse):
    name: Optional[str] = Field(None, description="优惠券名称")
    promote_info: Optional[GetCouponCouponCouponInfoPromoteInfo] = Field(
        None, description="推广信息"
    )
    discount_info: Optional[GetCouponCouponCouponInfoDiscountInfo] = Field(
        None, description="优惠信息"
    )
    receive_info: Optional[GetCouponCouponCouponInfoReceiveInfo] = Field(
        None, description="领取信息"
    )
    valid_info: Optional[GetCouponCouponCouponInfoValidInfo] = Field(
        None, description="有效期信息"
    )
    ext_info: Optional[GetCouponCouponCouponInfoExtInfo] = Field(
        None, description="扩展信息"
    )


class GetCouponCouponStockInfo(BaseResponse):
    issued_num: Optional[int] = Field(None, description="优惠券剩余量")
    receive_num: Optional[int] = Field(None, description="优惠券领用量")
    used_num: Optional[int] = Field(None, description="优惠券已用量")


class GetCouponCoupon(BaseResponse):
    coupon_id: Optional[str] = Field(None, description="优惠券 ID")
    type: Optional[int] = Field(None, description="优惠券类型")
    status: Optional[int] = Field(None, description="优惠券状态")
    create_time: Optional[int] = Field(None, description="优惠券创建时间（秒级时间戳）")
    update_time: Optional[int] = Field(None, description="优惠券更新时间（秒级时间戳）")
    coupon_info: Optional[GetCouponCouponCouponInfo] = Field(
        None, description="优惠券内容信息"
    )
    stock_info: Optional[GetCouponCouponStockInfo] = Field(None, description="库存信息")


class GetCouponResponse(BaseResponse):
    coupon: Optional[GetCouponCoupon] = Field(None, description="优惠券信息")


class GetCouponListCoupons(BaseResponse):
    coupon_id: Optional[Union[int, str]] = Field(None, description="优惠券 ID")


class GetCouponListResponse(BaseResponse):
    coupons: Optional[list[GetCouponListCoupons]] = Field(
        None, description="优惠券列表"
    )
    total_num: Optional[int] = Field(None, description="优惠券总数")
    page_ctx: Optional[str] = Field(None, description="翻页上下文")


class GetUserCouponUserCouponExtInfo(BaseResponse):
    use_time: Optional[int] = Field(None, description="优惠券核销时间（秒级时间戳）")


class GetUserCouponUserCoupon(BaseResponse):
    user_coupon_id: Optional[str] = Field(None, description="用户优惠券 ID")
    coupon_id: Optional[str] = Field(None, description="优惠券 ID")
    status: Optional[int] = Field(None, description="优惠券状态")
    create_time: Optional[int] = Field(None, description="优惠券派发时间（秒级时间戳）")
    update_time: Optional[int] = Field(None, description="优惠券更新时间（秒级时间戳）")
    start_time: Optional[int] = Field(None, description="优惠券生效时间（秒级时间戳）")
    end_time: Optional[int] = Field(None, description="优惠券失效时间（秒级时间戳）")
    order_id: Optional[str] = Field(None, description="优惠券使用的订单 ID")
    ext_info: Optional[GetUserCouponUserCouponExtInfo] = Field(
        None, description="扩展信息"
    )


class GetUserCouponResponse(BaseResponse):
    open_id: Optional[str] = Field(None, alias="openid", description="用户 openid")
    union_id: Optional[str] = Field(
        None,
        alias="unionid",
        description="用户 unionid，小店接入 open 平台后生成的用户券会返回",
    )
    user_coupon: Optional[GetUserCouponUserCoupon] = Field(
        None, description="用户优惠券详情"
    )


class GetUserCouponListUserCouponList(BaseResponse):
    user_coupon_id: Optional[Union[int, str]] = Field(None, description="用户优惠券 ID")
    coupon_id: Optional[Union[int, str]] = Field(None, description="优惠券 ID")


class GetUserCouponListResponse(BaseResponse):
    user_coupon_list: Optional[list[GetUserCouponListUserCouponList]] = Field(
        None, description="优惠券列表"
    )
    page_ctx: Optional[str] = Field(None, description="翻页上下文")


class UpdateCouponResponse(BaseResponse):
    data: Optional[CreateCouponData] = Field(None, description="返回数据")


class CreateCouponRequest(BaseRequest):
    type: int = Field(description="优惠券类型。")
    name: Annotated[str, text_width(0, 20)] = Field(
        description="优惠券名称，最长 10 个中文字符。"
    )
    promote_info: RequestObject[PromoteInfoFields] = Field(description="推广信息。")
    discount_info: Optional[RequestObject[DiscountInfoFields]] = Field(
        None, description="优惠信息。"
    )
    receive_info: RequestObject[ReceiveInfoFields] = Field(description="领取信息。")
    valid_info: Optional[RequestObject[ValidInfoFields]] = Field(
        None, description="有效期信息。"
    )
    ext_info: Optional[RequestObject[ExtInfoFields]] = Field(
        None, description="扩展信息。"
    )
    auto_valid_info: Optional[RequestObject[AutoValidInfoFields]] = Field(
        None, description="自动生效信息。"
    )


class GetCouponRequest(BaseRequest):
    coupon_id: str = Field(description="优惠券 ID。")


class GetCouponListRequest(BaseRequest):
    status: int = Field(description="优惠券状态。")
    page: int = Field(ge=1, description="页码（最小填 1）。")
    page_size: int = Field(le=200, description="每页数量（不超过 200）。")
    page_ctx: Optional[str] = Field(
        None, description="翻页上下文，第一次请求填空，后续请求填上次返回值。"
    )


class GetUserCouponRequest(BaseRequest):
    user_coupon_id: str = Field(description="用户优惠券 ID。")
    open_id: str = Field(alias="openid", description="用户 openid。")


class GetUserCouponListRequest(BaseRequest):
    open_id: str = Field(alias="openid", description="用户 openid。")
    status: Optional[int] = Field(None, description="优惠券状态，不填时获取所有状态。")
    page: int = Field(description="页码。")
    page_size: int = Field(description="每页数量。")
    page_ctx: Optional[str] = Field(
        None, description="翻页上下文，第一次请求填空，后续请求填上次返回值。"
    )


class UpdateCouponRequest(BaseRequest):
    coupon_id: str = Field(description="优惠券 ID。")
    type: int = Field(description="优惠券类型。")
    name: Annotated[str, text_width(0, 20)] = Field(
        description="优惠券名称，最长 10 个中文字符。"
    )
    promote_info: RequestObject[PromoteInfoFields] = Field(description="推广信息。")
    discount_info: Optional[RequestObject[DiscountInfoFields]] = Field(
        None, description="优惠信息。"
    )
    receive_info: RequestObject[ReceiveInfoFields] = Field(description="领取信息。")
    valid_info: RequestObject[ValidInfoFields] = Field(description="有效期信息。")
    ext_info: Optional[RequestObject[UpdateCouponExtInfoFields]] = Field(
        None, description="扩展信息。"
    )


class UpdateCouponStatusRequest(BaseRequest):
    coupon_id: str = Field(description="优惠券 ID。")
    status: int = Field(description="目标状态。2=生效，4=作废，5=删除。")
