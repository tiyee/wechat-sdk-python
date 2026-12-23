"""公众号草稿箱草稿管理的数据模型."""

from typing import Annotated, List, Optional

from pydantic import Field

from ....core.models import (
    BaseRequest,
    BaseResponse,
    JSONNumber,
    JSONValue,
    RequestFields,
    RequestObject,
)
from ....core.models import StatusResponse as StatusResponse


class DraftImages(RequestFields, total=False):
    """草稿引用的图片.

    Attributes:
        image_list: 图片列表，最大长度为 20。
    """

    image_list: Optional[Annotated[list[JSONValue], Field(max_length=20)]]


class DraftArticle(RequestFields, total=False):
    """图文素材集合条目.

    Attributes:
        title: 标题，最大长度为 32。
        author: 作者，最大长度为 16。
        digest: 摘要，最大长度为 120。
        need_open_comment: 是否打开评论，0 不打开(默认)，1 打开。
        only_fans_can_comment: 是否粉丝才可评论，0 所有人可评论(默认)，1 粉丝才可评论。
        image_info: 图片消息里的图片相关信息，图片数量最多为 20 张，首张图片即为封面图。
    """

    title: Optional[Annotated[str, Field(max_length=32)]]
    author: Optional[Annotated[str, Field(max_length=16)]]
    digest: Optional[Annotated[str, Field(max_length=120)]]
    need_open_comment: Annotated[Optional[int], Field(default=0)]
    only_fans_can_comment: Annotated[Optional[int], Field(default=0)]
    image_info: Optional[RequestObject[DraftImages]]


class DraftSwitchParams(BaseRequest):
    """查询或设置旧版草稿箱开关的查询参数.

    Attributes:
        check_only: 仅检查状态时传1。协议字段为 checkonly。
    """

    check_only: Optional[int] = Field(
        None, alias="checkonly", description="仅检查状态时传1"
    )


class DraftAddResponse(BaseResponse):
    """将新建的图文或图片消息保存到草稿箱的响应数据.

    Attributes:
        media_id: 上传后的获取标志(不超过128字符)。
    """

    media_id: Optional[str] = Field(
        None, max_length=128, description="上传后的获取标志(不超过128字符)"
    )


class DraftBatchGetItemContentNewsItemImageInfoImageList(BaseResponse):
    """图片条目.

    Attributes:
        image_media_id: 图片消息里的图片素材id（必须是永久MediaID）。
    """

    image_media_id: Optional[str] = Field(
        None, description="图片消息里的图片素材id（必须是永久MediaID）"
    )


class DraftBatchGetItemContentNewsItemImageInfo(BaseResponse):
    """图片消息里的图片相关信息.

    Attributes:
        image_list: 图片列表。
    """

    image_list: Optional[list[DraftBatchGetItemContentNewsItemImageInfoImageList]] = (
        Field(None, description="图片列表")
    )


class DraftBatchGetItemContentNewsItemCoverInfoCropPercentList(BaseResponse):
    """封面裁剪信息条目.

    Attributes:
        ratio: 裁剪比例，包括“1_1”“16_9”“2.35_1”三种规格。
        x1: 裁剪区域左上角的横坐标。
        y1: 裁剪区域左上角的纵坐标。
        x2: 裁剪区域右下角的横坐标。
        y2: 裁剪区域右下角的纵坐标。
    """

    ratio: Optional[str] = Field(
        None, description="裁剪比例，包括“1_1”“16_9”“2.35_1”三种规格"
    )
    x1: Optional[str] = Field(None, description="裁剪区域左上角的横坐标")
    y1: Optional[str] = Field(None, description="裁剪区域左上角的纵坐标")
    x2: Optional[str] = Field(None, description="裁剪区域右下角的横坐标")
    y2: Optional[str] = Field(None, description="裁剪区域右下角的纵坐标")


class DraftBatchGetItemContentNewsItemCoverInfo(BaseResponse):
    """封面信息.

    Attributes:
        crop_percent_list: 封面裁剪信息。
    """

    crop_percent_list: Optional[
        list[DraftBatchGetItemContentNewsItemCoverInfoCropPercentList]
    ] = Field(None, description="封面裁剪信息")


class DraftBatchGetItemContentNewsItemProductInfoFooterProductInfo(BaseResponse):
    """文末插入商品相关信息.

    Attributes:
        product_key: 商品key。
    """

    product_key: Optional[str] = Field(None, description="商品key")


class DraftBatchGetItemContentNewsItemProductInfo(BaseResponse):
    """商品信息.

    Attributes:
        footer_product_info: 文末插入商品相关信息。
    """

    footer_product_info: Optional[
        DraftBatchGetItemContentNewsItemProductInfoFooterProductInfo
    ] = Field(None, description="文末插入商品相关信息")


class DraftBatchGetItemContentNewsItem(BaseResponse):
    """图文内容条目.

    Attributes:
        article_type: 文章类型，分别有图文消息（news）、图片消息（newspic），不填默认为图文消息（news）。
        title: 标题。
        author: 作者。
        digest: 图文消息的摘要，仅有单图文消息才有摘要，多图文此处为空。
        content: 图文消息的具体内容，支持HTML标签，必须少于2万字符，小于1M，且此处会去除JS,涉及图片url必须来源 "上传图文消息内的图片获取URL"接口获取。
        content_source_url: 图文消息的原文地址，即点击“阅读原文”后的URL。
        thumb_media_id: 图文消息的封面图片素材id（必须是永久MediaID）。
        need_open_comment: 是否打开评论，0不打开(默认)，1打开。
        only_fans_can_comment: 是否粉丝才可评论，0所有人可评论(默认)，1粉丝才可评论。
        image_info: 图片消息里的图片相关信息，图片数量最多为20张，首张图片即为封面图。
        cover_info: 封面信息，图文消息（news）和图片消息（newspic）均适用。
        product_info: 商品信息。
        url: 草稿的临时链接。
    """

    article_type: Optional[str] = Field(
        None,
        description="文章类型，分别有图文消息（news）、图片消息（newspic），不填默认为图文消息（news）",
    )
    title: Optional[str] = Field(None, description="标题")
    author: Optional[str] = Field(None, description="作者")
    digest: Optional[str] = Field(
        None, description="图文消息的摘要，仅有单图文消息才有摘要，多图文此处为空"
    )
    content: Optional[str] = Field(
        None,
        description='图文消息的具体内容，支持HTML标签，必须少于2万字符，小于1M，且此处会去除JS,涉及图片url必须来源 "上传图文消息内的图片获取URL"接口获取',
    )
    content_source_url: Optional[str] = Field(
        None, description="图文消息的原文地址，即点击“阅读原文”后的URL"
    )
    thumb_media_id: Optional[str] = Field(
        None, description="图文消息的封面图片素材id（必须是永久MediaID）"
    )
    need_open_comment: Optional[JSONNumber] = Field(
        None, description="是否打开评论，0不打开(默认)，1打开"
    )
    only_fans_can_comment: Optional[JSONNumber] = Field(
        None, description="是否粉丝才可评论，0所有人可评论(默认)，1粉丝才可评论"
    )
    image_info: Optional[DraftBatchGetItemContentNewsItemImageInfo] = Field(
        None,
        description="图片消息里的图片相关信息，图片数量最多为20张，首张图片即为封面图",
    )
    cover_info: Optional[DraftBatchGetItemContentNewsItemCoverInfo] = Field(
        None, description="封面信息，图文消息（news）和图片消息（newspic）均适用"
    )
    product_info: Optional[DraftBatchGetItemContentNewsItemProductInfo] = Field(
        None, description="商品信息"
    )
    url: Optional[str] = Field(None, description="草稿的临时链接")


class DraftBatchGetItemContent(BaseResponse):
    """图文消息内容.

    Attributes:
        news_item: 图文内容列表。
    """

    news_item: Optional[list[DraftBatchGetItemContentNewsItem]] = Field(
        None, description="图文内容列表"
    )


class DraftBatchGetItem(BaseResponse):
    """素材条目.

    Attributes:
        media_id: 图文消息的id。
        content: 图文消息内容。
        update_time: 图文消息更新时间。
    """

    media_id: Optional[str] = Field(None, description="图文消息的id")
    content: Optional[DraftBatchGetItemContent] = Field(
        None, description="图文消息内容"
    )
    update_time: Optional[int] = Field(None, description="图文消息更新时间")


class DraftBatchGetResponse(BaseResponse):
    """分页读取草稿箱中的草稿列表的响应数据.

    Attributes:
        total_count: 草稿素材的总数。
        item_count: 本次调用获取的素材的数量。
        item: 素材列表。
    """

    total_count: Optional[int] = Field(None, description="草稿素材的总数")
    item_count: Optional[int] = Field(None, description="本次调用获取的素材的数量")
    item: Optional[list[DraftBatchGetItem]] = Field(None, description="素材列表")


class DraftCountResponse(BaseResponse):
    """查询草稿箱中的草稿总数的响应数据.

    Attributes:
        total_count: 草稿的总数。
    """

    total_count: Optional[int] = Field(None, description="草稿的总数")


class DraftSwitchResponse(BaseResponse):
    """查询或设置旧版草稿箱开关的响应数据.

    Attributes:
        is_open: 仅 errcode==0 (即调用成功) 时返回，0 表示开关处于关闭，1 表示开启成功（或开关已开启）。
    """

    is_open: Optional[JSONNumber] = Field(
        None,
        description="仅 errcode==0 (即调用成功) 时返回，0 表示开关处于关闭，1 表示开启成功（或开关已开启）",
    )


class GetDraftResponse(BaseResponse):
    """根据素材 ID 读取草稿内容的响应数据.

    Attributes:
        news_item: 图文素材列表。
    """

    news_item: Optional[list[DraftBatchGetItemContentNewsItem]] = Field(
        None, description="图文素材列表"
    )


class DraftAddRequest(BaseRequest):
    """将新建的图文或图片消息保存到草稿箱的请求参数.

    Attributes:
        articles: 图文素材集合。
    """

    articles: List[RequestObject[DraftArticle]] = Field(description="图文素材集合。")


class DraftBatchGetRequest(BaseRequest):
    """分页读取草稿箱中的草稿列表的请求参数.

    Attributes:
        offset: 从全部素材的该偏移位置开始返回，0表示从第一个素材返回。
        count: 返回素材的数量，取值在1到20之间。
        no_content: 1 表示不返回 content 字段，0 表示正常返回，默认为 0。
    """

    offset: int = Field(
        description="从全部素材的该偏移位置开始返回，0表示从第一个素材返回。"
    )
    count: int = Field(ge=1, le=20, description="返回素材的数量，取值在1到20之间。")
    no_content: Optional[int] = Field(
        0, description="1 表示不返回 content 字段，0 表示正常返回，默认为 0。"
    )


class DraftDeleteRequest(BaseRequest):
    """根据素材 ID 删除指定草稿的请求参数.

    Attributes:
        media_id: 要删除的草稿的media_id。
    """

    media_id: str = Field(description="要删除的草稿的media_id。")


class DraftUpdateRequest(BaseRequest):
    """修改指定草稿中的图文或图片消息的请求参数.

    Attributes:
        media_id: 要修改的图文消息的id。
        index: 要更新的文章在图文消息中的位置（多图文消息时，此字段才有意义），第一篇为0。
        articles: 图文信息。
    """

    media_id: str = Field(description="要修改的图文消息的id。")
    index: int = Field(
        description="要更新的文章在图文消息中的位置（多图文消息时，此字段才有意义），第一篇为0。"
    )
    articles: RequestObject[DraftArticle] = Field(description="图文信息。")


class GetDraftRequest(BaseRequest):
    """根据素材 ID 读取草稿内容的请求参数.

    Attributes:
        media_id: 要获取的草稿的media_id。
    """

    media_id: str = Field(description="要获取的草稿的media_id。")
