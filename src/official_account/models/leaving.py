"""公众号留言的数据模型."""

from typing import Optional

from pydantic import Field

from ...core.models import BaseRequest, BaseResponse
from ...core.models import StatusResponse as StatusResponse


class ListCommentCommentReply(BaseResponse):
    """回复信息.

    Attributes:
        content: 回复内容。
        create_time: 回复时间。
    """

    content: Optional[str] = Field(None, description="回复内容")
    create_time: Optional[int] = Field(None, description="回复时间")


class ListCommentComment(BaseResponse):
    """评论条目.

    Attributes:
        user_comment_id: 用户评论id。
        create_time: 评论时间。
        content: 评论内容。
        comment_type: 是否精选评论，0为即非精选，1为true，即精选。
        open_id: openid，用户如果用非微信身份评论，不返回openid。
        reply: 回复信息。
    """

    user_comment_id: Optional[int] = Field(None, description="用户评论id")
    create_time: Optional[int] = Field(None, description="评论时间")
    content: Optional[str] = Field(None, description="评论内容")
    comment_type: Optional[int] = Field(
        None, description="是否精选评论，0为即非精选，1为true，即精选"
    )
    open_id: Optional[str] = Field(
        None,
        alias="openid",
        description="openid，用户如果用非微信身份评论，不返回openid",
    )
    reply: Optional[ListCommentCommentReply] = Field(None, description="回复信息")


class ListCommentResponse(BaseResponse):
    """分页查询指定群发文章的留言的响应数据.

    Attributes:
        comment: 评论列表。
        total: 评论总数。
    """

    comment: Optional[list[ListCommentComment]] = Field(None, description="评论列表")
    total: Optional[int] = Field(None, description="评论总数")


class CloseCommentRequest(BaseRequest):
    """关闭指定群发文章的留言功能的请求参数.

    Attributes:
        msg_data_id: 群发返回的msg_data_id。
        index: 多图文时，用来指定第几篇图文，从0开始，不带默认操作该msg_data_id的第一篇图文。
    """

    msg_data_id: int = Field(description="群发返回的msg_data_id。")
    index: Optional[int] = Field(
        0,
        ge=0,
        description="多图文时，用来指定第几篇图文，从0开始，不带默认操作该msg_data_id的第一篇图文。",
    )


class DelCommentRequest(BaseRequest):
    """删除指定文章中的一条留言的请求参数.

    Attributes:
        msg_data_id: 群发返回的msg_data_id。
        index: 多图文时，用来指定第几篇图文，从0开始，不带默认操作该msg_data_id的第一篇图文。
        user_comment_id: 评论id。
    """

    msg_data_id: int = Field(description="群发返回的msg_data_id。")
    index: Optional[int] = Field(
        0,
        ge=0,
        description="多图文时，用来指定第几篇图文，从0开始，不带默认操作该msg_data_id的第一篇图文。",
    )
    user_comment_id: int = Field(description="评论id。")


class DelReplyCommentRequest(BaseRequest):
    """删除公众号对指定留言的回复的请求参数.

    Attributes:
        msg_data_id: 群发返回的msg_data_id。
        index: 多图文时，用来指定第几篇图文，从0开始，不带默认操作该msg_data_id的第一篇图文。
        user_comment_id: 评论id。
    """

    msg_data_id: int = Field(description="群发返回的msg_data_id。")
    index: Optional[int] = Field(
        0,
        ge=0,
        description="多图文时，用来指定第几篇图文，从0开始，不带默认操作该msg_data_id的第一篇图文。",
    )
    user_comment_id: int = Field(description="评论id。")


class ElectCommentRequest(BaseRequest):
    """将指定文章中的一条留言设为精选的请求参数.

    Attributes:
        msg_data_id: 群发返回的msg_data_id。
        index: 多图文时，用来指定第几篇图文，从0开始，不带默认操作该msg_data_id的第一篇图文。
        user_comment_id: 用户评论id。
    """

    msg_data_id: int = Field(description="群发返回的msg_data_id。")
    index: Optional[int] = Field(
        0,
        ge=0,
        description="多图文时，用来指定第几篇图文，从0开始，不带默认操作该msg_data_id的第一篇图文。",
    )
    user_comment_id: int = Field(description="用户评论id。")


class ListCommentRequest(BaseRequest):
    """分页查询指定群发文章的留言的请求参数.

    Attributes:
        msg_data_id: 群发返回的msg_data_id。
        index: 多图文时，用来指定第几篇图文，从0开始，不带默认返回该msg_data_id的第一篇图文。
        begin: 起始位置。
        count: 获取数目（>=50会被拒绝）。
        type: type=0 普通评论&精选评论 type=1 普通评论 type=2 精选评论。
    """

    msg_data_id: int = Field(description="群发返回的msg_data_id。")
    index: Optional[int] = Field(
        0,
        ge=0,
        description="多图文时，用来指定第几篇图文，从0开始，不带默认返回该msg_data_id的第一篇图文。",
    )
    begin: int = Field(description="起始位置。")
    count: int = Field(lt=50, description="获取数目（>=50会被拒绝）。")
    type: int = Field(
        description="type=0 普通评论&精选评论 type=1 普通评论 type=2 精选评论。"
    )


class OpenArticleCommentRequest(BaseRequest):
    """开启指定群发文章的留言功能的请求参数.

    Attributes:
        msg_data_id: 群发返回的msg_data_id。
        index: 多图文时，用来指定第几篇图文，从0开始，不带默认操作该msg_data_id的第一篇图文。
    """

    msg_data_id: int = Field(description="群发返回的msg_data_id。")
    index: Optional[int] = Field(
        0,
        ge=0,
        description="多图文时，用来指定第几篇图文，从0开始，不带默认操作该msg_data_id的第一篇图文。",
    )


class ReplyCommentRequest(BaseRequest):
    """以公众号身份回复指定文章中的留言的请求参数.

    Attributes:
        msg_data_id: 群发返回的msg_data_id。
        index: 多图文时，用来指定第几篇图文，从0开始，不带默认操作该msg_data_id的第一篇图文。
        user_comment_id: 评论id。
        content: 回复内容。
    """

    msg_data_id: int = Field(description="群发返回的msg_data_id。")
    index: Optional[int] = Field(
        0,
        ge=0,
        description="多图文时，用来指定第几篇图文，从0开始，不带默认操作该msg_data_id的第一篇图文。",
    )
    user_comment_id: int = Field(description="评论id。")
    content: str = Field(description="回复内容。")


class UnelectCommentRequest(BaseRequest):
    """取消指定留言的精选状态的请求参数.

    Attributes:
        msg_data_id: 群发返回的msg_data_id。
        index: 多图文时，用来指定第几篇图文，从0开始，不带默认操作该msg_data_id的第一篇图文。
        user_comment_id: 用户评论id。
    """

    msg_data_id: int = Field(description="群发返回的msg_data_id。")
    index: Optional[int] = Field(
        0,
        ge=0,
        description="多图文时，用来指定第几篇图文，从0开始，不带默认操作该msg_data_id的第一篇图文。",
    )
    user_comment_id: int = Field(description="用户评论id。")
