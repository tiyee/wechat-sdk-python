from typing import Annotated, Optional

from pydantic import Field
from typing_extensions import Required, TypedDict

from wechat_sdk.core.models import JSONObject
from wechat_sdk.core.models import StatusResponse as StatusResponse


class AddBackgroundBody(TypedDict, total=False):
    """添加会议背景的 JSON 业务字段。"""

    meeting_id: Required[Annotated[str, Field(alias="meetingid")]]
    image_list: Required[list[JSONObject]]
    default_image_order: int


class AddBackgroundResponse(StatusResponse):
    """添加会议背景的返回字段。"""

    selected_background_id: Optional[str] = Field(None, description="会议应用的背景 ID")
    background_list: Optional[list[JSONObject]] = Field(
        None, description="背景对象列表，详见Background"
    )


class AddBody(TypedDict, total=False):
    """添加会议基础布局的 JSON 业务字段。"""

    meeting_id: Required[Annotated[str, Field(alias="meetingid")]]
    layout_list: Required[list[JSONObject]]
    default_layout_order: int


class AddResponse(StatusResponse):
    """添加会议基础布局的返回字段。"""

    selected_layout_id: Optional[str] = Field(None, description="会议应用的布局 ID")
    layout_list: Optional[list[JSONObject]] = Field(
        None, description="布局对象列表，详见**LayoutResponse"
    )


class BatchDeleteBackgroundBody(TypedDict, total=False):
    """批量删除会议背景的 JSON 业务字段。"""

    meeting_id: Required[Annotated[str, Field(alias="meetingid")]]
    background_id_list: Required[list[str]]


class DeleteBackgroundBody(TypedDict, total=False):
    """删除会议背景的 JSON 业务字段。"""

    meeting_id: Required[Annotated[str, Field(alias="meetingid")]]
    background_id: Required[str]


class ListBackgroundBody(TypedDict, total=False):
    """获取会议背景列表的 JSON 业务字段。"""

    meeting_id: Required[Annotated[str, Field(alias="meetingid")]]


class ListBackgroundResponse(StatusResponse):
    """获取会议背景列表的返回字段。"""

    selected_background_id: Optional[str] = Field(None, description="会议应用的背景 ID")
    background_list: Optional[list[JSONObject]] = Field(
        None, description="背景对象列表，详见Background"
    )


class ListTemplateResponse(StatusResponse):
    """获取布局模板列表的返回字段。"""

    layout_template_list: Optional[list[JSONObject]] = Field(
        None, description="布局模板对象列表"
    )


class SetDefaultBackgroundBody(TypedDict, total=False):
    """设置会议默认背景的 JSON 业务字段。"""

    meeting_id: Required[Annotated[str, Field(alias="meetingid")]]
    selected_background_id: Required[str]


class SetDefaultBody(TypedDict, total=False):
    """设置会议默认布局的 JSON 业务字段。"""

    meeting_id: Required[Annotated[str, Field(alias="meetingid")]]
    selected_layout_id: Required[str]


class UpdateBody(TypedDict, total=False):
    """修改会议基础布局的 JSON 业务字段。"""

    meeting_id: Required[Annotated[str, Field(alias="meetingid")]]
    layout_id: Required[str]
    page_list: Required[list[JSONObject]]
    enable_set_default: bool
