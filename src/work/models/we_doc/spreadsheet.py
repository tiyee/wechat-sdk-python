"""企业微信微文档电子表格的数据模型."""

from typing import Annotated

from pydantic import Field
from typing_extensions import Required, TypedDict

from ....core.models import JSONObject, JSONValue, StatusResponse


class BatchUpdateBody(TypedDict, total=False):
    """编辑表格内容的 JSON 业务字段.

    Attributes:
        doc_id: 文档 ID。协议字段为 docid。
        requests: 请求列表。
    """

    doc_id: Required[Annotated[str, Field(alias="docid")]]
    requests: Required[list[JSONObject]]


class BatchUpdateResponse(StatusResponse):
    """编辑表格内容的返回字段.

    Attributes:
        data: 业务数据。
    """

    data: JSONValue = Field(None, description="data")


class GetSheetPropertiesBody(TypedDict, total=False):
    """获取表格行列信息的 JSON 业务字段.

    Attributes:
        doc_id: 文档 ID。协议字段为 docid。
    """

    doc_id: Required[Annotated[str, Field(alias="docid")]]


class GetSheetPropertiesResponse(StatusResponse):
    """获取表格行列信息的返回字段.

    Attributes:
        properties: 工作表属性。
    """

    properties: JSONValue = Field(None, description="工作表属性")


class GetSheetRangeDataBody(TypedDict, total=False):
    """获取表格数据的 JSON 业务字段.

    Attributes:
        doc_id: 文档 ID。协议字段为 docid。
        sheet_id: 工作表 ID。
        range: 适用范围。
    """

    doc_id: Required[Annotated[str, Field(alias="docid")]]
    sheet_id: Required[str]
    range: Required[str]


class GetSheetRangeDataResponse(StatusResponse):
    """获取表格数据的返回字段.

    Attributes:
        data: 业务数据。
    """

    data: JSONValue = Field(None, description="data")
