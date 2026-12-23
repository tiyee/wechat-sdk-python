"""企业微信会议高级布局的数据模型."""

from typing import Annotated, Optional

from pydantic import Field
from typing_extensions import Required, TypedDict

from ....core.models import JSONObject
from ....core.models import StatusResponse as StatusResponse


class AddBody(TypedDict, total=False):
    """添加会议高级布局的 JSON 业务字段.

    Attributes:
        meeting_id: 会议 ID。协议字段为 meetingid。
        layout_list: 布局列表。
    """

    meeting_id: Required[Annotated[str, Field(alias="meetingid")]]
    layout_list: Required[list[JSONObject]]


class AddResponse(StatusResponse):
    """添加会议高级布局的返回字段.

    Attributes:
        layout_list: 布局对象列表，详见**LayoutResponse。
    """

    layout_list: Optional[list[JSONObject]] = Field(
        None, description="布局对象列表，详见**LayoutResponse"
    )


class ApplyBody(TypedDict, total=False):
    """设置高级布局的 JSON 业务字段.

    Attributes:
        meeting_id: 会议 ID。协议字段为 meetingid。
        layout_id: 布局 ID。
        user_list: 用户列表。
    """

    meeting_id: Required[Annotated[str, Field(alias="meetingid")]]
    layout_id: Required[str]
    user_list: list[JSONObject]


class BatchDeleteBody(TypedDict, total=False):
    """批量删除布局的 JSON 业务字段.

    Attributes:
        meeting_id: 会议 ID。协议字段为 meetingid。
        layout_id_list: 布局 ID 列表。
    """

    meeting_id: Required[Annotated[str, Field(alias="meetingid")]]
    layout_id_list: Required[list[str]]


class GetUserLayoutBody(TypedDict, total=False):
    """获取用户布局的 JSON 业务字段.

    Attributes:
        meeting_id: 会议 ID。协议字段为 meetingid。
        tmp_open_id: 临时 OpenID。协议字段为 tmp_openid。
        instance_id: 实例 ID。
    """

    meeting_id: Required[Annotated[str, Field(alias="meetingid")]]
    tmp_open_id: Required[Annotated[str, Field(alias="tmp_openid")]]
    instance_id: Required[int]


class GetUserLayoutResponse(StatusResponse):
    """获取用户布局的返回字段.

    Attributes:
        selected_layout_id: 会议应用的布局 ID。
        layout_name: 布局名称。
        layout_type: 布局类型。
        page_list: 布局单页对象列表，详见**LayoutPage。
    """

    selected_layout_id: Optional[str] = Field(None, description="会议应用的布局 ID")
    layout_name: Optional[str] = Field(None, description="布局名称")
    layout_type: Optional[int] = Field(None, description="布局类型：")
    page_list: Optional[list[JSONObject]] = Field(
        None, description="布局单页对象列表，详见**LayoutPage"
    )


class ListBody(TypedDict, total=False):
    """获取会议布局列表的 JSON 业务字段.

    Attributes:
        meeting_id: 会议 ID。协议字段为 meetingid。
    """

    meeting_id: Required[Annotated[str, Field(alias="meetingid")]]


class ListResponse(StatusResponse):
    """获取会议布局列表的返回字段.

    Attributes:
        selected_layout_id: 会议应用的布局 ID。
        layout_list: 布局对象列表，详见**Layout。
    """

    selected_layout_id: Optional[str] = Field(None, description="会议应用的布局 ID")
    layout_list: Optional[list[JSONObject]] = Field(
        None, description="布局对象列表，详见**Layout"
    )


class UpdateBody(TypedDict, total=False):
    """修改会议高级布局的 JSON 业务字段.

    Attributes:
        meeting_id: 会议 ID。协议字段为 meetingid。
        layout_id: 布局 ID。
        layout_name: 布局名称。
        page_list: 页面列表。
    """

    meeting_id: Required[Annotated[str, Field(alias="meetingid")]]
    layout_id: Required[str]
    layout_name: str
    page_list: Required[list[JSONObject]]
