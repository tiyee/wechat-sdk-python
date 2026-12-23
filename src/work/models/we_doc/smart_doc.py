"""企业微信微文档智能文档的数据模型."""

from typing import Annotated, Optional

from pydantic import Field
from typing_extensions import Required, TypedDict

from ....core.models import JSONObject, JSONValue
from ....core.models import StatusResponse as StatusResponse


class AddBlocksBody(TypedDict, total=False):
    """添加内容块的 JSON 业务字段.

    Attributes:
        doc_id: 文档 ID。协议字段为 docid。
        page_id: 页面 ID。
        blocks: 数据块列表。
    """

    doc_id: Required[Annotated[str, Field(alias="docid")]]
    page_id: Required[str]
    blocks: Required[list[JSONObject]]


class AddBlocksResponse(StatusResponse):
    """添加内容块的返回字段.

    Attributes:
        blocks: 添加成功后返回的 Block 列表（含生成的 ID）。
    """

    blocks: JSONValue = Field(
        None, description="添加成功后返回的 Block 列表（含生成的 ID）"
    )


class AddPageBody(TypedDict, total=False):
    """添加页面的 JSON 业务字段.

    Attributes:
        doc_id: 文档 ID。协议字段为 docid。
        info: 信息。
    """

    doc_id: Required[Annotated[str, Field(alias="docid")]]
    info: Required[JSONObject]


class AddPageResponse(StatusResponse):
    """添加页面的返回字段.

    Attributes:
        info: 添加成功后返回的页面信息（含生成的 page_id）。
    """

    info: JSONValue = Field(
        None, description="添加成功后返回的页面信息（含生成的 page_id）"
    )


class AddSmartSheetBody(TypedDict, total=False):
    """添加数据表的 JSON 业务字段.

    Attributes:
        doc_id: 文档 ID。协议字段为 docid。
        info: 信息。
    """

    doc_id: Required[Annotated[str, Field(alias="docid")]]
    info: Required[JSONObject]


class AddSmartSheetResponse(StatusResponse):
    """添加数据表的返回字段.

    Attributes:
        info: 添加成功后返回的数据表信息。
    """

    info: Optional[JSONObject] = Field(None, description="添加成功后返回的数据表信息")


class CancelPublishBody(TypedDict, total=False):
    """取消发布智能文档的 JSON 业务字段.

    Attributes:
        doc_id: 文档 ID。协议字段为 docid。
    """

    doc_id: Required[Annotated[str, Field(alias="docid")]]


class DeleteBlocksBody(TypedDict, total=False):
    """删除内容块的 JSON 业务字段.

    Attributes:
        doc_id: 文档 ID。协议字段为 docid。
        page_id: 页面 ID。
        ids: 标识列表。
    """

    doc_id: Required[Annotated[str, Field(alias="docid")]]
    page_id: Required[str]
    ids: Required[list[str]]


class DeletePageBody(TypedDict, total=False):
    """删除页面的 JSON 业务字段.

    Attributes:
        doc_id: 文档 ID。协议字段为 docid。
        page_id: 页面 ID。
    """

    doc_id: Required[Annotated[str, Field(alias="docid")]]
    page_id: Required[str]


class DeleteSmartSheetBody(TypedDict, total=False):
    """删除数据表的 JSON 业务字段.

    Attributes:
        doc_id: 文档 ID。协议字段为 docid。
        block_id: 分块 ID。
    """

    doc_id: Required[Annotated[str, Field(alias="docid")]]
    block_id: Required[str]


class ExportTaskBody(TypedDict, total=False):
    """提交导出任务的 JSON 业务字段.

    Attributes:
        doc_id: 文档 ID。协议字段为 docid。
        content_type: 内容类型。
        url: 链接地址。
        page_id: 页面 ID。
    """

    doc_id: Required[Annotated[str, Field(alias="docid")]]
    content_type: Required[int]
    url: str
    page_id: str


class ExportTaskResponse(StatusResponse):
    """提交导出任务的返回字段.

    Attributes:
        task_id: 异步任务 ID，用于调用 查询任务结果 接口轮询任务状态与结果。
    """

    task_id: Optional[str] = Field(
        None, description="异步任务 ID，用于调用 查询任务结果 接口轮询任务状态与结果"
    )


class GetBlockListBody(TypedDict, total=False):
    """获取内容块列表的 JSON 业务字段.

    Attributes:
        doc_id: 文档 ID。协议字段为 docid。
        page_id: 页面 ID。
        ids: 标识列表。
        start: 起始位置。
        limit: 每页返回数量上限。
    """

    doc_id: Required[Annotated[str, Field(alias="docid")]]
    page_id: Required[str]
    ids: list[str]
    start: int
    limit: int


class GetBlockListResponse(StatusResponse):
    """获取内容块列表的返回字段.

    Attributes:
        blocks: 返回的 Block 列表。
        has_more: true表示还有更多，false表示没有。
        next_start: 下一批的起始点。
    """

    blocks: JSONValue = Field(None, description="返回的 Block 列表")
    has_more: Optional[str] = Field(None, description="true表示还有更多，false表示没有")
    next_start: Optional[int] = Field(None, description="下一批的起始点")


class GetExportResultBody(TypedDict, total=False):
    """查询任务结果的 JSON 业务字段.

    Attributes:
        task_id: 任务 ID。
    """

    task_id: Required[str]


class GetExportResultResponse(StatusResponse):
    """查询任务结果的返回字段.

    Attributes:
        task_done: 任务是否已完成：`true` - 已完成，`content` 字段有效。
        content: 任务完成时返回的内容。
    """

    task_done: Optional[bool] = Field(
        None, description="任务是否已完成：`true` - 已完成，`content` 字段有效"
    )
    content: Optional[str] = Field(None, description="任务完成时返回的内容")


class GetPageHierarchyBody(TypedDict, total=False):
    """获取页面结构的 JSON 业务字段.

    Attributes:
        doc_id: 文档 ID。协议字段为 docid。
    """

    doc_id: Required[Annotated[str, Field(alias="docid")]]


class GetPageHierarchyResponse(StatusResponse):
    """获取页面结构的返回字段.

    Attributes:
        pages: 页面层级列表。
    """

    pages: Optional[list[JSONObject]] = Field(None, description="页面层级列表")


class GetSmartSheetInfoBody(TypedDict, total=False):
    """获取数据源的 JSON 业务字段.

    Attributes:
        doc_id: 文档 ID。协议字段为 docid。
    """

    doc_id: Required[Annotated[str, Field(alias="docid")]]


class GetSmartSheetInfoResponse(StatusResponse):
    """获取数据源的返回字段.

    Attributes:
        ss_doc_id: 绑定的数据表docid。协议字段为 ss_docid。
    """

    ss_doc_id: Optional[str] = Field(
        None, alias="ss_docid", description="绑定的数据表docid"
    )


class PublishBody(TypedDict, total=False):
    """发布智能文档的 JSON 业务字段.

    Attributes:
        doc_id: 文档 ID。协议字段为 docid。
        publish_range: 发布范围。
        auth_list: 授权列表。
    """

    doc_id: Required[Annotated[str, Field(alias="docid")]]
    publish_range: int
    auth_list: list[JSONObject]


class PublishResponse(StatusResponse):
    """发布智能文档的返回字段.

    Attributes:
        share_code: 分享码。
        publish_url: 发布页访问链接，格式为 `。
        version: 发布版本号。
        publish_time: 发布时间戳（秒）。
        publish_doc_title: 发布页标题。
    """

    share_code: Optional[str] = Field(None, description="分享码")
    publish_url: Optional[str] = Field(None, description="发布页访问链接，格式为 `")
    version: Optional[int] = Field(None, description="发布版本号")
    publish_time: Optional[int] = Field(None, description="发布时间戳（秒）")
    publish_doc_title: Optional[str] = Field(None, description="发布页标题")


class PublishSettingBody(TypedDict, total=False):
    """修改发布页可查看范围的 JSON 业务字段.

    Attributes:
        doc_id: 文档 ID。协议字段为 docid。
        publish_range: 发布范围。
        auth_list: 授权列表。
    """

    doc_id: Required[Annotated[str, Field(alias="docid")]]
    publish_range: int
    auth_list: list[JSONObject]


class UpdateBlocksBody(TypedDict, total=False):
    """更新内容块的 JSON 业务字段.

    Attributes:
        doc_id: 文档 ID。协议字段为 docid。
        page_id: 页面 ID。
        blocks: 数据块列表。
    """

    doc_id: Required[Annotated[str, Field(alias="docid")]]
    page_id: Required[str]
    blocks: Required[list[JSONObject]]


class UpdateBlocksResponse(StatusResponse):
    """更新内容块的返回字段.

    Attributes:
        blocks: 更新成功后返回的 Block 列表。
    """

    blocks: JSONValue = Field(None, description="更新成功后返回的 Block 列表")


class UpdatePageBody(TypedDict, total=False):
    """更新页面的 JSON 业务字段.

    Attributes:
        doc_id: 文档 ID。协议字段为 docid。
        info: 信息。
    """

    doc_id: Required[Annotated[str, Field(alias="docid")]]
    info: Required[JSONObject]


class UpdatePageResponse(StatusResponse):
    """更新页面的返回字段.

    Attributes:
        info: 更新后的页面信息。
    """

    info: JSONValue = Field(None, description="更新后的页面信息")


class UpdateSmartSheetBody(TypedDict, total=False):
    """更新数据表的 JSON 业务字段.

    Attributes:
        doc_id: 文档 ID。协议字段为 docid。
        info: 信息。
    """

    doc_id: Required[Annotated[str, Field(alias="docid")]]
    info: Required[JSONObject]


class UpdateSmartSheetResponse(StatusResponse):
    """更新数据表的返回字段.

    Attributes:
        info: 更新成功后返回的数据表信息。
    """

    info: Optional[JSONObject] = Field(None, description="更新成功后返回的数据表信息")


AddSmartsheetBody = AddSmartSheetBody
AddSmartsheetResponse = AddSmartSheetResponse
DeleteSmartsheetBody = DeleteSmartSheetBody
GetSmartsheetInfoBody = GetSmartSheetInfoBody
GetSmartsheetInfoResponse = GetSmartSheetInfoResponse
UpdateSmartsheetBody = UpdateSmartSheetBody
UpdateSmartsheetResponse = UpdateSmartSheetResponse
