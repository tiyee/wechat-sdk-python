from typing import Annotated, Optional

from pydantic import Field
from typing_extensions import Required, TypedDict

from wechat_sdk.core.models import JSONObject
from wechat_sdk.core.models import StatusResponse as StatusResponse


class CreateThemeBody(TypedDict, total=False):
    """创建会议投票主题的 JSON 业务字段。"""

    operator_user_id: Required[Annotated[str, Field(alias="operator_userid")]]
    instance_id: Required[int]
    meeting_id: Required[Annotated[str, Field(alias="meetingid")]]
    poll_topic: Required[str]
    poll_desc: Required[str]
    is_anony: int
    poll_questions: Required[list[JSONObject]]


class CreateThemeResponse(StatusResponse):
    """创建会议投票主题的返回字段。"""

    poll_theme_id: Optional[str] = Field(None, description="投票主题 ID")


class DeleteBody(TypedDict, total=False):
    """删除会议投票的 JSON 业务字段。"""

    operator_user_id: Required[Annotated[str, Field(alias="operator_userid")]]
    instance_id: Required[int]
    meeting_id: Required[Annotated[str, Field(alias="meetingid")]]
    poll_theme_id: str
    poll_id: str


class FinishBody(TypedDict, total=False):
    """结束会议投票的 JSON 业务字段。"""

    operator_user_id: Required[Annotated[str, Field(alias="operator_userid")]]
    instance_id: Required[int]
    meeting_id: Required[Annotated[str, Field(alias="meetingid")]]
    poll_theme_id: Required[str]
    poll_id: Required[str]


class GetPollDetailBody(TypedDict, total=False):
    """获取会议投票详情的 JSON 业务字段。"""

    operator_user_id: Required[Annotated[str, Field(alias="operator_userid")]]
    instance_id: Required[int]
    meeting_id: Required[Annotated[str, Field(alias="meetingid")]]
    poll_id: Required[str]


class GetPollDetailResponse(StatusResponse):
    """获取会议投票详情的返回字段。"""

    poll_theme_id: Optional[str] = Field(None, description="投票主题id")
    poll_topic: Optional[str] = Field(None, description="投票主题")
    poll_desc: Optional[str] = Field(None, description="投票描述")
    is_anony: Optional[int] = Field(None, description="是否匿名")
    status: Optional[int] = Field(None, description="投票状态")
    is_shared: Optional[int] = Field(None, description="是否共享")
    vote_total_num: Optional[int] = Field(None, description="投票人数")
    poll_question_data: Optional[list[JSONObject]] = Field(
        None, description="投票结果数组"
    )


class GetPollListBody(TypedDict, total=False):
    """获取会议投票列表的 JSON 业务字段。"""

    operator_user_id: Required[Annotated[str, Field(alias="operator_userid")]]
    instance_id: Required[int]
    meeting_id: Required[Annotated[str, Field(alias="meetingid")]]


class GetPollListResponse(StatusResponse):
    """获取会议投票列表的返回字段。"""

    polls_theme_info: Optional[list[JSONObject]] = Field(
        None, description="投票主题信息列表，详见PollThemeInfo"
    )


class GetThemeInfoBody(TypedDict, total=False):
    """获取会议投票主题信息的 JSON 业务字段。"""

    operator_user_id: Required[Annotated[str, Field(alias="operator_userid")]]
    instance_id: Required[int]
    meeting_id: Annotated[str, Field(alias="meetingid")]
    poll_theme_id: Required[str]


class GetThemeInfoResponse(StatusResponse):
    """获取会议投票主题信息的返回字段。"""

    poll_topic: Optional[str] = Field(None, description="投票主题")
    poll_desc: Optional[str] = Field(None, description="投票描述")
    is_anony: Optional[int] = Field(None, description="是否匿名")
    poll_question_data: Optional[list[JSONObject]] = Field(
        None, description="投票问题数组，详见Question"
    )


class StartBody(TypedDict, total=False):
    """发起会议投票的 JSON 业务字段。"""

    operator_user_id: Required[Annotated[str, Field(alias="operator_userid")]]
    instance_id: Required[int]
    meeting_id: Required[Annotated[str, Field(alias="meetingid")]]
    poll_theme_id: Required[str]


class StartResponse(StatusResponse):
    """发起会议投票的返回字段。"""

    poll_id: Optional[str] = Field(None, description="投票ID")


class UpdateThemeBody(TypedDict, total=False):
    """修改会议投票主题的 JSON 业务字段。"""

    operator_user_id: Required[Annotated[str, Field(alias="operator_userid")]]
    instance_id: Required[int]
    meeting_id: Required[Annotated[str, Field(alias="meetingid")]]
    poll_theme_id: Required[str]
    poll_topic: Required[str]
    poll_desc: Required[str]
    is_anony: int
    poll_questions: Required[list[JSONObject]]
