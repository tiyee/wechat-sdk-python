"""公众号永久素材的数据模型."""

from typing import Optional

from pydantic import Field

from ....core.models import BaseRequest, BaseResponse, JSONNumber
from ....core.models import StatusResponse as StatusResponse
from ....core.models.account import MediaTypeParams as MediaTypeParams


class AddMaterialDescription(BaseRequest):
    """上传永久素材时的描述.

    Attributes:
        title: 视频素材描述标题。
        introduction: 视频素材描述简介。
    """

    title: str = Field(description="视频素材描述标题")
    introduction: str = Field(description="视频素材描述简介")


class AddMaterialResponse(BaseResponse):
    """上传图片、语音或视频等文件，获得可重复使用的永久素材 ID的响应数据.

    Attributes:
        media_id: 新增的永久素材media_id。
        url: 图片素材URL(仅图片返回)。
    """

    media_id: Optional[str] = Field(None, description="新增的永久素材media_id")
    url: Optional[str] = Field(None, description="图片素材URL(仅图片返回)")


class BatchGetMaterialItemContentNewsItem(BaseResponse):
    """图文消息内的1篇或多篇文章条目.

    Attributes:
        title: 图文消息的标题。
        author: 作者。
        digest: 图文消息的摘要，仅有单图文消息才有摘要，多图文此处为空。
        content: 图文消息的具体内容，支持HTML标签，必须少于2万字符，小于1M，且此处会去除JS。
        content_source_url: 图文消息的原文地址，即点击“阅读原文”后的URL。
        thumb_media_id: 图文消息的封面图片素材id（必须是永久mediaID）。
        show_cover_pic: 是否显示封面，0为false，即不显示，1为true，即显示。
        url: 图文页的URL，或者，当获取的列表是图片素材列表时，该字段是图片的URL。
        thumb_url: 图文消息的封面图片素材id（必须是永久mediaID）。
    """

    title: Optional[str] = Field(None, description="图文消息的标题")
    author: Optional[str] = Field(None, description="作者")
    digest: Optional[str] = Field(
        None, description="图文消息的摘要，仅有单图文消息才有摘要，多图文此处为空"
    )
    content: Optional[str] = Field(
        None,
        description="图文消息的具体内容，支持HTML标签，必须少于2万字符，小于1M，且此处会去除JS",
    )
    content_source_url: Optional[str] = Field(
        None, description="图文消息的原文地址，即点击“阅读原文”后的URL"
    )
    thumb_media_id: Optional[str] = Field(
        None, description="图文消息的封面图片素材id（必须是永久mediaID）"
    )
    show_cover_pic: Optional[JSONNumber] = Field(
        None, description="是否显示封面，0为false，即不显示，1为true，即显示"
    )
    url: Optional[str] = Field(
        None,
        description="图文页的URL，或者，当获取的列表是图片素材列表时，该字段是图片的URL",
    )
    thumb_url: Optional[str] = Field(
        None, description="图文消息的封面图片素材id（必须是永久mediaID）"
    )


class BatchGetMaterialItemContent(BaseResponse):
    """图文消息的字段.

    Attributes:
        news_item: 图文消息内的1篇或多篇文章。
    """

    news_item: Optional[list[BatchGetMaterialItemContentNewsItem]] = Field(
        None, description="图文消息内的1篇或多篇文章"
    )


class BatchGetMaterialItem(BaseResponse):
    """多个图文消息条目.

    Attributes:
        media_id: 消息ID。
        content: 图文消息，内容。
        update_time: 更新日期。
        name: 图片、语音、视频素材的名字。
        url: 图片、语音、视频素材URL。
    """

    media_id: Optional[str] = Field(None, description="消息ID")
    content: Optional[BatchGetMaterialItemContent] = Field(
        None, description="图文消息，内容"
    )
    update_time: Optional[int] = Field(None, description="更新日期")
    name: Optional[str] = Field(None, description="图片、语音、视频素材的名字")
    url: Optional[str] = Field(None, description="图片、语音、视频素材URL")


class BatchGetMaterialResponse(BaseResponse):
    """按素材类型分页查询永久素材列表的响应数据.

    Attributes:
        item: 多个图文消息。
        total_count: 该类型的素材的总数。
        item_count: 本次调用获取的素材的数量。
    """

    item: Optional[list[BatchGetMaterialItem]] = Field(None, description="多个图文消息")
    total_count: Optional[int] = Field(None, description="该类型的素材的总数")
    item_count: Optional[int] = Field(None, description="本次调用获取的素材的数量")


class GetMaterialNewsItem(BaseResponse):
    """图文素材条目.

    Attributes:
        title: 图文消息的标题。
        thumb_media_id: 图文消息的封面图片素材id（必须是永久mediaID）。
        show_cover_pic: 是否显示封面，0为false，即不显示，1为true，即显示。
        author: 作者。
        digest: 图文消息的摘要，仅有单图文消息才有摘要，多图文此处为空。
        content: 图文消息的具体内容，支持HTML标签，必须少于2万字符，小于1M，且此处会去除JS。
        url: 图文页的URL。
        content_source_url: 图文消息的原文地址，即点击“阅读原文”后的URL。
    """

    title: Optional[str] = Field(None, description="图文消息的标题")
    thumb_media_id: Optional[str] = Field(
        None, description="图文消息的封面图片素材id（必须是永久mediaID）"
    )
    show_cover_pic: Optional[JSONNumber] = Field(
        None, description="是否显示封面，0为false，即不显示，1为true，即显示"
    )
    author: Optional[str] = Field(None, description="作者")
    digest: Optional[str] = Field(
        None, description="图文消息的摘要，仅有单图文消息才有摘要，多图文此处为空"
    )
    content: Optional[str] = Field(
        None,
        description="图文消息的具体内容，支持HTML标签，必须少于2万字符，小于1M，且此处会去除JS",
    )
    url: Optional[str] = Field(None, description="图文页的URL")
    content_source_url: Optional[str] = Field(
        None, description="图文消息的原文地址，即点击“阅读原文”后的URL"
    )


class GetMaterialResponse(BaseResponse):
    """根据素材 ID 获取永久素材的文件或详情的响应数据.

    Attributes:
        news_item: 图文素材，内容。
        title: 视频素材，标题。
        description: 视频素材，描述。
        down_url: 视频下载，地址。
    """

    news_item: Optional[list[GetMaterialNewsItem]] = Field(
        None, description="图文素材，内容"
    )
    title: Optional[str] = Field(None, description="视频素材，标题")
    description: Optional[str] = Field(None, description="视频素材，描述")
    down_url: Optional[str] = Field(None, description="视频下载，地址")


class GetMaterialCountResponse(BaseResponse):
    """分别统计账号下各类永久素材的数量的响应数据.

    Attributes:
        voice_count: 语音总数量。
        video_count: 视频总数量。
        image_count: 图片总数量。
        news_count: 图文总数量。
    """

    voice_count: Optional[int] = Field(None, description="语音总数量")
    video_count: Optional[int] = Field(None, description="视频总数量")
    image_count: Optional[int] = Field(None, description="图片总数量")
    news_count: Optional[int] = Field(None, description="图文总数量")


class UploadImageResponse(BaseResponse):
    """上传文章或贴图中使用的图片，并返回可插入正文的图片 URL的响应数据.

    Attributes:
        url: 图片URL。
    """

    url: Optional[str] = Field(None, description="图片URL")


class BatchGetMaterialRequest(BaseRequest):
    """按素材类型分页查询永久素材列表的请求参数.

    Attributes:
        type: 素材的类型，图片（image）、视频（video）、语音 （voice）、图文（news）。
        offset: 从全部素材的该偏移位置开始返回，0表示从第一个素材 返回。
        count: 返回素材的数量，取值在1到20之间。
    """

    type: str = Field(
        description="素材的类型，图片（image）、视频（video）、语音 （voice）、图文（news）。"
    )
    offset: int = Field(
        description="从全部素材的该偏移位置开始返回，0表示从第一个素材 返回。"
    )
    count: int = Field(ge=1, le=20, description="返回素材的数量，取值在1到20之间。")


class DelMaterialRequest(BaseRequest):
    """根据素材 ID 删除指定的永久素材的请求参数.

    Attributes:
        media_id: 要删除的素材media_id。
    """

    media_id: str = Field(description="要删除的素材media_id。")


class GetMaterialRequest(BaseRequest):
    """根据素材 ID 获取永久素材的文件或详情的请求参数.

    Attributes:
        media_id: 要获取的素材的media_id。
    """

    media_id: str = Field(description="要获取的素材的media_id。")
