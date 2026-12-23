"""企业微信微文档的数据模型."""

from typing import Annotated, Optional

from pydantic import Field
from typing_extensions import Required, TypedDict

from ....core.models import JSONObject, JSONValue
from ....core.models import StatusResponse as StatusResponse


class BatchUpdateBody(TypedDict, total=False):
    """编辑文档内容的 JSON 业务字段.

    Attributes:
        doc_id: 文档 ID。协议字段为 docid。
        version: 版本。
        requests: 请求列表。
    """

    doc_id: Required[Annotated[str, Field(alias="docid")]]
    version: int
    requests: Required[list[JSONObject]]


class GetBody(TypedDict, total=False):
    """获取文档数据的 JSON 业务字段.

    Attributes:
        doc_id: 文档 ID。协议字段为 docid。
    """

    doc_id: Required[Annotated[str, Field(alias="docid")]]


class GetResponse(StatusResponse):
    """获取文档数据的返回字段.

    Attributes:
        version: 文档版本。
        document: 文档内容根节点，详见Node。
    """

    version: Optional[int] = Field(None, description="文档版本")
    document: JSONValue = Field(None, description="文档内容根节点，详见Node")
