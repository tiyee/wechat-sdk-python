"""微信小店分享员文章的数据模型."""

from typing import Optional

from pydantic import Field

from .....core.models import BaseRequest, BaseResponse, JSONNumber
from .....core.models import StatusResponse as StatusResponse


class GetShopMpArticleListArticleListArticleInfo(BaseResponse):
    """文章信息.

    Attributes:
        article_title: 文章标题。
        cover_image: 文章封面图。
        promoter_share_link: 文章推广参数。
        article_url: 文章 url 内容。
    """

    article_title: Optional[str] = Field(None, description="文章标题")
    cover_image: Optional[str] = Field(None, description="文章封面图")
    promoter_share_link: Optional[str] = Field(None, description="文章推广参数")
    article_url: Optional[str] = Field(None, description="文章 url 内容")


class GetShopMpArticleListArticleListProductList(BaseResponse):
    """商品条目.

    Attributes:
        product_id: 商品 id。
        product_name: 商品名称。
        product_img_url: 商品图片。
        predict_commission_amount: 机构预计可得佣金【单位：分】。
        commission_rate: 商品的佣金比例。
    """

    product_id: Optional[int] = Field(None, description="商品 id")
    product_name: Optional[str] = Field(None, description="商品名称")
    product_img_url: Optional[str] = Field(None, description="商品图片")
    predict_commission_amount: Optional[int] = Field(
        None, description="机构预计可得佣金【单位：分】"
    )
    commission_rate: Optional[JSONNumber] = Field(None, description="商品的佣金比例")


class GetShopMpArticleListArticleList(BaseResponse):
    """文章条目.

    Attributes:
        article_info: 文章信息。
        product_list: 商品列表。
        create_time: 创建时间。
        update_time: 更新时间。
    """

    article_info: Optional[GetShopMpArticleListArticleListArticleInfo] = Field(
        None, description="文章信息"
    )
    product_list: Optional[list[GetShopMpArticleListArticleListProductList]] = Field(
        None, description="商品列表"
    )
    create_time: Optional[int] = Field(None, description="创建时间")
    update_time: Optional[int] = Field(None, description="更新时间")


class GetShopMpArticleListResponse(BaseResponse):
    """获取小店关联账号的文章列表的响应数据.

    Attributes:
        next_key: 下一页的请求参数。
        has_more: 是否还有下一页。
        article_list: 文章列表。
    """

    next_key: Optional[str] = Field(None, description="下一页的请求参数")
    has_more: Optional[bool] = Field(None, description="是否还有下一页")
    article_list: Optional[list[GetShopMpArticleListArticleList]] = Field(
        None, description="文章列表"
    )


class GetTalentBizArticleListArticleListProductInfoList(BaseResponse):
    """商品条目.

    Attributes:
        product_id: 商品 id。
        product_name: 商品名称。
        product_img_url: 商品图片。
        predict_commission_amount: 机构预计可得佣金【单位：分】。
        product_mini_price: 商品最低价格【单位：分】。
    """

    product_id: Optional[int] = Field(None, description="商品 id")
    product_name: Optional[str] = Field(None, description="商品名称")
    product_img_url: Optional[str] = Field(None, description="商品图片")
    predict_commission_amount: Optional[int] = Field(
        None, description="机构预计可得佣金【单位：分】"
    )
    product_mini_price: Optional[int] = Field(
        None, description="商品最低价格【单位：分】"
    )


class GetTalentBizArticleListArticleList(BaseResponse):
    """文章条目.

    Attributes:
        product_info_list: 商品列表。
        article_info: 文章信息。
        create_time: 创建时间。
        update_time: 更新时间。
    """

    product_info_list: Optional[
        list[GetTalentBizArticleListArticleListProductInfoList]
    ] = Field(None, description="商品列表")
    article_info: Optional[GetShopMpArticleListArticleListArticleInfo] = Field(
        None, description="文章信息"
    )
    create_time: Optional[int] = Field(None, description="创建时间")
    update_time: Optional[int] = Field(None, description="更新时间")


class GetTalentBizArticleListResponse(BaseResponse):
    """获取某个带货者可推广文章列表的响应数据.

    Attributes:
        next_key: 下一页的请求参数。
        has_more: 是否还有下一页。
        article_list: 文章列表。
    """

    next_key: Optional[str] = Field(None, description="下一页的请求参数")
    has_more: Optional[bool] = Field(None, description="是否还有下一页")
    article_list: Optional[list[GetTalentBizArticleListArticleList]] = Field(
        None, description="文章列表"
    )


class GetShopMpArticleListRequest(BaseRequest):
    """获取小店关联账号的文章列表的请求参数.

    Attributes:
        next_key: 分页参数，第一页为空，后面返回前面一页返回的数据。
        page_size: 一页获取多少个数据，最大 10。
        shop_app_id: 小店的 appid。协议字段为 shop_appid。
        promoter_id: 关联账号的id，可从获取合作小店的关联账号列表中获取。
        promoter_type: 关联账号类型【需要是公众号或服务号】。
        sharer_app_id: 推客appid【为了生成某个推客推广的 link】。协议字段为 sharer_appid。
    """

    next_key: Optional[str] = Field(
        None, description="分页参数，第一页为空，后面返回前面一页返回的数据。"
    )
    page_size: int = Field(le=10, description="一页获取多少个数据，最大 10。")
    shop_app_id: str = Field(alias="shop_appid", description="小店的 appid。")
    promoter_id: str = Field(
        description="关联账号的id，可从获取合作小店的关联账号列表中获取。"
    )
    promoter_type: int = Field(description="关联账号类型【需要是公众号或服务号】。")
    sharer_app_id: str = Field(
        alias="sharer_appid", description="推客appid【为了生成某个推客推广的 link】。"
    )


class GetTalentBizArticleListRequest(BaseRequest):
    """获取某个带货者可推广文章列表的请求参数.

    Attributes:
        talent_app_id: 带货者 appid。协议字段为 talent_appid。
        next_key: 分页参数，第一页为空，后面返回前面一页返回的数据。
        page_size: 一页获取多少个数据，最大 10。
        sharer_app_id: 推客appid【为了生成某个推客推广的 link】。协议字段为 sharer_appid。
        biz_app_id: 公众号 appid。协议字段为 biz_appid。
    """

    talent_app_id: str = Field(alias="talent_appid", description="带货者 appid。")
    next_key: Optional[str] = Field(
        None, description="分页参数，第一页为空，后面返回前面一页返回的数据。"
    )
    page_size: int = Field(le=10, description="一页获取多少个数据，最大 10。")
    sharer_app_id: Optional[str] = Field(
        None,
        alias="sharer_appid",
        description="推客appid【为了生成某个推客推广的 link】。",
    )
    biz_app_id: Optional[str] = Field(
        None, alias="biz_appid", description="公众号 appid。"
    )
