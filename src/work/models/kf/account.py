"""企业微信客服账号的数据模型."""

from typing import Annotated, Optional

from pydantic import Field
from typing_extensions import Required, TypedDict

from ....core.models import JSONObject
from ....core.models import StatusResponse as StatusResponse


class AddBody(TypedDict, total=False):
    """添加客服账号的 JSON 业务字段.

    Attributes:
        name: 名称。
        media_id: 素材 ID。
    """

    name: Required[str]
    media_id: Required[str]


class AddResponse(StatusResponse):
    """添加客服账号的返回字段.

    Attributes:
        open_kf_id: 新创建的客服账号ID。协议字段为 open_kfid。
    """

    open_kf_id: Optional[str] = Field(
        None, alias="open_kfid", description="新创建的客服账号ID"
    )


class DelBody(TypedDict, total=False):
    """删除客服账号的 JSON 业务字段.

    Attributes:
        open_kf_id: 客服账号 ID。协议字段为 open_kfid。
    """

    open_kf_id: Required[Annotated[str, Field(alias="open_kfid")]]


class ListBody(TypedDict, total=False):
    """获取客服账号列表的 JSON 业务字段.

    Attributes:
        offset: 分页偏移量。
        limit: 每页返回数量上限。
    """

    offset: int
    limit: int


class ListResponse(StatusResponse):
    """获取客服账号列表的返回字段.

    Attributes:
        account_list: 账号信息列表。
    """

    account_list: Optional[list[JSONObject]] = Field(None, description="账号信息列表")


class UpdateBody(TypedDict, total=False):
    """修改客服账号的 JSON 业务字段.

    Attributes:
        open_kf_id: 客服账号 ID。协议字段为 open_kfid。
        name: 名称。
        media_id: 素材 ID。
    """

    open_kf_id: Required[Annotated[str, Field(alias="open_kfid")]]
    name: str
    media_id: str
