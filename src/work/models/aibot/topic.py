from typing import Annotated, Optional

from pydantic import Field
from typing_extensions import Required, TypedDict

from wechat_sdk.core.models import JSONObject, JSONValue
from wechat_sdk.core.models import StatusResponse as StatusResponse


class EditBody(TypedDict, total=False):
    """编辑帖子/评论的 JSON 业务字段。"""

    topic_id: Required[str]
    post_id: Required[str]
    reply_id: str
    content: Required[str]
    inline_file_list: list[JSONObject]
    inline_mention_list: list[JSONObject]
    image_list: list[JSONObject]


class GetChatRecordBody(TypedDict, total=False):
    """获取聊天记录内容的 JSON 业务字段。"""

    chat_record_id: Required[str]
    topic_id: Required[str]
    post_id: Required[str]


class GetChatRecordResponse(StatusResponse):
    """获取聊天记录内容的返回字段。"""

    status: Optional[int] = Field(None, description="内容状态：0-完整内容")
    msg_type: Optional[str] = Field(
        None, alias="msgtype", description="固定为 `merged_msg"
    )
    merged_msg: Optional[JSONObject] = Field(None, description="聊天记录内容")


class GetPostListBody(TypedDict, total=False):
    """获取指定的帖子列表和内容的 JSON 业务字段。"""

    topic_id: Required[str]
    post_id_list: list[str]
    begin_time: JSONValue
    cursor: JSONValue
    end_time: JSONValue
    limit: JSONValue
    sort_type: JSONValue
    type: JSONValue


class GetPostListResponse(StatusResponse):
    """获取指定的帖子列表和内容的返回字段。"""

    post_list: JSONValue = Field(None, description="帖子详情列表")
    has_more: Optional[bool] = Field(None, description="是否有更多数据")
    next_cursor: Optional[str] = Field(None, description="下一页的游标")


class GetReplyListBody(TypedDict, total=False):
    """获取指定的评论列表和内容的 JSON 业务字段。"""

    topic_id: Required[str]
    post_id: Required[str]
    reply_id_list: list[str]
    begin_time: JSONValue
    cursor: JSONValue
    end_time: JSONValue
    limit: JSONValue
    sort_type: JSONValue
    type: JSONValue


class GetReplyListResponse(StatusResponse):
    """获取指定的评论列表和内容的返回字段。"""

    reply_list: JSONValue = Field(None, description="评论/回复详情列表")
    has_more: Optional[bool] = Field(None, description="是否有更多数据")
    next_cursor: Optional[str] = Field(None, description="下一页的游标")


class GetSearchResultBody(TypedDict, total=False):
    """获取搜索结果详情的 JSON 业务字段。"""

    job_id: Required[Annotated[str, Field(alias="jobid")]]
    topic_id: Required[str]
    cursor: str
    limit: int


class GetSearchResultResponse(StatusResponse):
    """获取搜索结果详情的返回字段。"""

    result_list: Optional[list[JSONObject]] = Field(None, description="命中的帖子列表")
    has_more: Optional[bool] = Field(None, description="是否有更多帖子")
    next_cursor: Optional[str] = Field(None, description="下一页的游标")


class GetTopicListBody(TypedDict, total=False):
    """获取频道列表的 JSON 业务字段。"""

    type: int
    topic_id_list: list[str]
    member_list: list[JSONValue]
    cursor: str
    limit: int


class GetTopicListResponse(StatusResponse):
    """获取频道列表的返回字段。"""

    topic_list: JSONValue = Field(None, description="频道详情列表")
    has_more: Optional[bool] = Field(
        None, description="是否有更多数据，`type`为 1 时有效"
    )
    next_cursor: Optional[str] = Field(
        None, description="下一页的游标，`type`为 1 时有效"
    )


class GetTopicMemberListBody(TypedDict, total=False):
    """获取频道成员列表的 JSON 业务字段。"""

    topic_id: Required[str]
    cursor: str
    limit: int


class GetTopicMemberListResponse(StatusResponse):
    """获取频道成员列表的返回字段。"""

    member_list: JSONValue = Field(None, description="成员列表")
    has_more: Optional[bool] = Field(None, description="是否有更多数据")
    next_cursor: Optional[str] = Field(None, description="下一页的游标")


class PostEmojiBody(TypedDict, total=False):
    """贴表情/取消贴表情的 JSON 业务字段。"""

    topic_id: Required[str]
    post_id: Required[str]
    reply_id: str
    emoji_type: Required[JSONValue]
    action: Required[JSONValue]


class RecallBody(TypedDict, total=False):
    """撤回帖子/评论的 JSON 业务字段。"""

    topic_id: Required[str]
    post_id: Required[str]
    reply_id: str


class SearchBody(TypedDict, total=False):
    """搜索频道列表的 JSON 业务字段。"""

    keyword_list: Required[list[str]]
    topic_id_list: list[str]
    topic_keyword_list: list[str]
    creator_list: list[JSONValue]
    member_list: list[JSONValue]
    begin_time: int
    end_time: int
    permission: int
    public_range: JSONObject
    cursor: str
    limit: int


class SearchResponse(StatusResponse):
    """搜索频道列表的返回字段。"""

    job_id: Optional[str] = Field(
        None, alias="jobid", description="搜索任务 ID，获取搜索结果详情时需传入"
    )
    topic_list: Optional[list[JSONObject]] = Field(None, description="命中的频道列表")
    has_more: Optional[bool] = Field(None, description="是否有更多频道")
    next_cursor: Optional[str] = Field(None, description="下一页的游标")


class SendPostBody(TypedDict, total=False):
    """发送帖子的 JSON 业务字段。"""

    topic_id: Required[str]
    content: Required[str]
    inline_file_list: list[JSONObject]
    inline_mention_list: list[JSONObject]
    image_list: list[JSONObject]
    feedback: JSONObject


class SendPostResponse(StatusResponse):
    """发送帖子的返回字段。"""

    post_id: Optional[str] = Field(None, description="帖子ID")


class SendReplyBody(TypedDict, total=False):
    """发送评论的 JSON 业务字段。"""

    topic_id: Required[str]
    post_id: Required[str]
    parent_reply_id: str
    content: Required[str]
    inline_file_list: list[JSONObject]
    inline_mention_list: list[JSONObject]
    image_list: list[JSONObject]
    feedback: JSONObject


class SendReplyResponse(StatusResponse):
    """发送评论的返回字段。"""

    reply_id: Optional[str] = Field(None, description="回复/评论ID")
