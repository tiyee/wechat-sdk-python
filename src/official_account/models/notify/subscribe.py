from typing import Optional

from pydantic import Field

from wechat_sdk.core.models import BaseRequest, JSONObject
from wechat_sdk.core.models import StatusResponse as StatusResponse


class TemplateSubscribeRequest(BaseRequest):
    to_user: str = Field(alias="touser", description="接收消息的用户openid。")
    template_id: str = Field(description="订阅消息模板ID。")
    url: Optional[str] = Field(None, description="点击消息跳转链接(需ICP备案)。")
    mini_program: Optional[JSONObject] = Field(
        None, alias="miniprogram", description="跳小程序配置。"
    )
    scene: str = Field(description="订阅场景值。")
    title: str = Field(description="消息标题(15字以内)。")
    data: JSONObject = Field(description="消息内容。")
