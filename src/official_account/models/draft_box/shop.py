"""公众号文章商品卡片的数据模型."""

from typing import Optional

from pydantic import Field

from ....core.models import BaseRequest, BaseResponse
from ....core.models import StatusResponse as StatusResponse


class EcsGetProductCardInfoResponse(BaseResponse):
    """获取在文章中插入商品卡片所需的 DOM 结构的响应数据.

    Attributes:
        product_key: 商品 key，部分文章类型插入商品卡片需要该 key。
        dom: 商品卡DOM结构，多数文章类型插入商品卡片需要DOM结构。
    """

    product_key: Optional[str] = Field(
        None, description="商品 key，部分文章类型插入商品卡片需要该 key"
    )
    dom: Optional[str] = Field(
        None,
        alias="DOM",
        description="商品卡DOM结构，多数文章类型插入商品卡片需要DOM结构",
    )


class EcsGetProductCardInfoRequest(BaseRequest):
    """获取在文章中插入商品卡片所需的 DOM 结构的请求参数.

    Attributes:
        product_id: 商品id。
        article_type: 文章类型，当前支持：图片消息(newspic)、图文消息(news)。
        card_type: 卡片类型，当前支持：大卡(0)、小卡(1)、文字链接(2)、条卡(3)。
    """

    product_id: str = Field(description="商品id。")
    article_type: str = Field(
        description="文章类型，当前支持：图片消息(newspic)、图文消息(news)。"
    )
    card_type: int = Field(
        description="卡片类型，当前支持：大卡(0)、小卡(1)、文字链接(2)、条卡(3)。"
    )
