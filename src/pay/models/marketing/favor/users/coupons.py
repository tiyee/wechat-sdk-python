"""微信支付用户优惠券的数据模型."""

from typing import Optional

from pydantic import Field

from ......core.models import BaseRequest, BaseResponse


class GetCouponsParams(BaseRequest):
    """根据商户号查用户的券的查询参数.

    Attributes:
        app_id: 公众账号ID。协议字段为 appid。
        stock_id: 批次号。
        status: 券或消费金状态。
        business_type: 业务类型。
        creator_mch_id: 创建批次的商户号。协议字段为 creator_mchid。
        available_mch_id: 可用商户号。协议字段为 available_mchid。
        offset: 分页页码。
        limit: 分页大小。
    """

    app_id: str = Field(
        alias="appid", max_length=128, min_length=1, description="公众账号ID"
    )
    stock_id: Optional[str] = Field(None, max_length=20, description="批次号")
    status: Optional[str] = Field(None, max_length=6, description="券或消费金状态")
    business_type: Optional[str] = Field(None, description="业务类型")
    creator_mch_id: Optional[str] = Field(
        None, alias="creator_mchid", max_length=20, description="创建批次的商户号"
    )
    available_mch_id: Optional[str] = Field(
        None, alias="available_mchid", max_length=20, description="可用商户号"
    )
    offset: Optional[int] = Field(None, ge=0, description="分页页码")
    limit: Optional[int] = Field(None, ge=0, description="分页大小")


class GetCouponParams(BaseRequest):
    """查询代金券详情的查询参数.

    Attributes:
        app_id: 公众账号ID。协议字段为 appid。
    """

    app_id: str = Field(
        alias="appid", max_length=128, min_length=1, description="公众账号ID"
    )


class GetCouponsDataCutToMessage(BaseResponse):
    """单品优惠特定信息.

    Attributes:
        single_price_max: 可用优惠的商品最高单价，单位为分。
        cut_to_price: 减至后的优惠单价，单位为分。
    """

    single_price_max: int = Field(description="可用优惠的商品最高单价，单位为分")
    cut_to_price: int = Field(description="减至后的优惠单价，单位为分")


class GetCouponsDataNormalCouponInformation(BaseResponse):
    """满减券或消费金信息.

    Attributes:
        coupon_amount: 面额，单位为分。
        transaction_minimum: 门槛，单位为分。
    """

    coupon_amount: int = Field(description="面额，单位为分")
    transaction_minimum: int = Field(description="门槛，单位为分")


class GetCouponsDataDiscountMsg(BaseResponse):
    """折扣券信息.

    Attributes:
        discount_amount_max: 最高折扣金额，单位为分。
        discount_percent: 折扣百分比。
        transaction_minimum: 门槛，单位为分。
    """

    discount_amount_max: int = Field(description="最高折扣金额，单位为分")
    discount_percent: int = Field(description="折扣百分比")
    transaction_minimum: Optional[int] = Field(None, description="门槛，单位为分")


class GetCouponsData(BaseResponse):
    """结果集条目.

    Attributes:
        stock_creator_mch_id: 创建批次的商户号。协议字段为 stock_creator_mchid。
        stock_id: 批次号。
        coupon_id: 代金券或消费金id。
        cut_to_message: 单品优惠特定信息。
        coupon_name: 券或消费金名称。
        status: 券或消费金状态。
        description: 使用说明。
        create_time: 领券时间。
        coupon_type: 券或消费金类型。
        no_cash: 是否无资金流。
        available_begin_time: 可用开始时间。
        available_end_time: 可用结束时间。
        single_item: 是否单品优惠。协议字段为 singleitem。
        normal_coupon_information: 满减券或消费金信息。
        out_request_no: 商户单据号。
        available_balance: 剩余金额，单位为分。
        business_type: 业务类型。
        discount_msg: 折扣券信息。
    """

    stock_creator_mch_id: str = Field(
        alias="stock_creator_mchid", description="创建批次的商户号"
    )
    stock_id: str = Field(description="批次号")
    coupon_id: str = Field(description="代金券或消费金id")
    cut_to_message: Optional[GetCouponsDataCutToMessage] = Field(
        None, description="单品优惠特定信息"
    )
    coupon_name: str = Field(description="券或消费金名称")
    status: str = Field(description="券或消费金状态")
    description: str = Field(description="使用说明")
    create_time: str = Field(description="领券时间")
    coupon_type: str = Field(description="券或消费金类型")
    no_cash: bool = Field(description="是否无资金流")
    available_begin_time: str = Field(description="可用开始时间")
    available_end_time: str = Field(description="可用结束时间")
    single_item: bool = Field(alias="singleitem", description="是否单品优惠")
    normal_coupon_information: Optional[GetCouponsDataNormalCouponInformation] = Field(
        None, description="满减券或消费金信息"
    )
    out_request_no: Optional[str] = Field(None, description="商户单据号")
    available_balance: Optional[int] = Field(None, description="剩余金额，单位为分")
    business_type: Optional[str] = Field(None, description="业务类型")
    discount_msg: Optional[GetCouponsDataDiscountMsg] = Field(
        None, description="折扣券信息"
    )


class GetCouponsResponse(BaseResponse):
    """根据商户号查用户的券的响应数据.

    Attributes:
        data: 结果集。
        total_count: 查询结果总数。
        limit: 分页大小。
        offset: 分页页码。
    """

    data: Optional[list[GetCouponsData]] = Field(None, description="结果集")
    total_count: int = Field(description="查询结果总数")
    limit: Optional[int] = Field(None, description="分页大小")
    offset: Optional[int] = Field(None, description="分页页码")


class CreateCouponResponse(BaseResponse):
    """发放指定批次的代金券的响应数据.

    Attributes:
        coupon_id: 代金券id。
    """

    coupon_id: str = Field(description="代金券id")


class GetCouponResponse(BaseResponse):
    """查询代金券详情的响应数据.

    Attributes:
        stock_creator_mch_id: 创建批次的商户号。协议字段为 stock_creator_mchid。
        stock_id: 批次号。
        coupon_id: 代金券或消费金id。
        cut_to_message: 单品优惠特定信息。
        coupon_name: 券或消费金名称。
        status: 券或消费金状态。
        description: 使用说明。
        create_time: 领券时间。
        coupon_type: 券或消费金类型。
        no_cash: 是否无资金流。
        available_begin_time: 可用开始时间。
        available_end_time: 可用结束时间。
        single_item: 是否单品优惠。协议字段为 singleitem。
        normal_coupon_information: 满减券或消费金信息。
        out_request_no: 商户单据号。
        available_balance: 剩余金额，单位为分。
        business_type: 业务类型。
        discount_msg: 折扣券信息。
    """

    stock_creator_mch_id: str = Field(
        alias="stock_creator_mchid", description="创建批次的商户号"
    )
    stock_id: str = Field(description="批次号")
    coupon_id: str = Field(description="代金券或消费金id")
    cut_to_message: Optional[GetCouponsDataCutToMessage] = Field(
        None, description="单品优惠特定信息"
    )
    coupon_name: str = Field(description="券或消费金名称")
    status: str = Field(description="券或消费金状态")
    description: str = Field(description="使用说明")
    create_time: str = Field(description="领券时间")
    coupon_type: str = Field(description="券或消费金类型")
    no_cash: bool = Field(description="是否无资金流")
    available_begin_time: str = Field(description="可用开始时间")
    available_end_time: str = Field(description="可用结束时间")
    single_item: bool = Field(alias="singleitem", description="是否单品优惠")
    normal_coupon_information: Optional[GetCouponsDataNormalCouponInformation] = Field(
        None, description="满减券或消费金信息"
    )
    out_request_no: Optional[str] = Field(None, description="商户单据号")
    available_balance: Optional[int] = Field(None, description="剩余金额，单位为分")
    business_type: Optional[str] = Field(None, description="业务类型")
    discount_msg: Optional[GetCouponsDataDiscountMsg] = Field(
        None, description="折扣券信息"
    )


class CreateCouponRequest(BaseRequest):
    """发放指定批次的代金券的请求参数.

    Attributes:
        stock_id: 批次id。
        out_request_no: 商户单据号。
        app_id: 调用账号的 AppID。协议字段为 appid。
        stock_creator_mch_id: 创建批次的商户号。协议字段为 stock_creator_mchid。
        coupon_value: 指定面额发券，面额，单位为分。
        coupon_minimum: 指定面额发券，券门槛，单位为分。
    """

    stock_id: str = Field(description="批次id。")
    out_request_no: str = Field(description="商户单据号。")
    app_id: str = Field(alias="appid", description="调用账号的 AppID")
    stock_creator_mch_id: str = Field(
        alias="stock_creator_mchid", description="创建批次的商户号。"
    )
    coupon_value: Optional[int] = Field(
        None, description="指定面额发券，面额，单位为分。"
    )
    coupon_minimum: Optional[int] = Field(
        None, description="指定面额发券，券门槛，单位为分。"
    )
