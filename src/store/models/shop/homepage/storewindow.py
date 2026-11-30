from typing import Optional

from pydantic import Field

from wechat_sdk.core.models import BaseRequest, BaseResponse, JSONNumber
from wechat_sdk.core.models import StatusResponse as StatusResponse


class GetStoreWindowProductListProducts(BaseResponse):
    product_id: Optional[str] = Field(None, description="商品 ID")
    is_set_hide: Optional[JSONNumber] = Field(
        None, description="是否隐藏，设置为隐藏的商品只在首页不可见，并不代表下架"
    )
    is_set_top: Optional[JSONNumber] = Field(None, description="是否置顶")


class GetStoreWindowProductListResponse(BaseResponse):
    products: Optional[list[GetStoreWindowProductListProducts]] = Field(
        None, description="商品信息"
    )
    next_key: Optional[str] = Field(
        None, description="本次翻页的上下文，用于请求下一页"
    )
    total_num: Optional[int] = Field(None, description="商品总数")


class GetStoreWindowProductListRequest(BaseRequest):
    page_size: int = Field(10, le=30, description="每页数量（默认 10，不超过 30）。")
    next_key: Optional[str] = Field(None, description="翻页上下文，由上次请求返回。")


class ReorderstorewindowproductRequest(BaseRequest):
    product_id: str = Field(description="商品 ID。")
    index_num: int = Field(description="商品重新排序后的新序号，最大移动步长为 500。")


class HidestorewindowproductRequest(BaseRequest):
    product_id: str = Field(description="商品 ID。")
    is_set_hide: int = Field(description="是否隐藏。1=隐藏，0=取消隐藏。")


class SettopstorewindowproductRequest(BaseRequest):
    product_id: str = Field(description="商品 ID。")
    is_set_top: int = Field(description="是否置顶。1=置顶，0=取消置顶。")
