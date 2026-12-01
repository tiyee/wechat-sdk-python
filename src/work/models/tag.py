from typing import Optional

from pydantic import Field
from typing_extensions import Required, TypedDict

from wechat_sdk.core.models import JSONValue
from wechat_sdk.core.models import StatusResponse as StatusResponse


class AddtagusersBody(TypedDict, total=False):
    """增加标签成员的 JSON 业务字段。"""

    tagid: Required[JSONValue]
    userlist: list[JSONValue]
    partylist: list[JSONValue]


class CreateBody(TypedDict, total=False):
    """创建标签的 JSON 业务字段。"""

    tagname: Required[JSONValue]
    tagid: JSONValue


class CreateResponse(StatusResponse):
    """创建标签的返回字段。"""

    tagid: JSONValue = Field(None, description="标签id")


class DeltagusersBody(TypedDict, total=False):
    """删除标签成员的 JSON 业务字段。"""

    tagid: Required[JSONValue]
    userlist: list[JSONValue]
    partylist: list[JSONValue]


class GetResponse(StatusResponse):
    """获取标签成员的返回字段。"""

    tagname: JSONValue = Field(None, description="标签名")
    userlist: JSONValue = Field(None, description="标签中包含的成员列表")
    partylist: JSONValue = Field(None, description="标签中包含的部门id列表")


class ListResponse(StatusResponse):
    """获取标签列表的返回字段。"""

    taglist: JSONValue = Field(None, description="标签列表")


class UpdateBody(TypedDict, total=False):
    """更新标签名字的 JSON 业务字段。"""

    tagid: Required[JSONValue]
    tagname: Required[JSONValue]


class TagUsersResponse(StatusResponse):
    """增加或删除标签成员的结果。"""

    invalidlist: Optional[str] = Field(None, description="用竖线分隔的无效成员账号")
    invalidparty: Optional[list[int]] = Field(None, description="无效部门 ID 列表")
