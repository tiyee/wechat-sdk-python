"""公众号通知订阅的数据模型."""

from typing import Optional

from pydantic import Field

from ....core.models import BaseRequest, RequestFields, RequestObject
from ....core.models import StatusResponse as StatusResponse


class MiniProgramFields(RequestFields, total=False):
    """跳小程序配置.

    Attributes:
        appid: 应用 AppID。
        pagepath: 小程序页面路径。
    """

    appid: Optional[str]
    pagepath: Optional[str]


class ContentFields(RequestFields, total=False):
    """消息正文.

    Attributes:
        value: 字段值。
        color: 颜色。
    """

    value: Optional[str]
    color: Optional[str]


class DataFields(RequestFields, total=False):
    """消息内容.

    Attributes:
        content: 正文内容。
    """

    content: Optional[ContentFields]


class TemplateSubscribeRequest(BaseRequest):
    """向已授权的用户发送一次性订阅消息的请求参数.

    Attributes:
        to_user: 接收消息的用户openid。协议字段为 touser。
        template_id: 订阅消息模板ID。
        url: 点击消息跳转链接(需ICP备案)。
        mini_program: 跳小程序配置。协议字段为 miniprogram。
        scene: 订阅场景值。
        title: 消息标题(15字以内)。
        data: 消息内容。
    """

    to_user: str = Field(alias="touser", description="接收消息的用户openid。")
    template_id: str = Field(description="订阅消息模板ID。")
    url: Optional[str] = Field(None, description="点击消息跳转链接(需ICP备案)。")
    mini_program: Optional[RequestObject[MiniProgramFields]] = Field(
        None, alias="miniprogram", description="跳小程序配置。"
    )
    scene: str = Field(description="订阅场景值。")
    title: str = Field(description="消息标题(15字以内)。")
    data: RequestObject[DataFields] = Field(description="消息内容。")
