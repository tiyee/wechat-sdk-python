from typing import Optional

from pydantic import AliasChoices, Field

from wechat_sdk.core.models import BaseResponse, JSONObject, StatusResponse


class StaffFieldOption(BaseResponse):
    id: int = Field(description="选项的枚举值")
    value: str = Field(description="选项显示文本")


class StaffField(BaseResponse):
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
    group_id: int = Field(description="字段组 ID")
    group_name: str = Field(description="字段组名称")
    field_list: list[StaffField] = Field(description="组内字段配置")


class StaffFieldsResponse(BaseResponse):
    group_list: list[StaffFieldGroup] = Field(description="员工字段配置分组")


class GetStaffInfoResponse(StatusResponse):
    """获取员工花名册信息的返回字段。"""

    field_info: list[JSONObject] = Field(
        description="获取到的字段信息，参考字段信息说明"
    )


class UpdateStaffInfoResponse(StatusResponse):
    """更新员工花名册信息的返回字段。"""

    update_results: Optional[list[JSONObject]] = Field(
        None, description="更新字段的结果"
    )
    remove_results: Optional[list[JSONObject]] = Field(
        None, description="删除字段组的结果"
    )
    insert_result: Optional[list[JSONObject]] = Field(None, description="insert_result")
