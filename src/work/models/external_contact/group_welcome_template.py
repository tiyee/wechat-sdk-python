"""企业微信客户联系入群欢迎语模板的数据模型."""

from typing import Annotated

from pydantic import Field
from typing_extensions import Required, TypedDict

from ....core.models import JSONObject, JSONValue
from ....core.models import StatusResponse as StatusResponse


class AddBody(TypedDict, total=False):
    """添加入群欢迎语素材的 JSON 业务字段.

    Attributes:
        text: 文本内容。
        image: 图片。
        link: 链接。
        mini_program: 小程序信息。协议字段为 miniprogram。
        file: 文件内容。
        video: 视频内容。
        agent_id: 企业应用 ID。协议字段为 agentid。
        notify: 通知设置。
    """

    text: JSONObject
    image: JSONObject
    link: JSONObject
    mini_program: Annotated[JSONObject, Field(alias="miniprogram")]
    file: JSONObject
    video: JSONObject
    agent_id: Annotated[int, Field(alias="agentid")]
    notify: int


class AddResponse(StatusResponse):
    """添加入群欢迎语素材的返回字段.

    Attributes:
        template_id: 欢迎语素材id。
    """

    template_id: JSONValue = Field(None, description="欢迎语素材id")


class DelBody(TypedDict, total=False):
    """删除入群欢迎语素材的 JSON 业务字段.

    Attributes:
        template_id: 模板 ID。
        agent_id: 企业应用 ID。协议字段为 agentid。
    """

    template_id: Required[str]
    agent_id: Annotated[int, Field(alias="agentid")]


class EditBody(TypedDict, total=False):
    """编辑入群欢迎语素材的 JSON 业务字段.

    Attributes:
        template_id: 模板 ID。
        text: 文本内容。
        image: 图片。
        link: 链接。
        mini_program: 小程序信息。协议字段为 miniprogram。
        file: 文件内容。
        video: 视频内容。
        agent_id: 企业应用 ID。协议字段为 agentid。
    """

    template_id: Required[str]
    text: JSONObject
    image: JSONObject
    link: JSONObject
    mini_program: Annotated[JSONObject, Field(alias="miniprogram")]
    file: JSONObject
    video: JSONObject
    agent_id: Annotated[int, Field(alias="agentid")]


class GetBody(TypedDict, total=False):
    """获取入群欢迎语素材的 JSON 业务字段.

    Attributes:
        template_id: 模板 ID。
    """

    template_id: Required[str]


class GetResponse(StatusResponse):
    """获取入群欢迎语素材的返回字段.

    Attributes:
        text: 文本内容。
        image: 图片。
        link: 链接。
        mini_program: 小程序信息。协议字段为 miniprogram。
        file: 文件内容。
        video: 视频内容。
    """

    text: JSONValue = Field(None, description="text")
    image: JSONValue = Field(None, description="image")
    link: JSONValue = Field(None, description="link")
    mini_program: JSONValue = Field(
        None, alias="miniprogram", description="miniprogram"
    )
    file: JSONValue = Field(None, description="file")
    video: JSONValue = Field(None, description="video")
