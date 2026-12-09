from typing import Annotated, Optional

from pydantic import Field
from typing_extensions import Required, TypedDict

from .....core.models import JSONObject, JSONValue
from .....core.models import StatusResponse as StatusResponse


class AddFieldGroupBody(TypedDict, total=False):
    """添加编组的 JSON 业务字段。"""

    doc_id: Required[Annotated[str, Field(alias="docid")]]
    sheet_id: Required[str]
    name: Required[str]
    children: list[JSONObject]


class AddFieldGroupResponse(StatusResponse):
    """添加编组的返回字段。"""

    field_group: Optional[JSONObject] = Field(None, description="编组")


class AddFieldsBody(TypedDict, total=False):
    """添加字段的 JSON 业务字段。"""

    doc_id: Required[Annotated[str, Field(alias="docid")]]
    sheet_id: Required[str]
    fields: Required[list[JSONObject]]


class AddFieldsResponse(StatusResponse):
    """添加字段的返回字段。"""

    fields: JSONValue = Field(None, description="字段详情")


class AddRecordsBody(TypedDict, total=False):
    """添加记录的 JSON 业务字段。"""

    doc_id: Required[Annotated[str, Field(alias="docid")]]
    sheet_id: Required[str]
    key_type: str
    records: Required[list[JSONObject]]


class AddRecordsResponse(StatusResponse):
    """添加记录的返回字段。"""

    records: JSONValue = Field(
        None, description="由添加成功的记录的具体内容组成的 JSON 数组"
    )


class AddSheetBody(TypedDict, total=False):
    """添加子表的 JSON 业务字段。"""

    doc_id: Required[Annotated[str, Field(alias="docid")]]
    properties: JSONObject


class AddSheetResponse(StatusResponse):
    """添加子表的返回字段。"""

    properties: Optional[JSONObject] = Field(None, description="智能表属性")


class AddViewBody(TypedDict, total=False):
    """添加视图的 JSON 业务字段。"""

    doc_id: Required[Annotated[str, Field(alias="docid")]]
    sheet_id: Required[str]
    view_title: Required[str]
    view_type: Required[str]
    property_gantt: JSONObject
    property_calendar: JSONObject


class AddViewResponse(StatusResponse):
    """添加视图的返回字段。"""

    view: JSONValue = Field(None, description="添加视图响应")


class DeleteFieldGroupsBody(TypedDict, total=False):
    """删除编组的 JSON 业务字段。"""

    doc_id: Required[Annotated[str, Field(alias="docid")]]
    sheet_id: Required[str]
    field_group_ids: Required[list[str]]


class DeleteFieldsBody(TypedDict, total=False):
    """删除字段的 JSON 业务字段。"""

    doc_id: Required[Annotated[str, Field(alias="docid")]]
    sheet_id: Required[str]
    field_ids: Required[list[str]]


class DeleteRecordsBody(TypedDict, total=False):
    """删除记录的 JSON 业务字段。"""

    doc_id: Required[Annotated[str, Field(alias="docid")]]
    sheet_id: Required[str]
    record_ids: Required[list[str]]


class DeleteSheetBody(TypedDict, total=False):
    """删除子表的 JSON 业务字段。"""

    doc_id: Required[Annotated[str, Field(alias="docid")]]
    sheet_id: Required[str]


class DeleteViewsBody(TypedDict, total=False):
    """删除视图的 JSON 业务字段。"""

    doc_id: Required[Annotated[str, Field(alias="docid")]]
    sheet_id: Required[str]
    view_ids: Required[list[str]]


class GetFieldGroupsBody(TypedDict, total=False):
    """获取编组的 JSON 业务字段。"""

    doc_id: Required[Annotated[str, Field(alias="docid")]]
    sheet_id: Required[str]
    offset: int
    limit: int


class GetFieldGroupsResponse(StatusResponse):
    """获取编组的返回字段。"""

    total: Optional[int] = Field(None, description="编组数量")
    has_more: Optional[bool] = Field(None, description="是否还有更多数据")
    next: Optional[int] = Field(None, description="下一偏移位置")
    field_groups: Optional[list[JSONObject]] = Field(None, description="编组列表")


class GetFieldsBody(TypedDict, total=False):
    """查询字段的 JSON 业务字段。"""

    doc_id: Required[Annotated[str, Field(alias="docid")]]
    sheet_id: Required[str]
    offset: int
    limit: int
    view_id: str
    field_ids: list[str]
    field_titles: list[str]


class GetFieldsResponse(StatusResponse):
    """查询字段的返回字段。"""

    total: JSONValue = Field(None, description="字段总数")
    fields: JSONValue = Field(None, description="字段详情")


class GetRecordsBody(TypedDict, total=False):
    """查询记录的 JSON 业务字段。"""

    doc_id: Required[Annotated[str, Field(alias="docid")]]
    sheet_id: Required[str]
    view_id: str
    record_ids: list[str]
    key_type: str
    field_titles: list[str]
    field_ids: list[str]
    sort: list[JSONObject]
    offset: int
    limit: int
    ver: int
    filter_spec: JSONObject
    need_formula_result: bool


class GetRecordsResponse(StatusResponse):
    """查询记录的返回字段。"""

    ver: Optional[int] = Field(None, description="版本号")


class GetSheetBody(TypedDict, total=False):
    """查询子表的 JSON 业务字段。"""

    doc_id: Required[Annotated[str, Field(alias="docid")]]
    sheet_id: str
    need_all_type_sheet: bool


class GetSheetResponse(StatusResponse):
    """查询子表的返回字段。"""

    sheet_list: JSONValue = Field(None, description="object\\[\\] 智能表信息")


class GetViewsBody(TypedDict, total=False):
    """查询视图的 JSON 业务字段。"""

    doc_id: Required[Annotated[str, Field(alias="docid")]]
    sheet_id: Required[str]
    view_ids: list[str]
    offset: int
    limit: int


class GetViewsResponse(StatusResponse):
    """查询视图的返回字段。"""

    total: Optional[int] = Field(None, description="符合筛选条件的视图总数")
    has_more: Optional[bool] = Field(None, description="是否还有更多项")
    next: Optional[int] = Field(None, description="下次下一个搜索结果的偏移量")
    views: JSONValue = Field(None, description="视图数据")


class UpdateFieldGroupBody(TypedDict, total=False):
    """更新编组的 JSON 业务字段。"""

    doc_id: Required[Annotated[str, Field(alias="docid")]]
    sheet_id: Required[str]
    field_group_id: Required[str]
    name: str
    children: list[JSONObject]


class UpdateFieldGroupResponse(StatusResponse):
    """更新编组的返回字段。"""

    field_group: JSONValue = Field(None, description="field_group")


class UpdateFieldsBody(TypedDict, total=False):
    """更新字段的 JSON 业务字段。"""

    doc_id: Required[Annotated[str, Field(alias="docid")]]
    sheet_id: Required[str]
    fields: Required[list[JSONObject]]


class UpdateFieldsResponse(StatusResponse):
    """更新字段的返回字段。"""

    fields: JSONValue = Field(None, description="字段详情")


class UpdateRecordsBody(TypedDict, total=False):
    """更新记录的 JSON 业务字段。"""

    doc_id: Required[Annotated[str, Field(alias="docid")]]
    sheet_id: Required[str]
    key_type: str
    records: Required[list[JSONObject]]


class UpdateRecordsResponse(StatusResponse):
    """更新记录的返回字段。"""

    records: JSONValue = Field(
        None, description="由更新成功的记录的具体内容组成的 JSON 数组"
    )


class UpdateSheetBody(TypedDict, total=False):
    """更新子表的 JSON 业务字段。"""

    doc_id: Required[Annotated[str, Field(alias="docid")]]
    properties: JSONObject


class UpdateViewBody(TypedDict, total=False):
    """更新视图的 JSON 业务字段。"""

    doc_id: Required[Annotated[str, Field(alias="docid")]]
    sheet_id: Required[str]
    view_id: Required[str]
    view_title: str
    property: JSONObject


class UpdateViewResponse(StatusResponse):
    """更新视图的返回字段。"""

    view: JSONValue = Field(None, description="更新成功的视图内容")


class WebhookResponse(StatusResponse):
    """通过 Webhook 添加或更新智能表格记录的返回字段。"""

    add_records: JSONValue = Field(
        None, description="由添加成功的记录的具体内容组成的 JSON 数组"
    )
    update_records: Optional[list[JSONObject]] = Field(None, description="已更新的记录")


class WebhookAddRecord(TypedDict):
    values: JSONObject


class WebhookUpdateRecord(WebhookAddRecord):
    record_id: str


class WebhookBody(TypedDict, total=False):
    add_records: list[WebhookAddRecord]
    update_records: list[WebhookUpdateRecord]
