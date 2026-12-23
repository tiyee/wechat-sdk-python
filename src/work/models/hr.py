"""企业微信人事的数据模型."""

from typing import Annotated, Optional

from pydantic import AliasChoices, Field
from typing_extensions import Required, TypedDict

from ...core.models import BaseResponse, JSONObject, StatusResponse


class StaffFieldId(TypedDict, total=False):
    """员工字段标识.

    Attributes:
        field_id: 字段 ID。协议字段为 fieldid。
        sub_idx: 子项索引。
    """

    field_id: Required[Annotated[int, Field(alias="fieldid")]]
    sub_idx: int


class RemoveStaffGroup(TypedDict):
    """移除员工分组的参数.

    Attributes:
        group_type: 分组类型。
        sub_idx: 子项索引。
    """

    group_type: int
    sub_idx: int


class InsertStaffGroup(TypedDict, total=False):
    """新增员工分组的参数.

    Attributes:
        group_type: 分组类型。
        item: 条目。
    """

    group_type: Required[int]
    item: list[StaffFieldId]


class GetStaffInfoBody(TypedDict, total=False):
    """获取员工花名册信息的请求体.

    Attributes:
        user_id: 用户 ID，最小长度为 1。协议字段为 userid。
        get_all: 是否获取全部数据。
        field_ids: 字段 ID 列表。协议字段为 fieldids。
    """

    user_id: Required[Annotated[str, Field(alias="userid", min_length=1)]]
    get_all: bool
    field_ids: Annotated[list[StaffFieldId], Field(alias="fieldids")]


class UpdateStaffInfoBody(TypedDict, total=False):
    """更新员工花名册信息的请求体.

    Attributes:
        user_id: 用户 ID，最小长度为 1。协议字段为 userid。
        update_items: 更新条目。
        remove_items: 移除的条目。
        insert_items: 插入项列表。
    """

    user_id: Required[Annotated[str, Field(alias="userid", min_length=1)]]
    update_items: list[StaffFieldId]
    remove_items: list[RemoveStaffGroup]
    insert_items: list[InsertStaffGroup]


class StaffFieldOption(BaseResponse):
    """枚举字段的可选项条目.

    Attributes:
        id: 选项的枚举值。
        value: 选项显示文本。
    """

    id: int = Field(description="选项的枚举值")
    value: str = Field(description="选项显示文本")


class StaffField(BaseResponse):
    """组内字段配置条目.

    Attributes:
        field_id: 员工字段 ID。协议字段为 fieldid。
        field_name: 字段名称。
        field_type: 字段类型。
        value_type: 字段值类型。
        is_must: 是否必填。
        option_list: 枚举字段的可选项。
    """

    # The response example uses fieldid; the field table also lists field_id.
    field_id: int = Field(
        alias="fieldid",
        validation_alias=AliasChoices("fieldid", "field_id"),
        description="员工字段 ID",
    )
    field_name: str = Field(description="字段名称")
    field_type: int = Field(description="字段类型")
    value_type: int = Field(description="字段值类型")
    is_must: bool = Field(description="是否必填")
    option_list: Optional[list[StaffFieldOption]] = Field(
        None, description="枚举字段的可选项"
    )


class StaffFieldGroup(BaseResponse):
    """员工字段配置分组条目.

    Attributes:
        group_id: 字段组 ID。
        group_name: 字段组名称。
        field_list: 组内字段配置。
    """

    group_id: int = Field(description="字段组 ID")
    group_name: str = Field(description="字段组名称")
    field_list: list[StaffField] = Field(description="组内字段配置")


class StaffFieldsResponse(BaseResponse):
    """获取员工字段配置的响应数据.

    Attributes:
        group_list: 员工字段配置分组。
    """

    group_list: list[StaffFieldGroup] = Field(description="员工字段配置分组")


class GetStaffInfoResponse(StatusResponse):
    """获取员工花名册信息的返回字段.

    Attributes:
        field_info: 获取到的字段信息，参考字段信息说明。
    """

    field_info: list[JSONObject] = Field(
        description="获取到的字段信息，参考字段信息说明"
    )


class UpdateStaffInfoResponse(StatusResponse):
    """更新员工花名册信息的返回字段.

    Attributes:
        update_results: 更新字段的结果。
        remove_results: 删除字段组的结果。
        insert_result: 插入结果。
    """

    update_results: Optional[list[JSONObject]] = Field(
        None, description="更新字段的结果"
    )
    remove_results: Optional[list[JSONObject]] = Field(
        None, description="删除字段组的结果"
    )
    insert_result: Optional[list[JSONObject]] = Field(None, description="insert_result")
