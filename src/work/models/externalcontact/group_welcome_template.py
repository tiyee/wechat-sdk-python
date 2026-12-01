from pydantic import Field
from typing_extensions import Required, TypedDict

from wechat_sdk.core.models import JSONObject, JSONValue
from wechat_sdk.core.models import StatusResponse as StatusResponse


class AddBody(TypedDict, total=False):
    """添加入群欢迎语素材的 JSON 业务字段。"""

    text: JSONObject
    image: JSONObject
    link: JSONObject
    miniprogram: JSONObject
    file: JSONObject
    video: JSONObject
    agentid: JSONValue
    notify: JSONValue


class AddResponse(StatusResponse):
    """添加入群欢迎语素材的返回字段。"""

    template_id: JSONValue = Field(None, description="欢迎语素材id")


class DelBody(TypedDict, total=False):
    """删除入群欢迎语素材的 JSON 业务字段。"""

    template_id: Required[JSONValue]
    agentid: JSONValue


class EditBody(TypedDict, total=False):
    """编辑入群欢迎语素材的 JSON 业务字段。"""

    template_id: Required[JSONValue]
    text: JSONObject
    image: JSONObject
    link: JSONObject
    miniprogram: JSONObject
    file: JSONObject
    video: JSONObject
    agentid: JSONValue


class GetBody(TypedDict, total=False):
    """获取入群欢迎语素材的 JSON 业务字段。"""

    template_id: Required[JSONValue]


class GetResponse(StatusResponse):
    """获取入群欢迎语素材的返回字段。"""

    text: JSONValue = Field(None, description="text")
    image: JSONValue = Field(None, description="image")
    link: JSONValue = Field(None, description="link")
    miniprogram: JSONValue = Field(None, description="miniprogram")
    file: JSONValue = Field(None, description="file")
    video: JSONValue = Field(None, description="video")
