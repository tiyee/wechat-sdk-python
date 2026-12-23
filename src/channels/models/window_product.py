"""视频号橱窗商品的数据模型."""

from typing import Optional, Union

from pydantic import Field, field_validator

from ...core.models import BaseRequest, BaseResponse, JSONNumber
from ...core.models import StatusResponse as StatusResponse


class GetWindowProductProductPagePath(BaseResponse):
    """商品页面路径的字段.

    Attributes:
        app_id: 商品详情半屏页、全屏页所属appid。
        half_page_path: 商品详情半屏页path。
        full_page_path: 商品详情全屏页path。
    """

    app_id: Optional[str] = Field(
        None, alias="appid", description="商品详情半屏页、全屏页所属appid"
    )
    half_page_path: Optional[str] = Field(None, description="商品详情半屏页path")
    full_page_path: Optional[str] = Field(None, description="商品详情全屏页path")


class GetWindowProductProductBannedDetails(BaseResponse):
    """禁售原因明细.

    Attributes:
        reason: 禁售原因，枚举值详情请参考下文。
        need_apply_category_id: 未申请售卖对应商品类目时带有，需要申请的类目ID。
        need_apply_category_name: 未申请售卖对应商品类目时带有，需要申请的类目名。
    """

    reason: Optional[JSONNumber] = Field(
        None, description="禁售原因，枚举值详情请参考下文"
    )
    need_apply_category_id: Optional[str] = Field(
        None, description="未申请售卖对应商品类目时带有，需要申请的类目ID"
    )
    need_apply_category_name: Optional[str] = Field(
        None, description="未申请售卖对应商品类目时带有，需要申请的类目名"
    )


class GetWindowProductProductBranchInfo(BaseResponse):
    """分店信息.

    Attributes:
        branch_id: 分店ID。
        branch_name: 分店名。
        branch_status: 分店状态，枚举值详情请参考下文。
    """

    branch_id: Optional[int] = Field(None, description="分店ID")
    branch_name: Optional[str] = Field(None, description="分店名")
    branch_status: Optional[int] = Field(
        None, description="分店状态，枚举值详情请参考下文"
    )


class GetWindowProductProductLimitDiscountInfo(BaseResponse):
    """限时优惠信息.

    Attributes:
        is_effect: 是否有生效中的抢购活动。
        discount_price: 抢购价。
        end_time_ms: 抢购活动结束时间(毫秒时间戳)。
        stock: 抢购剩余库存。
    """

    is_effect: Optional[bool] = Field(None, description="是否有生效中的抢购活动")
    discount_price: Optional[int] = Field(None, description="抢购价")
    end_time_ms: Optional[Union[str, int]] = Field(
        None, description="抢购活动结束时间(毫秒时间戳)"
    )
    stock: Optional[JSONNumber] = Field(None, description="抢购剩余库存")


class GetWindowProductProduct(BaseResponse):
    """橱窗商品详情.

    Attributes:
        product_id: 对于自营商品为橱窗商品ID; 对于带货商品为带货商品ID。
        out_product_id: 对于自营商品为商家侧外部商品ID; 对于带货商品则为商品在货源店铺的商品ID。
        title: 商品标题。
        img_url: 商品头图url。
        third_category_id: 商品所属三级类目ID。
        leaf_category_id: 商品所属叶子类目（品类）ID。
        status: 商品状态,枚举值详情请参考下文。
        market_price: 价格区间最大值(单位分) （市场价，原价）。
        selling_price: 价格区间最小值(单位分) (销售价)。
        stock: 剩余库存。
        sales: 销量。
        app_id: 商品来源店铺的appid(非带货商品才拥有)。
        page_path: 商品页面路径。
        platform_id: 商品所属电商平台ID。
        platform_name: 商品所属电商平台名。
        is_hide_for_window: 是否在个人橱窗页隐藏。
        banned: 商品是否处于禁止售卖的状态。
        banned_details: 禁售原因明细。
        branch_info: 分店信息。
        limit_discount_info: 限时优惠信息。
        cps_item_type: 对于带货商品会返回, 代表所属计划的类型请参考下文。
        product_promotion_link: 用于在小程序跳转小店场景添加商品时传递跟佣信息。
    """

    product_id: Optional[str] = Field(
        None, description="对于自营商品为橱窗商品ID; 对于带货商品为带货商品ID"
    )
    out_product_id: Optional[str] = Field(
        None,
        description="对于自营商品为商家侧外部商品ID; 对于带货商品则为商品在货源店铺的商品ID",
    )
    title: Optional[str] = Field(None, description="商品标题")
    img_url: Optional[str] = Field(None, description="商品头图url")
    third_category_id: Optional[Union[str, int]] = Field(
        None, description="商品所属三级类目ID"
    )
    leaf_category_id: Optional[Union[str, int]] = Field(
        None, description="商品所属叶子类目（品类）ID"
    )
    status: Optional[int] = Field(None, description="商品状态,枚举值详情请参考下文")
    market_price: Optional[int] = Field(
        None, description="价格区间最大值(单位分) （市场价，原价）"
    )
    selling_price: Optional[int] = Field(
        None, description="价格区间最小值(单位分) (销售价)"
    )
    stock: Optional[JSONNumber] = Field(None, description="剩余库存")
    sales: Optional[JSONNumber] = Field(None, description="销量")
    app_id: Optional[str] = Field(
        None, alias="appid", description="商品来源店铺的appid(非带货商品才拥有)"
    )
    page_path: Optional[GetWindowProductProductPagePath] = Field(
        None, description="商品页面路径"
    )
    platform_id: Optional[int] = Field(None, description="商品所属电商平台ID")
    platform_name: Optional[str] = Field(None, description="商品所属电商平台名")
    is_hide_for_window: Optional[Union[bool, int]] = Field(
        None, description="是否在个人橱窗页隐藏"
    )
    banned: Optional[bool] = Field(None, description="商品是否处于禁止售卖的状态")
    banned_details: Optional[GetWindowProductProductBannedDetails] = Field(
        None, description="禁售原因明细"
    )
    branch_info: Optional[GetWindowProductProductBranchInfo] = Field(
        None, description="分店信息"
    )
    limit_discount_info: Optional[GetWindowProductProductLimitDiscountInfo] = Field(
        None, description="限时优惠信息"
    )
    cps_item_type: Optional[int] = Field(
        None, description="对于带货商品会返回, 代表所属计划的类型请参考下文"
    )
    product_promotion_link: Optional[str] = Field(
        None, description="用于在小程序跳转小店场景添加商品时传递跟佣信息"
    )


class GetWindowProductCpsProducts(BaseResponse):
    """橱窗中的带货商品详情条目.

    Attributes:
        product_id: 对于自营商品为橱窗商品ID; 对于带货商品为带货商品ID。
        out_product_id: 对于自营商品为商家侧外部商品ID; 对于带货商品则为商品在货源店铺的商品ID。
        title: 商品标题。
        img_url: 商品头图url。
        third_category_id: 商品所属三级类目ID。
        leaf_category_id: 商品所属叶子类目（品类）ID。
        status: 商品状态,枚举值详情请参考下文。
        market_price: 价格区间最大值(单位分) （市场价，原价）。
        selling_price: 价格区间最小值(单位分) (销售价)。
        stock: 剩余库存。
        sales: 销量。
        app_id: 商品来源店铺的appid(非带货商品才拥有)。
        platform_id: 商品所属电商平台ID。
        platform_name: 商品所属电商平台名。
        is_hide_for_window: 是否在个人橱窗页隐藏。
        banned: 商品是否处于禁止售卖的状态。
        cps_item_type: 对于带货商品会返回, 代表所属计划的类型请参考下文。
        product_promotion_link: 用于在小程序跳转小店场景添加商品时传递跟佣信息。
    """

    product_id: Optional[str] = Field(
        None, description="对于自营商品为橱窗商品ID; 对于带货商品为带货商品ID"
    )
    out_product_id: Optional[str] = Field(
        None,
        description="对于自营商品为商家侧外部商品ID; 对于带货商品则为商品在货源店铺的商品ID",
    )
    title: Optional[str] = Field(None, description="商品标题")
    img_url: Optional[str] = Field(None, description="商品头图url")
    third_category_id: Optional[Union[str, int]] = Field(
        None, description="商品所属三级类目ID"
    )
    leaf_category_id: Optional[Union[str, int]] = Field(
        None, description="商品所属叶子类目（品类）ID"
    )
    status: Optional[int] = Field(None, description="商品状态,枚举值详情请参考下文")
    market_price: Optional[int] = Field(
        None, description="价格区间最大值(单位分) （市场价，原价）"
    )
    selling_price: Optional[int] = Field(
        None, description="价格区间最小值(单位分) (销售价)"
    )
    stock: Optional[JSONNumber] = Field(None, description="剩余库存")
    sales: Optional[JSONNumber] = Field(None, description="销量")
    app_id: Optional[str] = Field(
        None, alias="appid", description="商品来源店铺的appid(非带货商品才拥有)"
    )
    platform_id: Optional[int] = Field(None, description="商品所属电商平台ID")
    platform_name: Optional[str] = Field(None, description="商品所属电商平台名")
    is_hide_for_window: Optional[Union[bool, int]] = Field(
        None, description="是否在个人橱窗页隐藏"
    )
    banned: Optional[bool] = Field(None, description="商品是否处于禁止售卖的状态")
    cps_item_type: Optional[int] = Field(
        None, description="对于带货商品会返回, 代表所属计划的类型请参考下文"
    )
    product_promotion_link: Optional[str] = Field(
        None, description="用于在小程序跳转小店场景添加商品时传递跟佣信息"
    )


class GetWindowProductResponse(BaseResponse):
    """获取橱窗商品详情的响应数据.

    Attributes:
        product: 橱窗商品详情，结构体详情请参考Product。
        cps_products: 橱窗中的带货商品详情(详见"关于橱窗中的带货商品")。
    """

    product: Optional[GetWindowProductProduct] = Field(
        None, description="橱窗商品详情，结构体详情请参考Product"
    )
    cps_products: Optional[list[GetWindowProductCpsProducts]] = Field(
        None, description='橱窗中的带货商品详情(详见"关于橱窗中的带货商品")'
    )


class GetWindowProductListProducts(BaseResponse):
    """商品条目.

    Attributes:
        product_id: 橱窗商品id，对于带货商品则为带货商品id。
        app_id: 对于自营商品会返回，代表商品来源店铺的appid。
        out_product_id: 对于带货商品会返回, 代表商品在货源小店中的商品id。
        product_source: 商品来源,枚举值详情请参考下文。
    """

    product_id: Optional[str] = Field(
        None, description="橱窗商品id，对于带货商品则为带货商品id"
    )
    app_id: Optional[str] = Field(
        None, alias="appid", description="对于自营商品会返回，代表商品来源店铺的appid"
    )
    out_product_id: Optional[str] = Field(
        None, description="对于带货商品会返回, 代表商品在货源小店中的商品id"
    )
    product_source: Optional[JSONNumber] = Field(
        None, description="商品来源,枚举值详情请参考下文"
    )


class GetWindowProductListResponse(BaseResponse):
    """获取已添加到橱窗的商品列表的响应数据.

    Attributes:
        products: 商品列表。
        last_buffer: 本次翻页的上下文，用于顺序翻页请求。
        total_num: 商品总数。
    """

    products: Optional[list[GetWindowProductListProducts]] = Field(
        None, description="商品列表"
    )
    last_buffer: Optional[str] = Field(
        None, description="本次翻页的上下文，用于顺序翻页请求"
    )
    total_num: Optional[int] = Field(None, description="商品总数")

    @field_validator("products", mode="before")
    @classmethod
    def normalize_products(cls, value):
        """将单个商品对象统一转换为商品列表.

        Args:
            value: 原始商品对象或商品列表。

        Returns:
            标准化后的商品列表。
        """
        # The field table gives an object, while both official examples give an array.
        return (
            [value]
            if isinstance(value, (dict, GetWindowProductListProducts))
            else value
        )


class AddWindowProductRequest(BaseRequest):
    """上架商品到橱窗的请求参数.

    Attributes:
        product_id: 橱窗商品ID。
        app_id: 商品来源店铺的appid。
        is_hide_for_window: 是否需要在个人橱窗页隐藏 (默认为false)。
    """

    product_id: Union[int, str] = Field(description="橱窗商品ID。")
    app_id: str = Field(alias="appid", description="商品来源店铺的appid。")
    is_hide_for_window: Optional[bool] = Field(
        False, description="是否需要在个人橱窗页隐藏 (默认为false)。"
    )


class GetWindowProductRequest(BaseRequest):
    """获取橱窗商品详情的请求参数.

    Attributes:
        product_id: 橱窗商品ID。
        app_id: 商品来源店铺的appid，need_cps_product为true时可留空, 否则必填。
        need_cps_product: 是否查询带货商品。
    """

    product_id: str = Field(description="橱窗商品ID。")
    app_id: str = Field(
        alias="appid",
        description="商品来源店铺的appid，need_cps_product为true时可留空, 否则必填。",
    )
    need_cps_product: Optional[bool] = Field(None, description="是否查询带货商品。")


class GetWindowProductListRequest(BaseRequest):
    """获取已添加到橱窗的商品列表的请求参数.

    Attributes:
        app_id: 用于指定查询某个店铺来源的商品。协议字段为 appid。
        branch_id: 用于指定查询属于某个分店ID下的商品。
        page_size: 单页商品数（不超过200）。
        page_index: 页面下标，下标从1开始，默认为1。
        last_buffer: 由上次请求返回，顺序翻页时需要传入, 会从上次返回的结果往后翻一页（填了该值后page_index不生效）。
        need_total_num: 是否需要返回满足筛选条件的商品总数。
        query_cps_product: 是否仅查询橱窗中的带货商品。
    """

    app_id: Optional[str] = Field(
        None, alias="appid", description="用于指定查询某个店铺来源的商品。"
    )
    branch_id: Optional[int] = Field(
        None, description="用于指定查询属于某个分店ID下的商品。"
    )
    page_size: int = Field(le=200, description="单页商品数（不超过200）。")
    page_index: Optional[int] = Field(
        1, ge=1, description="页面下标，下标从1开始，默认为1。"
    )
    last_buffer: Optional[str] = Field(
        None,
        description="由上次请求返回，顺序翻页时需要传入, 会从上次返回的结果往后翻一页（填了该值后page_index不生效）。",
    )
    need_total_num: Optional[bool] = Field(
        None, description="是否需要返回满足筛选条件的商品总数。"
    )
    query_cps_product: Optional[bool] = Field(
        None, description="是否仅查询橱窗中的带货商品。"
    )


class OffWindowProductRequest(BaseRequest):
    """下架橱窗商品的请求参数.

    Attributes:
        product_id: 橱窗商品ID。
        app_id: 商品来源店铺的appid。
    """

    product_id: str = Field(description="橱窗商品ID。")
    app_id: str = Field(alias="appid", description="商品来源店铺的appid。")
