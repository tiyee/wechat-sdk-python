"""公众号发布管理的数据模型."""

from typing import Optional, Union

from pydantic import Field

from ...core.models import BaseRequest, BaseResponse, JSONNumber
from ...core.models import StatusResponse as StatusResponse


class FreePublishBatchGetItemContentNewsItem(BaseResponse):
    """图文内容条目.

    Attributes:
        title: 标题。
        author: 作者。
        digest: 图文消息的摘要，仅有单图文消息才有摘要，多图文此处为空。
        content: 图文消息的具体内容，支持HTML标签，必须少于2万字符，小于1M，且此处会去除JS,涉及图片url必须来源 "上传图文消息内的图片获取URL"接口获取。
        content_source_url: 图文消息的原文地址，即点击“阅读原文”后的URL。
        thumb_media_id: 图文消息的封面图片素材id（必须是永久MediaID）。
        thumb_url: 图文消息的封面图片URL。
        need_open_comment: 是否打开评论，0不打开(默认)，1打开。
        only_fans_can_comment: 是否粉丝才可评论，0所有人可评论(默认)，1粉丝才可评论。
        url: 草稿的临时链接。
        is_deleted: 该图文是否被删除。
        show_cover_pic: 是否展示封面图片。
    """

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
    thumb_url: Optional[str] = Field(None, description="图文消息的封面图片URL")
    need_open_comment: Optional[JSONNumber] = Field(
        None, description="是否打开评论，0不打开(默认)，1打开"
    )
    only_fans_can_comment: Optional[JSONNumber] = Field(
        None, description="是否粉丝才可评论，0所有人可评论(默认)，1粉丝才可评论"
    )
    url: Optional[str] = Field(None, description="草稿的临时链接")
    is_deleted: Optional[bool] = Field(None, description="该图文是否被删除")
    show_cover_pic: Optional[int] = Field(None, description="是否展示封面图片")


class FreePublishBatchGetItemContent(BaseResponse):
    """图文消息内容.

    Attributes:
        news_item: 图文内容列表。
    """

    news_item: Optional[list[FreePublishBatchGetItemContentNewsItem]] = Field(
        None, description="图文内容列表"
    )


class FreePublishBatchGetItem(BaseResponse):
    """图文消息条目.

    Attributes:
        article_id: 成功发布的图文消息id。
        content: 图文消息内容。
        update_time: 图文消息更新时间。
    """

    article_id: Optional[str] = Field(None, description="成功发布的图文消息id")
    content: Optional[FreePublishBatchGetItemContent] = Field(
        None, description="图文消息内容"
    )
    update_time: Optional[int] = Field(None, description="图文消息更新时间")


class FreePublishBatchGetResponse(BaseResponse):
    """分页获取已经成功发布的消息列表的响应数据.

    Attributes:
        total_count: 成功发布素材的总数。
        item_count: 本次调用获取的素材的数量。
        item: 图文消息条目列表。
    """

    total_count: Optional[int] = Field(None, description="成功发布素材的总数")
    item_count: Optional[int] = Field(None, description="本次调用获取的素材的数量")
    item: Optional[list[FreePublishBatchGetItem]] = Field(
        None, description="图文消息条目列表"
    )


class FreePublishGetArticleDetailItem(BaseResponse):
    """已发布图文的文章详情.

    Attributes:
        idx: 文章对应的编号。
        article_url: 图文的永久链接。
    """

    idx: Optional[JSONNumber] = Field(None, description="文章对应的编号")
    article_url: Optional[str] = Field(None, description="图文的永久链接")


class FreePublishGetArticleDetail(BaseResponse):
    """文章详情.

    Attributes:
        count: 当发布状态为0时（即成功）时，返回文章数量。
        item: 当发布状态为0时（即成功）时，返回文章详情。
    """

    count: Optional[int] = Field(
        None, description="当发布状态为0时（即成功）时，返回文章数量"
    )
    item: Optional[list[FreePublishGetArticleDetailItem]] = Field(
        None, description="当发布状态为0时（即成功）时，返回文章详情"
    )


class FreePublishGetResponse(BaseResponse):
    """根据发布任务 ID 查询状态和发布结果的响应数据.

    Attributes:
        publish_id: 发布任务id。
        publish_status: 发布状态(0:成功,1:发布中,2:原创失败,3:常规失败,4:平台审核不通过,5:成功后用户删除所有文章,6:成功后系统封禁所有文章)。
        article_id: 成功时的图文article_id。
        article_detail: 文章详情。
        fail_idx: 失败文章编号。
    """

    publish_id: Optional[str] = Field(None, description="发布任务id")
    publish_status: Optional[int] = Field(
        None,
        description="发布状态(0:成功,1:发布中,2:原创失败,3:常规失败,4:平台审核不通过,5:成功后用户删除所有文章,6:成功后系统封禁所有文章)",
    )
    article_id: Optional[str] = Field(None, description="成功时的图文article_id")
    article_detail: Optional[FreePublishGetArticleDetail] = Field(
        None, description="文章详情"
    )
    fail_idx: Optional[list[JSONNumber]] = Field(None, description="失败文章编号")


class FreePublishSubmitResponse(BaseResponse):
    """将指定草稿提交发布并获取发布任务 ID的响应数据.

    Attributes:
        publish_id: 发布任务的id。
        msg_data_id: 消息的数据ID。
    """

    publish_id: Optional[Union[int, str]] = Field(None, description="发布任务的id")
    msg_data_id: Optional[str] = Field(None, description="消息的数据ID")


class FreePublishGetArticleResponse(BaseResponse):
    """根据文章 ID 获取已发布的图文内容的响应数据.

    Attributes:
        news_item: 图文信息集合。
    """

    news_item: Optional[list[FreePublishBatchGetItemContentNewsItem]] = Field(
        None, description="图文信息集合"
    )


class FreePublishBatchGetRequest(BaseRequest):
    """分页获取已经成功发布的消息列表的请求参数.

    Attributes:
        offset: 从全部素材的该偏移位置开始返回，0表示从第一个素材返回。
        count: 返回素材的数量，取值在1到20之间。
        no_content: 1 表示不返回content字段，0表示正常返回，默认为0。
    """

    offset: int = Field(
        description="从全部素材的该偏移位置开始返回，0表示从第一个素材返回。"
    )
    count: int = Field(ge=1, le=20, description="返回素材的数量，取值在1到20之间。")
    no_content: Optional[int] = Field(
        0, description="1 表示不返回content字段，0表示正常返回，默认为0。"
    )


class FreePublishGetRequest(BaseRequest):
    """根据发布任务 ID 查询状态和发布结果的请求参数.

    Attributes:
        publish_id: 发布任务id。
    """

    publish_id: str = Field(description="发布任务id。")


class FreePublishSubmitRequest(BaseRequest):
    """将指定草稿提交发布并获取发布任务 ID的请求参数.

    Attributes:
        media_id: 要发布的草稿的media_id。
    """

    media_id: str = Field(description="要发布的草稿的media_id。")


class FreePublishDeleteRequest(BaseRequest):
    """删除已发布的文章的请求参数.

    Attributes:
        article_id: 成功发布时返回的 article_id。
        index: 要删除的文章在图文消息中的位置，第一篇编号为1，该字段不填或填0会删除全部文章。
    """

    article_id: str = Field(description="成功发布时返回的 article_id。")
    index: Optional[int] = Field(
        0,
        description="要删除的文章在图文消息中的位置，第一篇编号为1，该字段不填或填0会删除全部文章。",
    )


class FreePublishGetArticleRequest(BaseRequest):
    """根据文章 ID 获取已发布的图文内容的请求参数.

    Attributes:
        article_id: 要获取的草稿的article_id。
    """

    article_id: str = Field(description="要获取的草稿的article_id。")
