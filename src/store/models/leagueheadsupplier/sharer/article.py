from typing import Optional

from pydantic import Field

from wechat_sdk.core.models import BaseRequest, BaseResponse, JSONNumber
from wechat_sdk.core.models import StatusResponse as StatusResponse


class GetShopMpArticleListArticleListArticleInfo(BaseResponse):
    article_title: Optional[str] = Field(None, description="文章标题")
    cover_image: Optional[str] = Field(None, description="文章封面图")
    promoter_share_link: Optional[str] = Field(None, description="文章推广参数")
    article_url: Optional[str] = Field(None, description="文章 url 内容")


class GetShopMpArticleListArticleListProductList(BaseResponse):
    product_id: Optional[int] = Field(None, description="商品 id")
    product_name: Optional[str] = Field(None, description="商品名称")
    product_img_url: Optional[str] = Field(None, description="商品图片")
    predict_commission_amount: Optional[int] = Field(
        None, description="机构预计可得佣金【单位：分】"
    )
    commission_rate: Optional[JSONNumber] = Field(None, description="商品的佣金比例")


class GetShopMpArticleListArticleList(BaseResponse):
    article_info: Optional[GetShopMpArticleListArticleListArticleInfo] = Field(
        None, description="文章信息"
    )
    product_list: Optional[list[GetShopMpArticleListArticleListProductList]] = Field(
        None, description="商品列表"
    )
    create_time: Optional[int] = Field(None, description="创建时间")
    update_time: Optional[int] = Field(None, description="更新时间")


class GetShopMpArticleListResponse(BaseResponse):
    next_key: Optional[str] = Field(None, description="下一页的请求参数")
    has_more: Optional[bool] = Field(None, description="是否还有下一页")
    article_list: Optional[list[GetShopMpArticleListArticleList]] = Field(
        None, description="文章列表"
    )


class GetTalentBizArticleListArticleListProductInfoList(BaseResponse):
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
    product_info_list: Optional[
        list[GetTalentBizArticleListArticleListProductInfoList]
    ] = Field(None, description="商品列表")
    article_info: Optional[GetShopMpArticleListArticleListArticleInfo] = Field(
        None, description="文章信息"
    )
    create_time: Optional[int] = Field(None, description="创建时间")
    update_time: Optional[int] = Field(None, description="更新时间")


class GetTalentBizArticleListResponse(BaseResponse):
    next_key: Optional[str] = Field(None, description="下一页的请求参数")
    has_more: Optional[bool] = Field(None, description="是否还有下一页")
    article_list: Optional[list[GetTalentBizArticleListArticleList]] = Field(
        None, description="文章列表"
    )


class GetShopMpArticleListRequest(BaseRequest):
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
