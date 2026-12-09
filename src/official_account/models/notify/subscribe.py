from typing import Optional

from pydantic import Field

from ....core.models import BaseRequest, RequestFields, RequestObject
from ....core.models import StatusResponse as StatusResponse


class MiniProgramFields(RequestFields, total=False):
    appid: Optional[str]
    pagepath: Optional[str]


class ContentFields(RequestFields, total=False):
    value: Optional[str]
    color: Optional[str]


class DataFields(RequestFields, total=False):
    content: Optional[ContentFields]


class TemplateSubscribeRequest(BaseRequest):
    to_user: str = Field(alias="touser", description="接收消息的用户openid。")
    template_id: str = Field(description="订阅消息模板ID。")
    url: Optional[str] = Field(None, description="点击消息跳转链接(需ICP备案)。")
    mini_program: Optional[RequestObject[MiniProgramFields]] = Field(
        None, alias="miniprogram", description="跳小程序配置。"
    )
    scene: str = Field(description="订阅场景值。")
    title: str = Field(description="消息标题(15字以内)。")
    data: RequestObject[DataFields] = Field(description="消息内容。")
