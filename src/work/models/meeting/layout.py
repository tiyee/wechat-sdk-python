"""企业微信会议布局的数据模型."""

from typing import Annotated, Optional

from pydantic import Field
from typing_extensions import Required, TypedDict

from ....core.models import JSONObject
from ....core.models import StatusResponse as StatusResponse


class AddBackgroundBody(TypedDict, total=False):
    """添加会议背景的 JSON 业务字段.

    Attributes:
        meeting_id: 会议 ID。协议字段为 meetingid。
        image_list: 图片列表。
        default_image_order: 默认图片顺序。
    """

    meeting_id: Required[Annotated[str, Field(alias="meetingid")]]
    image_list: Required[list[JSONObject]]
    default_image_order: int


class AddBackgroundResponse(StatusResponse):
    """添加会议背景的返回字段.

    Attributes:
        selected_background_id: 会议应用的背景 ID。
        background_list: 背景对象列表，详见Background。
    """

    selected_background_id: Optional[str] = Field(None, description="会议应用的背景 ID")
    background_list: Optional[list[JSONObject]] = Field(
        None, description="背景对象列表，详见Background"
    )


class AddBody(TypedDict, total=False):
    """添加会议基础布局的 JSON 业务字段.

    Attributes:
        meeting_id: 会议 ID。协议字段为 meetingid。
        layout_list: 布局列表。
        default_layout_order: 默认布局顺序。
    """

    meeting_id: Required[Annotated[str, Field(alias="meetingid")]]
    layout_list: Required[list[JSONObject]]
    default_layout_order: int


class AddResponse(StatusResponse):
    """添加会议基础布局的返回字段.

    Attributes:
        selected_layout_id: 会议应用的布局 ID。
        layout_list: 布局对象列表，详见**LayoutResponse。
    """

    selected_layout_id: Optional[str] = Field(None, description="会议应用的布局 ID")
    layout_list: Optional[list[JSONObject]] = Field(
        None, description="布局对象列表，详见**LayoutResponse"
    )


class BatchDeleteBackgroundBody(TypedDict, total=False):
    """批量删除会议背景的 JSON 业务字段.

    Attributes:
        meeting_id: 会议 ID。协议字段为 meetingid。
        background_id_list: 背景 ID 列表。
    """

    meeting_id: Required[Annotated[str, Field(alias="meetingid")]]
    background_id_list: Required[list[str]]


class DeleteBackgroundBody(TypedDict, total=False):
    """删除会议背景的 JSON 业务字段.

    Attributes:
        meeting_id: 会议 ID。协议字段为 meetingid。
        background_id: 背景 ID。
    """

    meeting_id: Required[Annotated[str, Field(alias="meetingid")]]
    background_id: Required[str]


class ListBackgroundBody(TypedDict, total=False):
    """获取会议背景列表的 JSON 业务字段.

    Attributes:
        meeting_id: 会议 ID。协议字段为 meetingid。
    """

    meeting_id: Required[Annotated[str, Field(alias="meetingid")]]


class ListBackgroundResponse(StatusResponse):
    """获取会议背景列表的返回字段.

    Attributes:
        selected_background_id: 会议应用的背景 ID。
        background_list: 背景对象列表，详见Background。
    """

    selected_background_id: Optional[str] = Field(None, description="会议应用的背景 ID")
    background_list: Optional[list[JSONObject]] = Field(
        None, description="背景对象列表，详见Background"
    )


class ListTemplateResponse(StatusResponse):
    """获取布局模板列表的返回字段.

    Attributes:
        layout_template_list: 布局模板对象列表。
    """

    layout_template_list: Optional[list[JSONObject]] = Field(
        None, description="布局模板对象列表"
    )


class SetDefaultBackgroundBody(TypedDict, total=False):
    """设置会议默认背景的 JSON 业务字段.

    Attributes:
        meeting_id: 会议 ID。协议字段为 meetingid。
        selected_background_id: 选中的背景 ID。
    """

    meeting_id: Required[Annotated[str, Field(alias="meetingid")]]
    selected_background_id: Required[str]


class SetDefaultBody(TypedDict, total=False):
    """设置会议默认布局的 JSON 业务字段.

    Attributes:
        meeting_id: 会议 ID。协议字段为 meetingid。
        selected_layout_id: 选中的布局 ID。
    """

    meeting_id: Required[Annotated[str, Field(alias="meetingid")]]
    selected_layout_id: Required[str]


class UpdateBody(TypedDict, total=False):
    """修改会议基础布局的 JSON 业务字段.

    Attributes:
        meeting_id: 会议 ID。协议字段为 meetingid。
        layout_id: 布局 ID。
        page_list: 页面列表。
        enable_set_default: 是否设为默认。
    """

    meeting_id: Required[Annotated[str, Field(alias="meetingid")]]
    layout_id: Required[str]
    page_list: Required[list[JSONObject]]
    enable_set_default: bool
