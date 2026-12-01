from typing import Optional

from pydantic import Field

from wechat_sdk.core.models import BaseRequest, BaseResponse
from wechat_sdk.core.models import StatusResponse as StatusResponse


class ListCommentCommentReply(BaseResponse):
    content: Optional[str] = Field(None, description="回复内容")
    create_time: Optional[int] = Field(None, description="回复时间")


class ListCommentComment(BaseResponse):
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
    comment: Optional[list[ListCommentComment]] = Field(None, description="评论列表")
    total: Optional[int] = Field(None, description="评论总数")


class CloseCommentRequest(BaseRequest):
    msg_data_id: int = Field(description="群发返回的msg_data_id。")
    index: Optional[int] = Field(
        0,
        ge=0,
        description="多图文时，用来指定第几篇图文，从0开始，不带默认操作该msg_data_id的第一篇图文。",
    )


class DelCommentRequest(BaseRequest):
    msg_data_id: int = Field(description="群发返回的msg_data_id。")
    index: Optional[int] = Field(
        0,
        ge=0,
        description="多图文时，用来指定第几篇图文，从0开始，不带默认操作该msg_data_id的第一篇图文。",
    )
    user_comment_id: int = Field(description="评论id。")


class DelReplyCommentRequest(BaseRequest):
    msg_data_id: int = Field(description="群发返回的msg_data_id。")
    index: Optional[int] = Field(
        0,
        ge=0,
        description="多图文时，用来指定第几篇图文，从0开始，不带默认操作该msg_data_id的第一篇图文。",
    )
    user_comment_id: int = Field(description="评论id。")


class ElectCommentRequest(BaseRequest):
    msg_data_id: int = Field(description="群发返回的msg_data_id。")
    index: Optional[int] = Field(
        0,
        ge=0,
        description="多图文时，用来指定第几篇图文，从0开始，不带默认操作该msg_data_id的第一篇图文。",
    )
    user_comment_id: int = Field(description="用户评论id。")


class ListCommentRequest(BaseRequest):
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
    msg_data_id: int = Field(description="群发返回的msg_data_id。")
    index: Optional[int] = Field(
        0,
        ge=0,
        description="多图文时，用来指定第几篇图文，从0开始，不带默认操作该msg_data_id的第一篇图文。",
    )


class ReplyCommentRequest(BaseRequest):
    msg_data_id: int = Field(description="群发返回的msg_data_id。")
    index: Optional[int] = Field(
        0,
        ge=0,
        description="多图文时，用来指定第几篇图文，从0开始，不带默认操作该msg_data_id的第一篇图文。",
    )
    user_comment_id: int = Field(description="评论id。")
    content: str = Field(description="回复内容。")


class UnelectCommentRequest(BaseRequest):
    msg_data_id: int = Field(description="群发返回的msg_data_id。")
    index: Optional[int] = Field(
        0,
        ge=0,
        description="多图文时，用来指定第几篇图文，从0开始，不带默认操作该msg_data_id的第一篇图文。",
    )
    user_comment_id: int = Field(description="用户评论id。")
