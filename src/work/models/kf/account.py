from typing import Annotated, Optional

from pydantic import Field
from typing_extensions import Required, TypedDict

from wechat_sdk.core.models import JSONObject
from wechat_sdk.core.models import StatusResponse as StatusResponse


class AddBody(TypedDict, total=False):
    """添加客服账号的 JSON 业务字段。"""

    name: Required[str]
    media_id: Required[str]


class AddResponse(StatusResponse):
    """添加客服账号的返回字段。"""

    open_kf_id: Optional[str] = Field(
        None, alias="open_kfid", description="新创建的客服账号ID"
    )


class DelBody(TypedDict, total=False):
    """删除客服账号的 JSON 业务字段。"""

    open_kf_id: Required[Annotated[str, Field(alias="open_kfid")]]


class ListBody(TypedDict, total=False):
    """获取客服账号列表的 JSON 业务字段。"""

    offset: int
    limit: int


class ListResponse(StatusResponse):
    """获取客服账号列表的返回字段。"""

    account_list: Optional[list[JSONObject]] = Field(None, description="账号信息列表")


class UpdateBody(TypedDict, total=False):
    """修改客服账号的 JSON 业务字段。"""

    open_kf_id: Required[Annotated[str, Field(alias="open_kfid")]]
    name: str
    media_id: str
