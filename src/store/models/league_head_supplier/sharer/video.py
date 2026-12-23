"""微信小店分享员视频的数据模型."""

from typing import List, Optional, Union

from pydantic import Field

from .....core.models import (
    BaseRequest,
    BaseResponse,
    RequestFields,
    RequestObject,
)
from .....core.models import StatusResponse as StatusResponse


class FeedListFields(RequestFields, total=False):
    """推广内容条目.

    Attributes:
        export_id: 导出任务 ID。
    """

    export_id: Optional[str]


class GetFeedListFeedListProductInfo(BaseResponse):
    """短视频挂载的商品信息.

    Attributes:
        product_id: 商品id。
        product_name: 商品名称。
        product_img_url: 商品头图。
        product_mini_price: 商品价格。
    """

    product_id: Optional[int] = Field(None, description="商品id")
    product_name: Optional[str] = Field(None, description="商品名称")
    product_img_url: Optional[str] = Field(None, description="商品头图")
    product_mini_price: Optional[Union[int, str]] = Field(None, description="商品价格")


class GetFeedListFeedList(BaseResponse):
    """内容列表中的单条记录.

    Attributes:
        export_id: 短视频 id。
        product_info: 短视频挂载的商品信息。
        predict_commission_amount: 预期机构结算金额【单位：分】。
        talent_app_id: 所属的带货者 id。协议字段为 talent_appid。
    """

    export_id: Optional[str] = Field(None, description="短视频 id")
    product_info: Optional[GetFeedListFeedListProductInfo] = Field(
        None, description="短视频挂载的商品信息"
    )
    predict_commission_amount: Optional[int] = Field(
        None, description="预期机构结算金额【单位：分】"
    )
    talent_app_id: Optional[str] = Field(
        None, alias="talent_appid", description="所属的带货者 id"
    )


class GetFeedListResponse(BaseResponse):
    """获取带货者推广的短视频信息的响应数据.

    Attributes:
        next_key: 下一页的 key 内容。
        has_more: 是否还有下一页。
        feed_list: 可以推广的短视频列表。
    """

    next_key: Optional[str] = Field(None, description="下一页的 key 内容")
    has_more: Optional[bool] = Field(None, description="是否还有下一页")
    feed_list: Optional[list[GetFeedListFeedList]] = Field(
        None, description="可以推广的短视频列表"
    )


class GetFeedPromotionInfoFeedList(BaseResponse):
    """推客的绑定参数条目.

    Attributes:
        export_id: 短视频 id。
        feed_token: 内嵌短视频的卡片信息。
        promoter_share_link: 推广推客信息。
    """

    export_id: Optional[str] = Field(None, description="短视频 id")
    feed_token: Optional[str] = Field(None, description="内嵌短视频的卡片信息")
    promoter_share_link: Optional[str] = Field(None, description="推广推客信息")


class GetFeedPromotionInfoResponse(BaseResponse):
    """生成某个带货者的某些短视频内嵌短视频卡片需要的feedtoken的响应数据.

    Attributes:
        feed_list: 推客的绑定参数列表。
    """

    feed_list: Optional[list[GetFeedPromotionInfoFeedList]] = Field(
        None, description="推客的绑定参数列表"
    )


class GetShopFeedListFeedList(BaseResponse):
    """店铺发布的内容.

    Attributes:
        export_id: 短视频 id。
        product_info: 短视频挂载的商品信息。
        predict_commission_amount: 预期机构结算金额【单位：分】。
    """

    export_id: Optional[str] = Field(None, description="短视频 id")
    product_info: Optional[GetFeedListFeedListProductInfo] = Field(
        None, description="短视频挂载的商品信息"
    )
    predict_commission_amount: Optional[int] = Field(
        None, description="预期机构结算金额【单位：分】"
    )


class GetShopFeedListResponse(BaseResponse):
    """获取小店关联账号的短视频列表的响应数据.

    Attributes:
        next_key: 下一页的 key 内容。
        has_more: 是否还有下一页。
        feed_list: 可以推广的短视频列表。
    """

    next_key: Optional[str] = Field(None, description="下一页的 key 内容")
    has_more: Optional[bool] = Field(None, description="是否还有下一页")
    feed_list: Optional[list[GetShopFeedListFeedList]] = Field(
        None, description="可以推广的短视频列表"
    )


class GetShopFeedPromotionInfoResponse(BaseResponse):
    """生成小店关联账号的短视频内嵌小程序推广信息的响应数据.

    Attributes:
        feed_list: 推客的绑定参数列表。
    """

    feed_list: Optional[list[GetFeedPromotionInfoFeedList]] = Field(
        None, description="推客的绑定参数列表"
    )


class GetFeedListRequest(BaseRequest):
    """获取带货者推广的短视频信息的请求参数.

    Attributes:
        talent_app_id: 合作的带货者id。协议字段为 talent_appid。
        finder_export_username: 带货者的视频号username。协议字段为 finder_exportusername。
        next_key: 分页参数，第一页为空，后面返回前面一页返回的数据。
        page_size: 一页获取多少个数据，最大 10。
    """

    talent_app_id: str = Field(alias="talent_appid", description="合作的带货者id。")
    finder_export_username: Optional[str] = Field(
        None, alias="finder_exportusername", description="带货者的视频号username。"
    )
    next_key: Optional[str] = Field(
        None, description="分页参数，第一页为空，后面返回前面一页返回的数据。"
    )
    page_size: int = Field(le=10, description="一页获取多少个数据，最大 10。")


class GetFeedPromotionInfoRequest(BaseRequest):
    """生成某个带货者的某些短视频内嵌短视频卡片需要的feedtoken的请求参数.

    Attributes:
        feed_list: 需要生成 token 的短视频列表信息。
        mini_program_app_id: 需要挂在的小程序 appid【需要和机构绑定】。协议字段为 mini_program_appid。
        talent_app_id: 带货者的 appid。协议字段为 talent_appid。
        sharer_app_id: 推客appid【为了生成某个推客推广的 link】。协议字段为 sharer_appid。
    """

    feed_list: List[RequestObject[FeedListFields]] = Field(
        description="需要生成 token 的短视频列表信息。"
    )
    mini_program_app_id: str = Field(
        alias="mini_program_appid",
        description="需要挂在的小程序 appid【需要和机构绑定】。",
    )
    talent_app_id: str = Field(alias="talent_appid", description="带货者的 appid。")
    sharer_app_id: Optional[str] = Field(
        None,
        alias="sharer_appid",
        description="推客appid【为了生成某个推客推广的 link】。",
    )


class GetShopFeedListRequest(BaseRequest):
    """获取小店关联账号的短视频列表的请求参数.

    Attributes:
        next_key: 分页参数，第一页为空，后面返回前面一页返回的数据。
        page_size: 一页获取多少个数据，最大 10。
        shop_app_id: 小店的 appid。协议字段为 shop_appid。
        promoter_id: 关联账号的id，可从获取合作小店的关联账号列表中获取。
        promoter_type: 关联账号类型【需要是视频号】。
    """

    next_key: Optional[str] = Field(
        None, description="分页参数，第一页为空，后面返回前面一页返回的数据。"
    )
    page_size: int = Field(le=10, description="一页获取多少个数据，最大 10。")
    shop_app_id: str = Field(alias="shop_appid", description="小店的 appid。")
    promoter_id: str = Field(
        description="关联账号的id，可从获取合作小店的关联账号列表中获取。"
    )
    promoter_type: int = Field(description="关联账号类型【需要是视频号】。")


class GetShopFeedPromotionInfoRequest(BaseRequest):
    """生成小店关联账号的短视频内嵌小程序推广信息的请求参数.

    Attributes:
        shop_app_id: 小店的 appid。协议字段为 shop_appid。
        promoter_id: 关联账号的id，可从获取合作小店的关联账号列表中获取。
        promoter_type: 关联账号类型【需要是视频号】。
        mini_program_app_id: 需要挂在的小程序 appid【需要和机构绑定】。协议字段为 mini_program_appid。
        feed_list: 需要生成 token 的短视频列表信息。
        sharer_app_id: 推客appid【为了生成某个推客推广的 link】。协议字段为 sharer_appid。
    """

    shop_app_id: str = Field(alias="shop_appid", description="小店的 appid。")
    promoter_id: str = Field(
        description="关联账号的id，可从获取合作小店的关联账号列表中获取。"
    )
    promoter_type: Optional[int] = Field(
        None, description="关联账号类型【需要是视频号】。"
    )
    mini_program_app_id: str = Field(
        alias="mini_program_appid",
        description="需要挂在的小程序 appid【需要和机构绑定】。",
    )
    feed_list: List[RequestObject[FeedListFields]] = Field(
        description="需要生成 token 的短视频列表信息。"
    )
    sharer_app_id: Optional[str] = Field(
        None,
        alias="sharer_appid",
        description="推客appid【为了生成某个推客推广的 link】。",
    )
