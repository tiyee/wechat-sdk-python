from typing import List

from pydantic import Field

from wechat_sdk.core.models import BaseRequest, JSONValue
from wechat_sdk.core.models import StatusResponse as StatusResponse


class SendEmployeeRelationMsgRequest(BaseRequest):
    template_id: str = Field(description="消息模版id。")
    page: str = Field(description="跳转路径。")
    touser: str = Field(description="被推送用户openid。")
    data: str = Field(description="消息内容。")


class UnbindUserB2CAuthInfoRequest(BaseRequest):
    openid_list: List[JSONValue] = Field(description="被解绑用户的openid列表。")
