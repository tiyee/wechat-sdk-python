from typing import Annotated, Optional

from pydantic import Field
from typing_extensions import Required, TypedDict

from wechat_sdk.core.models import JSONValue
from wechat_sdk.core.models import StatusResponse as StatusResponse


class AddTagUsersBody(TypedDict, total=False):
    """增加标签成员的 JSON 业务字段。"""

    tag_id: Required[Annotated[JSONValue, Field(alias="tagid")]]
    user_list: Annotated[list[JSONValue], Field(alias="userlist")]
    party_list: Annotated[list[JSONValue], Field(alias="partylist")]


class CreateBody(TypedDict, total=False):
    """创建标签的 JSON 业务字段。"""

    tag_name: Required[Annotated[JSONValue, Field(alias="tagname")]]
    tag_id: Annotated[JSONValue, Field(alias="tagid")]


class CreateResponse(StatusResponse):
    """创建标签的返回字段。"""

    tag_id: JSONValue = Field(None, alias="tagid", description="标签id")


class DelTagUsersBody(TypedDict, total=False):
    """删除标签成员的 JSON 业务字段。"""

    tag_id: Required[Annotated[JSONValue, Field(alias="tagid")]]
    user_list: Annotated[list[JSONValue], Field(alias="userlist")]
    party_list: Annotated[list[JSONValue], Field(alias="partylist")]


class GetResponse(StatusResponse):
    """获取标签成员的返回字段。"""

    tag_name: JSONValue = Field(None, alias="tagname", description="标签名")
    user_list: JSONValue = Field(
        None, alias="userlist", description="标签中包含的成员列表"
    )
    party_list: JSONValue = Field(
        None, alias="partylist", description="标签中包含的部门id列表"
    )


class ListResponse(StatusResponse):
    """获取标签列表的返回字段。"""

    tag_list: JSONValue = Field(None, alias="taglist", description="标签列表")


class UpdateBody(TypedDict, total=False):
    """更新标签名字的 JSON 业务字段。"""

    tag_id: Required[Annotated[JSONValue, Field(alias="tagid")]]
    tag_name: Required[Annotated[JSONValue, Field(alias="tagname")]]


class TagUsersResponse(StatusResponse):
    """增加或删除标签成员的结果。"""

    invalid_list: Optional[str] = Field(
        None, alias="invalidlist", description="用竖线分隔的无效成员账号"
    )
    invalid_party: Optional[list[int]] = Field(
        None, alias="invalidparty", description="无效部门 ID 列表"
    )


AddtagusersBody = AddTagUsersBody
DeltagusersBody = DelTagUsersBody
