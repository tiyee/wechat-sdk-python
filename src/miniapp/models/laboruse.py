from typing import List

from pydantic import Field

from wechat_sdk.core.models import BaseRequest, JSONValue
from wechat_sdk.core.models import StatusResponse as StatusResponse


class SendEmployeeRelationMsgRequest(BaseRequest):
    template_id: str = Field(description="消息模版id。")
    page: str = Field(description="跳转路径。")
    to_user: str = Field(alias="touser", description="被推送用户openid。")
    data: str = Field(description="消息内容。")


class UnbindUserB2CAuthInfoRequest(BaseRequest):
    open_id_list: List[JSONValue] = Field(
        alias="openid_list", description="被解绑用户的openid列表。"
    )
