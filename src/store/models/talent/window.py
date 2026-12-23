"""微信小店达人橱窗的数据模型."""

from typing import Optional

from pydantic import Field, model_validator

from ....core.models import BaseRequest, BaseResponse, JSONNumber
from ....core.models import StatusResponse as StatusResponse


class GetProductListProducts(BaseResponse):
    """橱窗商品条目.

    Attributes:
        product_id: 橱窗商品id。
        app_id: 自营商品时返回，代表商品来源店铺的appid。
        product_source: 商品来源类型，枚举值：1-自营商品，2-带货商品。
        out_product_id: 带货商品时返回，代表商品在货源小店中的商品id。
    """

    product_id: Optional[int] = Field(None, description="橱窗商品id")
    app_id: Optional[str] = Field(
        None, alias="appid", description="自营商品时返回，代表商品来源店铺的appid"
    )
    product_source: Optional[JSONNumber] = Field(
        None, description="商品来源类型，枚举值：1-自营商品，2-带货商品"
    )
    out_product_id: Optional[str] = Field(
        None, description="带货商品时返回，代表商品在货源小店中的商品id"
    )


class GetProductListResponse(BaseResponse):
    """获取达人橱窗商品列表的响应数据.

    Attributes:
        products: 橱窗商品列表，每个商品包含商品ID、来源类型及对应来源标识。
        last_buffer: 本次翻页的上下文，用于顺序翻页请求。
    """

    products: Optional[list[GetProductListProducts]] = Field(
        None, description="橱窗商品列表，每个商品包含商品ID、来源类型及对应来源标识"
    )
    last_buffer: Optional[str] = Field(
        None, description="本次翻页的上下文，用于顺序翻页请求"
    )


class GetProductDetailProduct(BaseResponse):
    """橱窗商品详情.

    Attributes:
        product_id: 橱窗商品ID。
        app_id: 商品来源店铺的appid。
        out_product_id: 商品在货源店铺的商品ID，对于带货商品会返回。
        title: 商品标题。
        img_url: 商品头图url。
        leaf_category_id: 商品所属叶子类目（品类）ID。
        status: 商品状态,枚举值详情请参考下文。
        selling_price: 价格区间最小值(单位分) (销售价)。
        stock: 剩余库存。
        sales: 销量。
        is_hide: 是否在橱窗设置对外隐藏。
        product_promotion_link: 用于在小程序跳转小店场景添加商品时传递跟佣信息。
    """

    product_id: Optional[str] = Field(None, description="橱窗商品ID")
    app_id: Optional[str] = Field(
        None, alias="appid", description="商品来源店铺的appid"
    )
    out_product_id: Optional[str] = Field(
        None, description="商品在货源店铺的商品ID，对于带货商品会返回"
    )
    title: Optional[str] = Field(None, description="商品标题")
    img_url: Optional[str] = Field(None, description="商品头图url")
    leaf_category_id: Optional[int] = Field(
        None, description="商品所属叶子类目（品类）ID"
    )
    status: Optional[int] = Field(None, description="商品状态,枚举值详情请参考下文")
    selling_price: Optional[int] = Field(
        None, description="价格区间最小值(单位分) (销售价)"
    )
    stock: Optional[JSONNumber] = Field(None, description="剩余库存")
    sales: Optional[JSONNumber] = Field(None, description="销量")
    is_hide: Optional[bool] = Field(None, description="是否在橱窗设置对外隐藏")
    product_promotion_link: Optional[str] = Field(
        None, description="用于在小程序跳转小店场景添加商品时传递跟佣信息"
    )


class GetProductDetailResponse(BaseResponse):
    """获取达人橱窗商品详情的响应数据.

    Attributes:
        product: 橱窗商品详情。
    """

    product: Optional[GetProductDetailProduct] = Field(None, description="橱窗商品详情")


class GetProductListRequest(BaseRequest):
    """获取达人橱窗商品列表的请求参数.

    Attributes:
        page_size: 单页商品数（不超过500）。
        page_index: 页面下标，下标从1开始 (不可以与last_buffer一起填写)。
        last_buffer: 由上次请求返回，顺序翻页时需要传入, 会从上次返回的结果往后翻一页（不可以与page_index一起填写）。
    """

    page_size: int = Field(gt=0, le=500, description="单页商品数（不超过500）。")
    page_index: Optional[int] = Field(
        None, ge=1, description="页面下标，下标从1开始 (不可以与last_buffer一起填写)。"
    )
    last_buffer: Optional[str] = Field(
        None,
        description="由上次请求返回，顺序翻页时需要传入, 会从上次返回的结果往后翻一页（不可以与page_index一起填写）。",
    )

    @model_validator(mode="after")
    def validate_pagination(self):
        """校验橱窗商品查询的分页参数.

        Returns:
            通过校验的 GetProductListRequest 实例。
        """
        if self.page_index is not None:
            if self.last_buffer is not None:
                raise ValueError("page_index and last_buffer are mutually exclusive")
            if self.page_size * self.page_index > 10000:
                raise ValueError("page_size * page_index must not exceed 10000")
        return self


class GetProductDetailRequest(BaseRequest):
    """获取达人橱窗商品详情的请求参数.

    Attributes:
        product_id: 橱窗商品ID(可以从"获取达人橱窗商品列表"接口获取)。
    """

    product_id: str = Field(
        description='橱窗商品ID(可以从"获取达人橱窗商品列表"接口获取)。'
    )
