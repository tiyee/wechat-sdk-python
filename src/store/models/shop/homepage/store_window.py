"""微信小店首页店铺橱窗的数据模型."""

from typing import Optional

from pydantic import Field

from .....core.models import BaseRequest, BaseResponse, JSONNumber
from .....core.models import StatusResponse as StatusResponse


class GetStoreWindowProductListProducts(BaseResponse):
    """商品信息条目.

    Attributes:
        product_id: 商品 ID。
        is_set_hide: 是否隐藏，设置为隐藏的商品只在首页不可见，并不代表下架。
        is_set_top: 是否置顶。
    """

    product_id: Optional[str] = Field(None, description="商品 ID")
    is_set_hide: Optional[JSONNumber] = Field(
        None, description="是否隐藏，设置为隐藏的商品只在首页不可见，并不代表下架"
    )
    is_set_top: Optional[JSONNumber] = Field(None, description="是否置顶")


class GetStoreWindowProductListResponse(BaseResponse):
    """获取主页展示商品列表的响应数据.

    Attributes:
        products: 商品信息。
        next_key: 本次翻页的上下文，用于请求下一页。
        total_num: 商品总数。
    """

    products: Optional[list[GetStoreWindowProductListProducts]] = Field(
        None, description="商品信息"
    )
    next_key: Optional[str] = Field(
        None, description="本次翻页的上下文，用于请求下一页"
    )
    total_num: Optional[int] = Field(None, description="商品总数")


class GetStoreWindowProductListRequest(BaseRequest):
    """获取主页展示商品列表的请求参数.

    Attributes:
        page_size: 每页数量（默认 10，不超过 30）。
        next_key: 翻页上下文，由上次请求返回。
    """

    page_size: int = Field(10, le=30, description="每页数量（默认 10，不超过 30）。")
    next_key: Optional[str] = Field(None, description="翻页上下文，由上次请求返回。")


class ReorderStoreWindowProductRequest(BaseRequest):
    """重新排序主页展示商品的请求参数.

    Attributes:
        product_id: 商品 ID。
        index_num: 商品重新排序后的新序号，最大移动步长为 500。
    """

    product_id: str = Field(description="商品 ID。")
    index_num: int = Field(description="商品重新排序后的新序号，最大移动步长为 500。")


class HideStoreWindowProductRequest(BaseRequest):
    """隐藏小店主页商品的请求参数.

    Attributes:
        product_id: 商品 ID。
        is_set_hide: 是否隐藏。1=隐藏，0=取消隐藏。
    """

    product_id: str = Field(description="商品 ID。")
    is_set_hide: int = Field(description="是否隐藏。1=隐藏，0=取消隐藏。")


class SetTopStoreWindowProductRequest(BaseRequest):
    """置顶小店主页商品的请求参数.

    Attributes:
        product_id: 商品 ID。
        is_set_top: 是否置顶。1=置顶，0=取消置顶。
    """

    product_id: str = Field(description="商品 ID。")
    is_set_top: int = Field(description="是否置顶。1=置顶，0=取消置顶。")
