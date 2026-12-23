"""企业微信微文档智能表格的数据模型."""

from typing import Annotated, Optional

from pydantic import Field
from typing_extensions import Required, TypedDict

from .....core.models import JSONObject, JSONValue
from .....core.models import StatusResponse as StatusResponse


class AddFieldGroupBody(TypedDict, total=False):
    """添加编组的 JSON 业务字段.

    Attributes:
        doc_id: 文档 ID。协议字段为 docid。
        sheet_id: 工作表 ID。
        name: 名称。
        children: 子项。
    """

    doc_id: Required[Annotated[str, Field(alias="docid")]]
    sheet_id: Required[str]
    name: Required[str]
    children: list[JSONObject]


class AddFieldGroupResponse(StatusResponse):
    """添加编组的返回字段.

    Attributes:
        field_group: 编组。
    """

    field_group: Optional[JSONObject] = Field(None, description="编组")


class AddFieldsBody(TypedDict, total=False):
    """添加字段的 JSON 业务字段.

    Attributes:
        doc_id: 文档 ID。协议字段为 docid。
        sheet_id: 工作表 ID。
        fields: 字段列表。
    """

    doc_id: Required[Annotated[str, Field(alias="docid")]]
    sheet_id: Required[str]
    fields: Required[list[JSONObject]]


class AddFieldsResponse(StatusResponse):
    """添加字段的返回字段.

    Attributes:
        fields: 字段详情。
    """

    fields: JSONValue = Field(None, description="字段详情")


class AddRecordsBody(TypedDict, total=False):
    """添加记录的 JSON 业务字段.

    Attributes:
        doc_id: 文档 ID。协议字段为 docid。
        sheet_id: 工作表 ID。
        key_type: 键类型。
        records: 记录列表。
    """

    doc_id: Required[Annotated[str, Field(alias="docid")]]
    sheet_id: Required[str]
    key_type: str
    records: Required[list[JSONObject]]


class AddRecordsResponse(StatusResponse):
    """添加记录的返回字段.

    Attributes:
        records: 由添加成功的记录的具体内容组成的 JSON 数组。
    """

    records: JSONValue = Field(
        None, description="由添加成功的记录的具体内容组成的 JSON 数组"
    )


class AddSheetBody(TypedDict, total=False):
    """添加子表的 JSON 业务字段.

    Attributes:
        doc_id: 文档 ID。协议字段为 docid。
        properties: 属性集合。
    """

    doc_id: Required[Annotated[str, Field(alias="docid")]]
    properties: JSONObject


class AddSheetResponse(StatusResponse):
    """添加子表的返回字段.

    Attributes:
        properties: 智能表属性。
    """

    properties: Optional[JSONObject] = Field(None, description="智能表属性")


class AddViewBody(TypedDict, total=False):
    """添加视图的 JSON 业务字段.

    Attributes:
        doc_id: 文档 ID。协议字段为 docid。
        sheet_id: 工作表 ID。
        view_title: 视图标题。
        view_type: 视图类型。
        property_gantt: 甘特图属性。
        property_calendar: 日历属性。
    """

    doc_id: Required[Annotated[str, Field(alias="docid")]]
    sheet_id: Required[str]
    view_title: Required[str]
    view_type: Required[str]
    property_gantt: JSONObject
    property_calendar: JSONObject


class AddViewResponse(StatusResponse):
    """添加视图的返回字段.

    Attributes:
        view: 添加视图响应。
    """

    view: JSONValue = Field(None, description="添加视图响应")


class DeleteFieldGroupsBody(TypedDict, total=False):
    """删除编组的 JSON 业务字段.

    Attributes:
        doc_id: 文档 ID。协议字段为 docid。
        sheet_id: 工作表 ID。
        field_group_ids: 字段组 ID 列表。
    """

    doc_id: Required[Annotated[str, Field(alias="docid")]]
    sheet_id: Required[str]
    field_group_ids: Required[list[str]]


class DeleteFieldsBody(TypedDict, total=False):
    """删除字段的 JSON 业务字段.

    Attributes:
        doc_id: 文档 ID。协议字段为 docid。
        sheet_id: 工作表 ID。
        field_ids: 字段 ID 列表。
    """

    doc_id: Required[Annotated[str, Field(alias="docid")]]
    sheet_id: Required[str]
    field_ids: Required[list[str]]


class DeleteRecordsBody(TypedDict, total=False):
    """删除记录的 JSON 业务字段.

    Attributes:
        doc_id: 文档 ID。协议字段为 docid。
        sheet_id: 工作表 ID。
        record_ids: 记录 ID 列表。
    """

    doc_id: Required[Annotated[str, Field(alias="docid")]]
    sheet_id: Required[str]
    record_ids: Required[list[str]]


class DeleteSheetBody(TypedDict, total=False):
    """删除子表的 JSON 业务字段.

    Attributes:
        doc_id: 文档 ID。协议字段为 docid。
        sheet_id: 工作表 ID。
    """

    doc_id: Required[Annotated[str, Field(alias="docid")]]
    sheet_id: Required[str]


class DeleteViewsBody(TypedDict, total=False):
    """删除视图的 JSON 业务字段.

    Attributes:
        doc_id: 文档 ID。协议字段为 docid。
        sheet_id: 工作表 ID。
        view_ids: 视图 ID 列表。
    """

    doc_id: Required[Annotated[str, Field(alias="docid")]]
    sheet_id: Required[str]
    view_ids: Required[list[str]]


class GetFieldGroupsBody(TypedDict, total=False):
    """获取编组的 JSON 业务字段.

    Attributes:
        doc_id: 文档 ID。协议字段为 docid。
        sheet_id: 工作表 ID。
        offset: 分页偏移量。
        limit: 每页返回数量上限。
    """

    doc_id: Required[Annotated[str, Field(alias="docid")]]
    sheet_id: Required[str]
    offset: int
    limit: int


class GetFieldGroupsResponse(StatusResponse):
    """获取编组的返回字段.

    Attributes:
        total: 编组数量。
        has_more: 是否还有下一页。
        next: 下一偏移位置。
        field_groups: 编组列表。
    """

    total: Optional[int] = Field(None, description="编组数量")
    has_more: Optional[bool] = Field(None, description="是否还有更多数据")
    next: Optional[int] = Field(None, description="下一偏移位置")
    field_groups: Optional[list[JSONObject]] = Field(None, description="编组列表")


class GetFieldsBody(TypedDict, total=False):
    """查询字段的 JSON 业务字段.

    Attributes:
        doc_id: 文档 ID。协议字段为 docid。
        sheet_id: 工作表 ID。
        offset: 分页偏移量。
        limit: 每页返回数量上限。
        view_id: 视图 ID。
        field_ids: 字段 ID 列表。
        field_titles: 字段标题。
    """

    doc_id: Required[Annotated[str, Field(alias="docid")]]
    sheet_id: Required[str]
    offset: int
    limit: int
    view_id: str
    field_ids: list[str]
    field_titles: list[str]


class GetFieldsResponse(StatusResponse):
    """查询字段的返回字段.

    Attributes:
        total: 字段总数。
        fields: 字段详情。
    """

    total: JSONValue = Field(None, description="字段总数")
    fields: JSONValue = Field(None, description="字段详情")


class GetRecordsBody(TypedDict, total=False):
    """查询记录的 JSON 业务字段.

    Attributes:
        doc_id: 文档 ID。协议字段为 docid。
        sheet_id: 工作表 ID。
        view_id: 视图 ID。
        record_ids: 记录 ID 列表。
        key_type: 键类型。
        field_titles: 字段标题。
        field_ids: 字段 ID 列表。
        sort: 排序字段。
        offset: 分页偏移量。
        limit: 每页返回数量上限。
        ver: 版本号。
        filter_spec: 过滤条件。
        need_formula_result: 是否返回公式计算结果。
    """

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
    """查询记录的返回字段.

    Attributes:
        ver: 版本号。
    """

    ver: Optional[int] = Field(None, description="版本号")


class GetSheetBody(TypedDict, total=False):
    """查询子表的 JSON 业务字段.

    Attributes:
        doc_id: 文档 ID。协议字段为 docid。
        sheet_id: 工作表 ID。
        need_all_type_sheet: 是否需要所有类型的工作表。
    """

    doc_id: Required[Annotated[str, Field(alias="docid")]]
    sheet_id: str
    need_all_type_sheet: bool


class GetSheetResponse(StatusResponse):
    """查询子表的返回字段.

    Attributes:
        sheet_list: 智能表信息列表。
    """

    sheet_list: JSONValue = Field(None, description="object\\[\\] 智能表信息")


class GetViewsBody(TypedDict, total=False):
    """查询视图的 JSON 业务字段.

    Attributes:
        doc_id: 文档 ID。协议字段为 docid。
        sheet_id: 工作表 ID。
        view_ids: 视图 ID 列表。
        offset: 分页偏移量。
        limit: 每页返回数量上限。
    """

    doc_id: Required[Annotated[str, Field(alias="docid")]]
    sheet_id: Required[str]
    view_ids: list[str]
    offset: int
    limit: int


class GetViewsResponse(StatusResponse):
    """查询视图的返回字段.

    Attributes:
        total: 符合筛选条件的视图总数。
        has_more: 是否还有下一页。
        next: 下次下一个搜索结果的偏移量。
        views: 视图数据。
    """

    total: Optional[int] = Field(None, description="符合筛选条件的视图总数")
    has_more: Optional[bool] = Field(None, description="是否还有更多项")
    next: Optional[int] = Field(None, description="下次下一个搜索结果的偏移量")
    views: JSONValue = Field(None, description="视图数据")


class UpdateFieldGroupBody(TypedDict, total=False):
    """更新编组的 JSON 业务字段.

    Attributes:
        doc_id: 文档 ID。协议字段为 docid。
        sheet_id: 工作表 ID。
        field_group_id: 字段组 ID。
        name: 名称。
        children: 子项。
    """

    doc_id: Required[Annotated[str, Field(alias="docid")]]
    sheet_id: Required[str]
    field_group_id: Required[str]
    name: str
    children: list[JSONObject]


class UpdateFieldGroupResponse(StatusResponse):
    """更新编组的返回字段.

    Attributes:
        field_group: 字段群组。
    """

    field_group: JSONValue = Field(None, description="field_group")


class UpdateFieldsBody(TypedDict, total=False):
    """更新字段的 JSON 业务字段.

    Attributes:
        doc_id: 文档 ID。协议字段为 docid。
        sheet_id: 工作表 ID。
        fields: 字段列表。
    """

    doc_id: Required[Annotated[str, Field(alias="docid")]]
    sheet_id: Required[str]
    fields: Required[list[JSONObject]]


class UpdateFieldsResponse(StatusResponse):
    """更新字段的返回字段.

    Attributes:
        fields: 字段详情。
    """

    fields: JSONValue = Field(None, description="字段详情")


class UpdateRecordsBody(TypedDict, total=False):
    """更新记录的 JSON 业务字段.

    Attributes:
        doc_id: 文档 ID。协议字段为 docid。
        sheet_id: 工作表 ID。
        key_type: 键类型。
        records: 记录列表。
    """

    doc_id: Required[Annotated[str, Field(alias="docid")]]
    sheet_id: Required[str]
    key_type: str
    records: Required[list[JSONObject]]


class UpdateRecordsResponse(StatusResponse):
    """更新记录的返回字段.

    Attributes:
        records: 由更新成功的记录的具体内容组成的 JSON 数组。
    """

    records: JSONValue = Field(
        None, description="由更新成功的记录的具体内容组成的 JSON 数组"
    )


class UpdateSheetBody(TypedDict, total=False):
    """更新子表的 JSON 业务字段.

    Attributes:
        doc_id: 文档 ID。协议字段为 docid。
        properties: 属性集合。
    """

    doc_id: Required[Annotated[str, Field(alias="docid")]]
    properties: JSONObject


class UpdateViewBody(TypedDict, total=False):
    """更新视图的 JSON 业务字段.

    Attributes:
        doc_id: 文档 ID。协议字段为 docid。
        sheet_id: 工作表 ID。
        view_id: 视图 ID。
        view_title: 视图标题。
        property: 属性。
    """

    doc_id: Required[Annotated[str, Field(alias="docid")]]
    sheet_id: Required[str]
    view_id: Required[str]
    view_title: str
    property: JSONObject


class UpdateViewResponse(StatusResponse):
    """更新视图的返回字段.

    Attributes:
        view: 更新成功的视图内容。
    """

    view: JSONValue = Field(None, description="更新成功的视图内容")


class WebhookResponse(StatusResponse):
    """通过 Webhook 添加或更新智能表格记录的返回字段.

    Attributes:
        add_records: 由添加成功的记录的具体内容组成的 JSON 数组。
        update_records: 已更新的记录。
    """

    add_records: JSONValue = Field(
        None, description="由添加成功的记录的具体内容组成的 JSON 数组"
    )
    update_records: Optional[list[JSONObject]] = Field(None, description="已更新的记录")


class WebhookAddRecord(TypedDict):
    """通过群机器人新增的记录.

    Attributes:
        values: 值集合。
    """

    values: JSONObject


class WebhookUpdateRecord(WebhookAddRecord):
    """通过群机器人更新的记录.

    Attributes:
        record_id: 记录 ID。
    """

    record_id: str


class WebhookBody(TypedDict, total=False):
    """通过 Webhook 添加或更新智能表格记录的请求体.

    Attributes:
        add_records: 要添加的记录。
        update_records: 更新记录。
    """

    add_records: list[WebhookAddRecord]
    update_records: list[WebhookUpdateRecord]
