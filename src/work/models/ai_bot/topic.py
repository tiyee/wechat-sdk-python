"""企业微信智能机器人话题的数据模型."""

from typing import Annotated, Optional

from pydantic import Field
from typing_extensions import Required, TypedDict

from ....core.models import JSONObject, JSONValue
from ....core.models import StatusResponse as StatusResponse


class EditBody(TypedDict, total=False):
    """编辑帖子/评论的 JSON 业务字段.

    Attributes:
        topic_id: 主题 ID。
        post_id: 岗位 ID。
        reply_id: 回复 ID。
        content: 正文内容。
        inline_file_list: 内嵌文件列表。
        inline_mention_list: 内嵌提及列表。
        image_list: 图片列表。
    """

    topic_id: Required[str]
    post_id: Required[str]
    reply_id: str
    content: Required[str]
    inline_file_list: list[JSONObject]
    inline_mention_list: list[JSONObject]
    image_list: list[JSONObject]


class GetChatRecordBody(TypedDict, total=False):
    """获取聊天记录内容的 JSON 业务字段.

    Attributes:
        chat_record_id: 聊天记录 ID。
        topic_id: 主题 ID。
        post_id: 岗位 ID。
    """

    chat_record_id: Required[str]
    topic_id: Required[str]
    post_id: Required[str]


class GetChatRecordResponse(StatusResponse):
    """获取聊天记录内容的返回字段.

    Attributes:
        status: 内容状态：0-完整内容。
        msg_type: 固定为 `merged_msg。协议字段为 msgtype。
        merged_msg: 聊天记录内容。
    """

    status: Optional[int] = Field(None, description="内容状态：0-完整内容")
    msg_type: Optional[str] = Field(
        None, alias="msgtype", description="固定为 `merged_msg"
    )
    merged_msg: Optional[JSONObject] = Field(None, description="聊天记录内容")


class GetPostListBody(TypedDict, total=False):
    """获取指定的帖子列表和内容的 JSON 业务字段.

    Attributes:
        topic_id: 主题 ID。
        post_id_list: 岗位 ID 列表。
        begin_time: 开始时间。
        cursor: 分页游标。
        end_time: 结束时间。
        limit: 每页返回数量上限，最大值为 50。
        sort_type: 排序类型。
        type: 类型。
    """

    topic_id: Required[str]
    post_id_list: list[str]
    begin_time: int
    cursor: str
    end_time: int
    limit: Annotated[int, Field(le=50)]
    sort_type: int
    type: int


class GetPostListResponse(StatusResponse):
    """获取指定的帖子列表和内容的返回字段.

    Attributes:
        post_list: 帖子详情列表。
        has_more: 是否还有下一页。
        next_cursor: 下一页的游标。
    """

    post_list: JSONValue = Field(None, description="帖子详情列表")
    has_more: Optional[bool] = Field(None, description="是否有更多数据")
    next_cursor: Optional[str] = Field(None, description="下一页的游标")


class GetReplyListBody(TypedDict, total=False):
    """获取指定的评论列表和内容的 JSON 业务字段.

    Attributes:
        topic_id: 主题 ID。
        post_id: 岗位 ID。
        reply_id_list: 回复 ID 列表。
        begin_time: 开始时间。
        cursor: 分页游标。
        end_time: 结束时间。
        limit: 每页返回数量上限，最大值为 50。
        sort_type: 排序类型。
        type: 类型。
    """

    topic_id: Required[str]
    post_id: Required[str]
    reply_id_list: list[str]
    begin_time: int
    cursor: str
    end_time: int
    limit: Annotated[int, Field(le=50)]
    sort_type: int
    type: int


class GetReplyListResponse(StatusResponse):
    """获取指定的评论列表和内容的返回字段.

    Attributes:
        reply_list: 评论/回复详情列表。
        has_more: 是否还有下一页。
        next_cursor: 下一页的游标。
    """

    reply_list: JSONValue = Field(None, description="评论/回复详情列表")
    has_more: Optional[bool] = Field(None, description="是否有更多数据")
    next_cursor: Optional[str] = Field(None, description="下一页的游标")


class GetSearchResultBody(TypedDict, total=False):
    """获取搜索结果详情的 JSON 业务字段.

    Attributes:
        job_id: 任务 ID。协议字段为 jobid。
        topic_id: 主题 ID。
        cursor: 分页游标。
        limit: 每页返回数量上限。
    """

    job_id: Required[Annotated[str, Field(alias="jobid")]]
    topic_id: Required[str]
    cursor: str
    limit: int


class GetSearchResultResponse(StatusResponse):
    """获取搜索结果详情的返回字段.

    Attributes:
        result_list: 命中的帖子列表。
        has_more: 是否还有下一页。
        next_cursor: 下一页的游标。
    """

    result_list: Optional[list[JSONObject]] = Field(None, description="命中的帖子列表")
    has_more: Optional[bool] = Field(None, description="是否有更多帖子")
    next_cursor: Optional[str] = Field(None, description="下一页的游标")


class GetTopicListBody(TypedDict, total=False):
    """获取频道列表的 JSON 业务字段.

    Attributes:
        type: 类型。
        topic_id_list: 主题 ID 列表。
        member_list: 成员列表。
        cursor: 分页游标。
        limit: 每页返回数量上限。
    """

    type: int
    topic_id_list: list[str]
    member_list: list[JSONObject]
    cursor: str
    limit: int


class GetTopicListResponse(StatusResponse):
    """获取频道列表的返回字段.

    Attributes:
        topic_list: 频道详情列表。
        has_more: 是否有更多数据，`type`为 1 时有效。
        next_cursor: 下一页的游标，`type`为 1 时有效。
    """

    topic_list: JSONValue = Field(None, description="频道详情列表")
    has_more: Optional[bool] = Field(
        None, description="是否有更多数据，`type`为 1 时有效"
    )
    next_cursor: Optional[str] = Field(
        None, description="下一页的游标，`type`为 1 时有效"
    )


class GetTopicMemberListBody(TypedDict, total=False):
    """获取频道成员列表的 JSON 业务字段.

    Attributes:
        topic_id: 主题 ID。
        cursor: 分页游标。
        limit: 每页返回数量上限。
    """

    topic_id: Required[str]
    cursor: str
    limit: int


class GetTopicMemberListResponse(StatusResponse):
    """获取频道成员列表的返回字段.

    Attributes:
        member_list: 成员列表。
        has_more: 是否还有下一页。
        next_cursor: 下一页的游标。
    """

    member_list: JSONValue = Field(None, description="成员列表")
    has_more: Optional[bool] = Field(None, description="是否有更多数据")
    next_cursor: Optional[str] = Field(None, description="下一页的游标")


class PostEmojiBody(TypedDict, total=False):
    """贴表情/取消贴表情的 JSON 业务字段.

    Attributes:
        topic_id: 主题 ID。
        post_id: 岗位 ID。
        reply_id: 回复 ID。
        emoji_type: 表情类型。
        action: 操作。
    """

    topic_id: Required[str]
    post_id: Required[str]
    reply_id: str
    emoji_type: Required[int]
    action: Required[int]


class RecallBody(TypedDict, total=False):
    """撤回帖子/评论的 JSON 业务字段.

    Attributes:
        topic_id: 主题 ID。
        post_id: 岗位 ID。
        reply_id: 回复 ID。
    """

    topic_id: Required[str]
    post_id: Required[str]
    reply_id: str


class SearchBody(TypedDict, total=False):
    """搜索频道列表的 JSON 业务字段.

    Attributes:
        keyword_list: 关键词列表。
        topic_id_list: 主题 ID 列表。
        topic_keyword_list: 主题关键词列表。
        creator_list: 创建人列表。
        member_list: 成员列表。
        begin_time: 开始时间。
        end_time: 结束时间。
        permission: 权限。
        public_range: 公开范围。
        cursor: 分页游标。
        limit: 每页返回数量上限。
    """

    keyword_list: Required[list[str]]
    topic_id_list: list[str]
    topic_keyword_list: list[str]
    creator_list: list[JSONObject]
    member_list: list[JSONObject]
    begin_time: int
    end_time: int
    permission: int
    public_range: JSONObject
    cursor: str
    limit: int


class SearchResponse(StatusResponse):
    """搜索频道列表的返回字段.

    Attributes:
        job_id: 搜索任务 ID，获取搜索结果详情时需传入。协议字段为 jobid。
        topic_list: 命中的频道列表。
        has_more: 是否还有下一页。
        next_cursor: 下一页的游标。
    """

    job_id: Optional[str] = Field(
        None, alias="jobid", description="搜索任务 ID，获取搜索结果详情时需传入"
    )
    topic_list: Optional[list[JSONObject]] = Field(None, description="命中的频道列表")
    has_more: Optional[bool] = Field(None, description="是否有更多频道")
    next_cursor: Optional[str] = Field(None, description="下一页的游标")


class SendPostBody(TypedDict, total=False):
    """发送帖子的 JSON 业务字段.

    Attributes:
        topic_id: 主题 ID。
        content: 正文内容。
        inline_file_list: 内嵌文件列表。
        inline_mention_list: 内嵌提及列表。
        image_list: 图片列表。
        feedback: 反馈信息。
    """

    topic_id: Required[str]
    content: Required[str]
    inline_file_list: list[JSONObject]
    inline_mention_list: list[JSONObject]
    image_list: list[JSONObject]
    feedback: JSONObject


class SendPostResponse(StatusResponse):
    """发送帖子的返回字段.

    Attributes:
        post_id: 帖子ID。
    """

    post_id: Optional[str] = Field(None, description="帖子ID")


class SendReplyBody(TypedDict, total=False):
    """发送评论的 JSON 业务字段.

    Attributes:
        topic_id: 主题 ID。
        post_id: 岗位 ID。
        parent_reply_id: 父回复 ID。
        content: 正文内容。
        inline_file_list: 内嵌文件列表。
        inline_mention_list: 内嵌提及列表。
        image_list: 图片列表。
        feedback: 反馈信息。
    """

    topic_id: Required[str]
    post_id: Required[str]
    parent_reply_id: str
    content: Required[str]
    inline_file_list: list[JSONObject]
    inline_mention_list: list[JSONObject]
    image_list: list[JSONObject]
    feedback: JSONObject


class SendReplyResponse(StatusResponse):
    """发送评论的返回字段.

    Attributes:
        reply_id: 回复/评论ID。
    """

    reply_id: Optional[str] = Field(None, description="回复/评论ID")
