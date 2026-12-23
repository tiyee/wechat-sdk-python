"""企业微信客服知识库的数据模型."""

from typing import Optional

from pydantic import Field
from typing_extensions import Required, TypedDict

from ....core.models import JSONObject
from ....core.models import StatusResponse as StatusResponse


class AddGroupBody(TypedDict, total=False):
    """添加分组的 JSON 业务字段.

    Attributes:
        name: 名称。
    """

    name: Required[str]


class AddIntentBody(TypedDict, total=False):
    """添加问答的 JSON 业务字段.

    Attributes:
        group_id: 分组 ID。
        question: 问题内容。
        similar_questions: 相似问题列表。
        answers: 答案列表。
    """

    group_id: Required[str]
    question: Required[JSONObject]
    similar_questions: JSONObject
    answers: Required[list[JSONObject]]


class AddIntentResponse(StatusResponse):
    """添加问答的返回字段.

    Attributes:
        intent_id: 问答ID。
    """

    intent_id: Optional[str] = Field(None, description="问答ID")


class DelGroupBody(TypedDict, total=False):
    """删除分组的 JSON 业务字段.

    Attributes:
        group_id: 分组 ID。
    """

    group_id: Required[str]


class DelIntentBody(TypedDict, total=False):
    """删除问答的 JSON 业务字段.

    Attributes:
        intent_id: 意图 ID。
    """

    intent_id: Required[str]


class ListGroupBody(TypedDict, total=False):
    """获取分组列表的 JSON 业务字段.

    Attributes:
        cursor: 分页游标。
        limit: 每页返回数量上限。
        group_id: 分组 ID。
    """

    cursor: str
    limit: int
    group_id: str


class ListGroupResponse(StatusResponse):
    """获取分组列表的返回字段.

    Attributes:
        next_cursor: 分页游标，再下次请求时填写以获取之后分页的记录。
        group_list: 分组列表。
    """

    next_cursor: Optional[str] = Field(
        None, description="分页游标，再下次请求时填写以获取之后分页的记录"
    )
    group_list: Optional[list[JSONObject]] = Field(None, description="分组列表")


class ListIntentBody(TypedDict, total=False):
    """获取问答列表的 JSON 业务字段.

    Attributes:
        cursor: 分页游标。
        limit: 每页返回数量上限。
        group_id: 分组 ID。
        intent_id: 意图 ID。
    """

    cursor: str
    limit: int
    group_id: str
    intent_id: str


class ListIntentResponse(StatusResponse):
    """获取问答列表的返回字段.

    Attributes:
        next_cursor: 分页游标，再下次请求时填写以获取之后分页的记录。
        has_more: 是否还有更多数据。
        intent_list: 问答摘要列表。
    """

    next_cursor: Optional[str] = Field(
        None, description="分页游标，再下次请求时填写以获取之后分页的记录"
    )
    has_more: Optional[int] = Field(None, description="是否还有更多数据")
    intent_list: Optional[list[JSONObject]] = Field(None, description="问答摘要列表")


class ModGroupBody(TypedDict, total=False):
    """修改分组的 JSON 业务字段.

    Attributes:
        group_id: 分组 ID。
        name: 名称。
    """

    group_id: Required[str]
    name: Required[str]


class ModIntentBody(TypedDict, total=False):
    """修改问答的 JSON 业务字段.

    Attributes:
        intent_id: 意图 ID。
        question: 问题内容。
        similar_questions: 相似问题列表。
        answers: 答案列表。
    """

    intent_id: Required[str]
    question: JSONObject
    similar_questions: JSONObject
    answers: list[JSONObject]
