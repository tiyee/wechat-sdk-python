"""微信小店分享员优惠券的数据模型."""

from typing import List, Optional

from pydantic import Field

from .....core.models import (
    BaseRequest,
    BaseResponse,
    JSONNumber,
    JSONValue,
)
from .....core.models import StatusResponse as StatusResponse


class GetPromoteCooperativeCouponListCoupons(BaseResponse):
    """券信息条目.

    Attributes:
        coupon_id: 券的 id。
        from_head_supplier_app_id: 券的来源机构。协议字段为 from_head_supplier_appid。
    """

    coupon_id: Optional[str] = Field(None, description="券的 id")
    from_head_supplier_app_id: Optional[str] = Field(
        None, alias="from_head_supplier_appid", description="券的来源机构"
    )


class GetPromoteCooperativeCouponListResponse(BaseResponse):
    """获取定向券ID列表的响应数据.

    Attributes:
        next_key: 分页参数，第一页为空，后面请求返回上一次请求返回的 next_key。
        coupons: 券信息，推客的绑定参数列表。
        has_more: 是否还有更多，如果返回为true，表示。
    """

    next_key: Optional[str] = Field(
        None, description="分页参数，第一页为空，后面请求返回上一次请求返回的 next_key"
    )
    coupons: Optional[list[GetPromoteCooperativeCouponListCoupons]] = Field(
        None, description="券信息，推客的绑定参数列表"
    )
    has_more: Optional[bool] = Field(
        None, description="是否还有更多，如果返回为true，表示"
    )


class GetPromoteCouponDetailCouponCouponInfoDiscountInfoDiscountCondition(BaseResponse):
    """折扣条件的字段.

    Attributes:
        product_cnt: 优惠券使用条件, 满 x 件商品可用。
        product_price: 优惠券使用条件, 价格满 x 可用，单位分。
        product_ids: 优惠券使用条件, 指定商品 id 可用。
    """

    product_cnt: Optional[JSONNumber] = Field(
        None, description="优惠券使用条件, 满 x 件商品可用"
    )
    product_price: Optional[int] = Field(
        None, description="优惠券使用条件, 价格满 x 可用，单位分"
    )
    product_ids: Optional[list[JSONValue]] = Field(
        None, description="优惠券使用条件, 指定商品 id 可用"
    )


class GetPromoteCouponDetailCouponCouponInfoDiscountInfo(BaseResponse):
    """折扣信息.

    Attributes:
        discount_condition: 折扣条件。
        discount_num: 优惠券折扣数 * 1000, 例如 5.1折-> 5100。
        discount_fee: 优惠券减少金额, 单位分, 例如0.5元-> 50。
        is_can_up: 是否可膨胀。
        can_up_times: 膨胀最大倍数。
        discount_limit: 最大优惠金额【单位分】。
    """

    discount_condition: Optional[
        GetPromoteCouponDetailCouponCouponInfoDiscountInfoDiscountCondition
    ] = Field(None, description="折扣条件")
    discount_num: Optional[int] = Field(
        None, description="优惠券折扣数 * 1000, 例如 5.1折-> 5100"
    )
    discount_fee: Optional[int] = Field(
        None, description="优惠券减少金额, 单位分, 例如0.5元-> 50"
    )
    is_can_up: Optional[bool] = Field(None, description="是否可膨胀")
    can_up_times: Optional[JSONNumber] = Field(None, description="膨胀最大倍数")
    discount_limit: Optional[int] = Field(None, description="最大优惠金额【单位分】")


class GetPromoteCouponDetailCouponCouponInfoReceiveInfo(BaseResponse):
    """领用信息.

    Attributes:
        start_time: 优惠券领用开始时间。
        end_time: 优惠券领用结束时间。
        limit_num_one_person: 单人限领张数。
        total_num: 优惠券领用总数。
    """

    start_time: Optional[int] = Field(None, description="优惠券领用开始时间")
    end_time: Optional[int] = Field(None, description="优惠券领用结束时间")
    limit_num_one_person: Optional[int] = Field(None, description="单人限领张数")
    total_num: Optional[int] = Field(None, description="优惠券领用总数")


class GetPromoteCouponDetailCouponCouponInfoValidInfo(BaseResponse):
    """有效信息.

    Attributes:
        valid_type: 优惠券有效期类型，枚举值详情请参考下文。
        valid_day_num: 优惠券有效天数，valid_type=2时才有意义。
        start_time: 优惠券有效期开始时间，valid_type=1时才有意义。
        end_time: 优惠券有效期结束时间，valid_type=1时才有意义。
    """

    valid_type: Optional[int] = Field(
        None, description="优惠券有效期类型，枚举值详情请参考下文"
    )
    valid_day_num: Optional[int] = Field(
        None, description="优惠券有效天数，valid_type=2时才有意义"
    )
    start_time: Optional[int] = Field(
        None, description="优惠券有效期开始时间，valid_type=1时才有意义"
    )
    end_time: Optional[int] = Field(
        None, description="优惠券有效期结束时间，valid_type=1时才有意义"
    )


class GetPromoteCouponDetailCouponCouponInfoExtInfo(BaseResponse):
    """额外信息.

    Attributes:
        valid_time: 优惠券失效时间。
        invalid_time: 优惠券有效时间。
    """

    valid_time: Optional[int] = Field(None, description="优惠券失效时间")
    invalid_time: Optional[int] = Field(None, description="优惠券有效时间")


class GetPromoteCouponDetailCouponCouponInfo(BaseResponse):
    """优惠券信息.

    Attributes:
        name: 优惠券名称。
        discount_info: 折扣信息。
        receive_info: 领用信息。
        valid_info: 有效信息。
        ext_info: 额外信息。
    """

    name: Optional[str] = Field(None, description="优惠券名称")
    discount_info: Optional[GetPromoteCouponDetailCouponCouponInfoDiscountInfo] = Field(
        None, description="折扣信息"
    )
    receive_info: Optional[GetPromoteCouponDetailCouponCouponInfoReceiveInfo] = Field(
        None, description="领用信息"
    )
    valid_info: Optional[GetPromoteCouponDetailCouponCouponInfoValidInfo] = Field(
        None, description="有效信息"
    )
    ext_info: Optional[GetPromoteCouponDetailCouponCouponInfoExtInfo] = Field(
        None, description="额外信息"
    )


class GetPromoteCouponDetailCouponStockInfo(BaseResponse):
    """库存信息.

    Attributes:
        issued_num: 优惠券剩余量。
        receive_num: 优惠券领用但未使用量。
        used_num: 优惠券已用量。
    """

    issued_num: Optional[int] = Field(None, description="优惠券剩余量")
    receive_num: Optional[int] = Field(None, description="优惠券领用但未使用量")
    used_num: Optional[int] = Field(None, description="优惠券已用量")


class GetPromoteCouponDetailCoupon(BaseResponse):
    """券信息.

    Attributes:
        coupon_id: 券的 id。
        type: 优惠券类型。
        status: 优惠券状态。
        create_time: 优惠券创建时间。
        update_time: 优惠券更新时间。
        coupon_info: 优惠券信息。
        stock_info: 库存信息。
        shop_app_id: 优惠券所属店铺id。协议字段为 shop_appid。
    """

    coupon_id: Optional[str] = Field(None, description="券的 id")
    type: Optional[int] = Field(None, description="优惠券类型")
    status: Optional[int] = Field(None, description="优惠券状态")
    create_time: Optional[int] = Field(None, description="优惠券创建时间")
    update_time: Optional[int] = Field(None, description="优惠券更新时间")
    coupon_info: Optional[GetPromoteCouponDetailCouponCouponInfo] = Field(
        None, description="优惠券信息"
    )
    stock_info: Optional[GetPromoteCouponDetailCouponStockInfo] = Field(
        None, description="库存信息"
    )
    shop_app_id: Optional[str] = Field(
        None, alias="shop_appid", description="优惠券所属店铺id"
    )


class GetPromoteCouponDetailResponse(BaseResponse):
    """获取券ID对应的详情内容的响应数据.

    Attributes:
        coupon: 券信息，推客的绑定参数列表。
        next_key: 分页参数，第一页为空，后面请求返回上一次请求返回的 next_key。
        has_more: 是否还有下一页。
    """

    coupon: Optional[GetPromoteCouponDetailCoupon] = Field(
        None, description="券信息，推客的绑定参数列表"
    )
    next_key: Optional[str] = Field(
        None, description="分页参数，第一页为空，后面请求返回上一次请求返回的 next_key"
    )
    has_more: Optional[bool] = Field(None, description="是否还有更多")


class GetPromoteCouponPromoterShareLinkResponse(BaseResponse):
    """获取某个券ID对应的小程序内嵌微信小店优惠券推广参数的响应数据.

    Attributes:
        promoter_share_link: 小程序内嵌微信小店优惠券的推广参数。
    """

    promoter_share_link: Optional[str] = Field(
        None, description="小程序内嵌微信小店优惠券的推广参数"
    )


class GetPromoteCouponQrCodeResponse(BaseResponse):
    """获取某个券ID对应的推广二维码的响应数据.

    Attributes:
        qr_code_url: 二维码的链接内容。协议字段为 qrcode_url。
    """

    qr_code_url: Optional[str] = Field(
        None, alias="qrcode_url", description="二维码的链接内容"
    )


class GetPromoteCouponShortLinkResponse(BaseResponse):
    """获取某个券ID对应的推广短链的响应数据.

    Attributes:
        short_link: 短链。
    """

    short_link: Optional[str] = Field(None, description="短链")


class GetPromotePublishCouponListCoupons(BaseResponse):
    """券信息条目.

    Attributes:
        coupon_id: 券的 id。
    """

    coupon_id: Optional[str] = Field(None, description="券的 id")


class GetPromotePublishCouponListResponse(BaseResponse):
    """获取公开券ID列表的响应数据.

    Attributes:
        next_key: 分页参数，第一页为空，后面请求返回上一次请求返回的next_key。
        coupons: 券信息，推客的绑定参数列表。
        has_more: 是否还有下一页。
    """

    next_key: Optional[str] = Field(
        None, description="分页参数，第一页为空，后面请求返回上一次请求返回的next_key"
    )
    coupons: Optional[list[GetPromotePublishCouponListCoupons]] = Field(
        None, description="券信息，推客的绑定参数列表"
    )
    has_more: Optional[bool] = Field(None, description="是否还有更多")


class GetCouponToHeadSupplierList(BaseResponse):
    """券信息的条目.

    Attributes:
        coupon_id: 券id。
        to_head_supplier_app_id: 券的接收机构。协议字段为 to_head_supplier_appid。
        give_time: 发放时间。
    """

    coupon_id: Optional[str] = Field(None, description="券id")
    to_head_supplier_app_id: Optional[str] = Field(
        None, alias="to_head_supplier_appid", description="券的接收机构"
    )
    give_time: Optional[int] = Field(None, description="发放时间")


class GetCouponToHeadSupplierResponse(BaseResponse):
    """获取分发给其他机构的优惠券的响应数据.

    Attributes:
        list: 券信息的列表。
        page_context: 下一页的翻页参数。
        total_count: 总数。
    """

    list: Optional[List[GetCouponToHeadSupplierList]] = Field(
        None, description="券信息的列表"
    )
    page_context: Optional[str] = Field(None, description="下一页的翻页参数")
    total_count: Optional[int] = Field(None, description="总数")


class GetPromoteCooperativeCouponListRequest(BaseRequest):
    """获取定向券ID列表的请求参数.

    Attributes:
        shop_app_id: 店铺id，填了只返回属于该店铺的券。协议字段为 shop_appid。
        next_key: 分页参数，第一页为空，后面返回前面一页返回的数据。
        page_size: 券数量，不能超过 200。
        is_from_head_supplier: 是否查询这个机构提供的券。
        from_head_supplier_app_id: 查询特定机构提供的券，仅在is_from_head_supplier为true的情况下有效。协议字段为 from_head_supplier_appid。
    """

    shop_app_id: Optional[str] = Field(
        None, alias="shop_appid", description="店铺id，填了只返回属于该店铺的券。"
    )
    next_key: Optional[str] = Field(
        None, description="分页参数，第一页为空，后面返回前面一页返回的数据。"
    )
    page_size: int = Field(le=200, description="券数量，不能超过 200。")
    is_from_head_supplier: Optional[bool] = Field(
        None, description="是否查询这个机构提供的券。"
    )
    from_head_supplier_app_id: Optional[str] = Field(
        None,
        alias="from_head_supplier_appid",
        description="查询特定机构提供的券，仅在is_from_head_supplier为true的情况下有效。",
    )


class GetPromoteCouponDetailRequest(BaseRequest):
    """获取券ID对应的详情内容的请求参数.

    Attributes:
        coupon_id: 券id。
        from_head_supplier_app_id: 来源的机构，该机构通过“分发优惠券给其他机构”接口给予优惠券。协议字段为 from_head_supplier_appid。
    """

    coupon_id: str = Field(description="券id。")
    from_head_supplier_app_id: Optional[str] = Field(
        None,
        alias="from_head_supplier_appid",
        description="来源的机构，该机构通过“分发优惠券给其他机构”接口给予优惠券。",
    )


class GetPromoteCouponPromoterShareLinkRequest(BaseRequest):
    """获取某个券ID对应的小程序内嵌微信小店优惠券推广参数的请求参数.

    Attributes:
        coupon_id: 券id。
        sharer_app_id: 推客的 appid，不传时生成只带机构参数的推广参数。协议字段为 sharer_appid。
        from_head_supplier_app_id: 来源的机构，该来源机构通过“分发优惠券给其他机构”接口给予优惠券。协议字段为 from_head_supplier_appid。
    """

    coupon_id: str = Field(description="券id。")
    sharer_app_id: Optional[str] = Field(
        None,
        alias="sharer_appid",
        description="推客的 appid，不传时生成只带机构参数的推广参数。",
    )
    from_head_supplier_app_id: Optional[str] = Field(
        None,
        alias="from_head_supplier_appid",
        description="来源的机构，该来源机构通过“分发优惠券给其他机构”接口给予优惠券。",
    )


class GetPromoteCouponQrCodeRequest(BaseRequest):
    """获取某个券ID对应的推广二维码的请求参数.

    Attributes:
        coupon_id: 券id。
        sharer_app_id: 推客的 appid，不传时生成只带机构参数的券短链。协议字段为 sharer_appid。
        from_head_supplier_app_id: 来源的机构，该来源机构通过“分发优惠券给其他机构”接口给予优惠券。协议字段为 from_head_supplier_appid。
    """

    coupon_id: str = Field(description="券id。")
    sharer_app_id: Optional[str] = Field(
        None,
        alias="sharer_appid",
        description="推客的 appid，不传时生成只带机构参数的券短链。",
    )
    from_head_supplier_app_id: Optional[str] = Field(
        None,
        alias="from_head_supplier_appid",
        description="来源的机构，该来源机构通过“分发优惠券给其他机构”接口给予优惠券。",
    )


class GetPromoteCouponShortLinkRequest(BaseRequest):
    """获取某个券ID对应的推广短链的请求参数.

    Attributes:
        coupon_id: 券id。
        sharer_app_id: 推客的 appid，不传时生成只带机构参数的券短链。协议字段为 sharer_appid。
        from_head_supplier_app_id: 来源的机构，该来源机构通过“分发优惠券给其他机构”接口给予本机构优惠券。协议字段为 from_head_supplier_appid。
    """

    coupon_id: str = Field(description="券id。")
    sharer_app_id: Optional[str] = Field(
        None,
        alias="sharer_appid",
        description="推客的 appid，不传时生成只带机构参数的券短链。",
    )
    from_head_supplier_app_id: Optional[str] = Field(
        None,
        alias="from_head_supplier_appid",
        description="来源的机构，该来源机构通过“分发优惠券给其他机构”接口给予本机构优惠券。",
    )


class GetPromotePublishCouponListRequest(BaseRequest):
    """获取公开券ID列表的请求参数.

    Attributes:
        shop_app_id: 店铺id，填了只返回属于该店铺的券。协议字段为 shop_appid。
        next_key: 分页参数，第一页为空，后面返回前面一页返回的数据。
        page_size: 券数量，不能超过 200。
    """

    shop_app_id: Optional[str] = Field(
        None, alias="shop_appid", description="店铺id，填了只返回属于该店铺的券。"
    )
    next_key: Optional[str] = Field(
        None, description="分页参数，第一页为空，后面返回前面一页返回的数据。"
    )
    page_size: int = Field(le=200, description="券数量，不能超过 200。")


class SetCouponToHeadSupplierRequest(BaseRequest):
    """分发优惠券给其他机构的请求参数.

    Attributes:
        to_head_supplier_app_id: 优惠券的接收机构appid。协议字段为 to_head_supplier_appid。
        coupon_id: 优惠券id，注意只能是商家给予的定向券，获取方式：获取定向券ID列表。
    """

    to_head_supplier_app_id: str = Field(
        alias="to_head_supplier_appid", description="优惠券的接收机构appid。"
    )
    coupon_id: str = Field(
        description="优惠券id，注意只能是商家给予的定向券，获取方式：获取定向券ID列表。"
    )


class GetCouponToHeadSupplierRequest(BaseRequest):
    """获取分发给其他机构的优惠券的请求参数.

    Attributes:
        to_head_supplier_app_id: 券的接收机构。协议字段为 to_head_supplier_appid。
        limit: 一页数量。
        page_context: 翻页参数，第一页放空。
    """

    to_head_supplier_app_id: str = Field(
        alias="to_head_supplier_appid", description="券的接收机构。"
    )
    limit: int = Field(description="一页数量。")
    page_context: str = Field(description="翻页参数，第一页放空。")
