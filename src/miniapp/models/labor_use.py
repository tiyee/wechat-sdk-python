"""小程序用工的数据模型."""

from typing import List

from pydantic import Field

from ...core.models import BaseRequest, JSONValue
from ...core.models import StatusResponse as StatusResponse


class SendEmployeeRelationMsgRequest(BaseRequest):
    """推送用工消息的请求参数.

    Attributes:
        template_id: 消息模版id。
        page: 跳转路径。
        to_user: 被推送用户openid。协议字段为 touser。
        data: 消息内容。
    """

    template_id: str = Field(description="消息模版id。")
    page: str = Field(description="跳转路径。")
    to_user: str = Field(alias="touser", description="被推送用户openid。")
    data: str = Field(description="消息内容。")


class UnbindUserB2CAuthInfoRequest(BaseRequest):
    """解绑用工关系的请求参数.

    Attributes:
        open_id_list: 被解绑用户的openid列表。协议字段为 openid_list。
    """

    open_id_list: List[JSONValue] = Field(
        alias="openid_list", description="被解绑用户的openid列表。"
    )
