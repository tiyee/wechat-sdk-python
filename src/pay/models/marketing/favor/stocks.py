"""微信支付代金券批次的数据模型."""

from typing import Literal, Optional

from pydantic import Field

from .....core.models import BaseRequest, BaseResponse


class GetStocksParams(BaseRequest):
    """条件查询批次列表的查询参数.

    Attributes:
        offset: 分页页码。
        limit: 分页大小。
        stock_creator_mch_id: 创建批次的商户号。协议字段为 stock_creator_mchid。
        create_start_time: 起始时间。
        create_end_time: 终止时间。
        status: 批次状态。
    """

    offset: int = Field(ge=0, description="分页页码")
    limit: int = Field(ge=0, le=10, description="分页大小")
    stock_creator_mch_id: str = Field(
        alias="stock_creator_mchid",
        max_length=20,
        min_length=1,
        description="创建批次的商户号",
    )
    create_start_time: Optional[str] = Field(
        None, max_length=64, description="起始时间"
    )
    create_end_time: Optional[str] = Field(None, max_length=664, description="终止时间")
    status: Optional[Literal["unactivated", "audit", "running", "stoped", "paused"]] = (
        Field(None, description="批次状态")
    )


class GetStockParams(BaseRequest):
    """查询批次详情的查询参数.

    Attributes:
        stock_creator_mch_id: 创建批次的商户号。协议字段为 stock_creator_mchid。
    """

    stock_creator_mch_id: str = Field(
        alias="stock_creator_mchid",
        max_length=20,
        min_length=1,
        description="创建批次的商户号",
    )


class StockPageParams(BaseRequest):
    """批次列表的分页参数.

    Attributes:
        offset: 分页页码。
        limit: 分页大小。
        stock_creator_mch_id: 创建批次的商户号。协议字段为 stock_creator_mchid。
    """

    offset: int = Field(ge=0, description="分页页码")
    limit: int = Field(ge=0, description="分页大小")
    stock_creator_mch_id: str = Field(
        alias="stock_creator_mchid",
        max_length=20,
        min_length=1,
        description="创建批次的商户号",
    )


class StockMerchantPageParams(StockPageParams):
    """查询代金券可用商户的查询参数.

    Attributes:
        offset: 批次可用商户列表的分页偏移量。
        limit: 每页返回的可用商户数。
    """

    offset: int = Field(ge=0, le=1000, description="批次可用商户列表的分页偏移量")
    limit: int = Field(ge=0, le=50, description="每页返回的可用商户数")


class StockItemPageParams(StockPageParams):
    """查询代金券可用单品的查询参数.

    Attributes:
        offset: 批次适用商品列表的分页偏移量。
        limit: 每页返回的适用商品数。
    """

    offset: int = Field(ge=0, le=500, description="批次适用商品列表的分页偏移量")
    limit: int = Field(ge=0, le=100, description="每页返回的适用商品数")


class StartResponse(BaseResponse):
    """激活代金券批次的响应数据.

    Attributes:
        start_time: 生效时间。
        stock_id: 批次号。
    """

    start_time: str = Field(description="生效时间")
    stock_id: str = Field(max_length=20, description="批次号")


class PauseResponse(BaseResponse):
    """暂停代金券批次的响应数据.

    Attributes:
        pause_time: 暂停时间。
        stock_id: 批次号。
    """

    pause_time: str = Field(description="暂停时间")
    stock_id: str = Field(max_length=20, description="批次号")


class RestartResponse(BaseResponse):
    """重启代金券批次的响应数据.

    Attributes:
        restart_time: 生效时间。
        stock_id: 批次号。
    """

    restart_time: str = Field(description="生效时间")
    stock_id: str = Field(max_length=20, description="批次号")


class GetStocksDataStockUseRuleFixedNormalCoupon(BaseResponse):
    """固定面额批次特定信息.

    Attributes:
        coupon_amount: 面额，单位为分。
        transaction_minimum: 门槛，单位为分。
    """

    coupon_amount: int = Field(description="面额，单位为分")
    transaction_minimum: int = Field(description="门槛，单位为分")


class GetStocksDataStockUseRuleFixedDiscountCoupon(BaseResponse):
    """固定折扣特定信息.

    Attributes:
        discount_amount_max: 最高折扣金额，单位为分。
        discount_percent: 折扣百分比。
        transaction_minimum: 门槛，单位为分。
    """

    discount_amount_max: int = Field(description="最高折扣金额，单位为分")
    discount_percent: int = Field(description="折扣百分比")
    transaction_minimum: Optional[int] = Field(None, description="门槛，单位为分")


class GetStocksDataStockUseRule(BaseResponse):
    """满减券/消费金批次使用规则.

    Attributes:
        max_coupons: 发放总上限。
        max_amount: 总预算，单位为分。
        max_amount_by_day: 单天发放上限金额，单位为分。
        fixed_normal_coupon: 固定面额批次特定信息。
        max_coupons_per_user: 单个用户可领个数。
        coupon_type: 券或消费金类型。
        goods_tag: 订单优惠标记。
        trade_type: 指定支付模式。
        combine_use: 是否可叠加其他优惠。
        fixed_discount_coupon: 固定折扣特定信息。
    """

    max_coupons: int = Field(description="发放总上限")
    max_amount: int = Field(description="总预算，单位为分")
    max_amount_by_day: int = Field(description="单天发放上限金额，单位为分")
    fixed_normal_coupon: Optional[GetStocksDataStockUseRuleFixedNormalCoupon] = Field(
        None, description="固定面额批次特定信息"
    )
    max_coupons_per_user: int = Field(description="单个用户可领个数")
    coupon_type: Optional[str] = Field(None, description="券或消费金类型")
    goods_tag: Optional[list[str]] = Field(None, description="订单优惠标记")
    trade_type: Optional[list[str]] = Field(None, description="指定支付模式")
    combine_use: Optional[bool] = Field(None, description="是否可叠加其他优惠")
    fixed_discount_coupon: Optional[GetStocksDataStockUseRuleFixedDiscountCoupon] = (
        Field(None, description="固定折扣特定信息")
    )


class GetStocksDataCutToMessage(BaseResponse):
    """减至批次特定信息.

    Attributes:
        single_price_max: 可用优惠的商品最高单价，单位为分。
        cut_to_price: 减至后的优惠单价，单位为分。
    """

    single_price_max: int = Field(description="可用优惠的商品最高单价，单位为分")
    cut_to_price: int = Field(description="减至后的优惠单价，单位为分")


class GetStocksDataAvailableRegionList(BaseResponse):
    """消费金可用地域条目.

    Attributes:
        type: 类型。
        province: 省。
        city: 市。
        district: 区。
        country: 国家。
    """

    type: Optional[str] = Field(None, description="类型")
    province: Optional[str] = Field(None, description="省")
    city: Optional[str] = Field(None, description="市")
    district: Optional[str] = Field(None, description="区")
    country: Optional[str] = Field(None, description="国家")


class GetStocksData(BaseResponse):
    """批次详情条目.

    Attributes:
        stock_id: 批次号。
        stock_creator_mch_id: 批次创建方商户号。协议字段为 stock_creator_mchid。
        stock_name: 批次名称。
        status: 批次状态。
        create_time: 创建时间。
        description: 使用说明。
        stock_use_rule: 满减券/消费金批次使用规则。
        available_begin_time: 可用开始时间。
        available_end_time: 可用结束时间。
        distributed_coupons: 已发券或消费金数量。
        no_cash: 是否无资金流。
        start_time: 激活批次的时间。
        stop_time: 终止批次的时间。
        cut_to_message: 减至批次特定信息。
        single_item: 是否单品优惠。协议字段为 singleitem。
        stock_type: 批次类型。
        card_id: 卡包ID。
        business_type: 业务类型。
        available_region_list: 消费金可用地域。
        available_industry_list: 消费金可用行业。
    """

    stock_id: str = Field(description="批次号")
    stock_creator_mch_id: str = Field(
        alias="stock_creator_mchid", description="批次创建方商户号"
    )
    stock_name: str = Field(description="批次名称")
    status: str = Field(description="批次状态")
    create_time: str = Field(description="创建时间")
    description: str = Field(description="使用说明")
    stock_use_rule: Optional[GetStocksDataStockUseRule] = Field(
        None, description="满减券/消费金批次使用规则"
    )
    available_begin_time: str = Field(description="可用开始时间")
    available_end_time: str = Field(description="可用结束时间")
    distributed_coupons: int = Field(description="已发券或消费金数量")
    no_cash: bool = Field(description="是否无资金流")
    start_time: Optional[str] = Field(None, description="激活批次的时间")
    stop_time: Optional[str] = Field(None, description="终止批次的时间")
    cut_to_message: Optional[GetStocksDataCutToMessage] = Field(
        None, description="减至批次特定信息"
    )
    single_item: bool = Field(alias="singleitem", description="是否单品优惠")
    stock_type: str = Field(description="批次类型")
    card_id: Optional[str] = Field(None, description="卡包ID")
    business_type: Optional[str] = Field(None, description="业务类型")
    available_region_list: Optional[list[GetStocksDataAvailableRegionList]] = Field(
        None, description="消费金可用地域"
    )
    available_industry_list: Optional[list[str]] = Field(
        None, description="消费金可用行业"
    )


class GetStocksResponse(BaseResponse):
    """条件查询批次列表的响应数据.

    Attributes:
        total_count: 批次总数。
        data: 批次详情。
        limit: 分页大小。
        offset: 分页页码。
    """

    total_count: int = Field(description="批次总数")
    data: Optional[list[GetStocksData]] = Field(None, description="批次详情")
    limit: int = Field(description="分页大小")
    offset: int = Field(description="分页页码")


class GetStockResponse(BaseResponse):
    """查询批次详情的响应数据.

    Attributes:
        stock_id: 批次号。
        stock_creator_mch_id: 批次创建方商户号。协议字段为 stock_creator_mchid。
        stock_name: 批次名称。
        status: 批次状态。
        create_time: 创建时间。
        description: 使用说明。
        stock_use_rule: 满减券/消费金批次使用规则。
        available_begin_time: 可用开始时间。
        available_end_time: 可用结束时间。
        distributed_coupons: 已发券或消费金数量。
        no_cash: 是否无资金流。
        start_time: 激活批次的时间。
        stop_time: 终止批次的时间。
        cut_to_message: 减至批次特定信息。
        single_item: 是否单品优惠。协议字段为 singleitem。
        stock_type: 批次类型。
        card_id: 卡包ID。
        business_type: 业务类型。
        available_region_list: 消费金可用地域。
        available_industry_list: 消费金可用行业。
    """

    stock_id: str = Field(description="批次号")
    stock_creator_mch_id: str = Field(
        alias="stock_creator_mchid", description="批次创建方商户号"
    )
    stock_name: str = Field(description="批次名称")
    status: str = Field(description="批次状态")
    create_time: str = Field(description="创建时间")
    description: str = Field(description="使用说明")
    stock_use_rule: Optional[GetStocksDataStockUseRule] = Field(
        None, description="满减券/消费金批次使用规则"
    )
    available_begin_time: str = Field(description="可用开始时间")
    available_end_time: str = Field(description="可用结束时间")
    distributed_coupons: int = Field(description="已发券或消费金数量")
    no_cash: bool = Field(description="是否无资金流")
    start_time: Optional[str] = Field(None, description="激活批次的时间")
    stop_time: Optional[str] = Field(None, description="终止批次的时间")
    cut_to_message: Optional[GetStocksDataCutToMessage] = Field(
        None, description="减至批次特定信息"
    )
    single_item: bool = Field(alias="singleitem", description="是否单品优惠")
    stock_type: str = Field(description="批次类型")
    card_id: Optional[str] = Field(None, description="卡包ID")
    business_type: Optional[str] = Field(None, description="业务类型")
    available_region_list: Optional[list[GetStocksDataAvailableRegionList]] = Field(
        None, description="消费金可用地域"
    )
    available_industry_list: Optional[list[str]] = Field(
        None, description="消费金可用行业"
    )


class GetMerchantsResponse(BaseResponse):
    """查询代金券可用商户的响应数据.

    Attributes:
        total_count: 可用商户总数量。
        data: 可用商户列表。
        offset: 分页页码。
        limit: 分页大小。
        stock_id: 批次号。
    """

    total_count: int = Field(description="可用商户总数量")
    data: Optional[list[str]] = Field(None, description="可用商户列表")
    offset: int = Field(description="分页页码")
    limit: int = Field(description="分页大小")
    stock_id: str = Field(description="批次号")


class GetItemsResponse(BaseResponse):
    """查询代金券可用单品的响应数据.

    Attributes:
        total_count: 可用单品编码总数。
        data: 可用单品编码。
        offset: 分页页码。
        limit: 分页大小。
        stock_id: 批次号。
    """

    total_count: int = Field(description="可用单品编码总数")
    data: Optional[list[str]] = Field(None, description="可用单品编码")
    offset: int = Field(description="分页页码")
    limit: int = Field(description="分页大小")
    stock_id: str = Field(description="批次号")


class GetRefundFlowResponse(BaseResponse):
    """下载批次退款明细的响应数据.

    Attributes:
        url: 下载链接。
        hash_value: 安全校验码。
        hash_type: 哈希算法类型。
    """

    url: str = Field(min_length=1, description="下载链接")
    hash_value: str = Field(description="安全校验码")
    hash_type: str = Field(description="哈希算法类型")


class GetUseFlowResponse(BaseResponse):
    """下载批次核销明细的响应数据.

    Attributes:
        url: 下载链接。
        hash_value: 安全校验码。
        hash_type: 哈希算法类型。
    """

    url: str = Field(min_length=1, description="下载链接")
    hash_value: str = Field(description="安全校验码")
    hash_type: str = Field(description="哈希算法类型")


class StartRequest(BaseRequest):
    """激活代金券批次的请求参数.

    Attributes:
        stock_creator_mch_id: 创建批次的商户号。协议字段为 stock_creator_mchid。
    """

    stock_creator_mch_id: str = Field(
        alias="stock_creator_mchid", description="创建批次的商户号。"
    )


class PauseRequest(BaseRequest):
    """暂停代金券批次的请求参数.

    Attributes:
        stock_creator_mch_id: 创建批次的商户号。协议字段为 stock_creator_mchid。
    """

    stock_creator_mch_id: str = Field(
        alias="stock_creator_mchid", description="创建批次的商户号。"
    )


class RestartRequest(BaseRequest):
    """重启代金券批次的请求参数.

    Attributes:
        stock_creator_mch_id: 创建批次的商户号。协议字段为 stock_creator_mchid。
    """

    stock_creator_mch_id: str = Field(
        alias="stock_creator_mchid", description="创建批次的商户号。"
    )
