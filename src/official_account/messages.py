"""普通消息的 XML 字段与类型。"""

from typing import Annotated, Optional

from pydantic import ConfigDict, Field

from ..core.models import _AliasedFields

_Identifier = Annotated[str, Field(min_length=1)]


class PushFields(_AliasedFields):
    """保留微信新增字段，允许直接读取 XML 协议字段名。"""

    model_config = ConfigDict(
        serialize_by_alias=True, extra="allow", frozen=True, hide_input_in_errors=True
    )


class Message(PushFields):
    to_user_name: _Identifier = Field(alias="ToUserName")
    from_user_name: _Identifier = Field(alias="FromUserName")
    create_time: int = Field(alias="CreateTime")
    msg_type: _Identifier = Field(alias="MsgType")


class UserMessage(Message):
    msg_id: int = Field(alias="MsgId")
    msg_data_id: Optional[str] = Field(None, alias="MsgDataId")
    idx: Optional[int] = Field(None, alias="Idx")


class TextMessage(UserMessage):
    content: str = Field(alias="Content")


class ImageMessage(UserMessage):
    pic_url: str = Field(alias="PicUrl")
    media_id: str = Field(alias="MediaId")


class VoiceMessage(UserMessage):
    media_id: str = Field(alias="MediaId")
    format: str = Field(alias="Format")
    media_id_16k: Optional[str] = Field(None, alias="MediaId16K")
    recognition: Optional[str] = Field(None, alias="Recognition")


class VideoMessage(UserMessage):
    media_id: str = Field(alias="MediaId")
    thumb_media_id: str = Field(alias="ThumbMediaId")


class ShortVideoMessage(VideoMessage):
    pass


class LocationMessage(UserMessage):
    location_x: float = Field(alias="Location_X")
    location_y: float = Field(alias="Location_Y")
    scale: int = Field(alias="Scale")
    label: str = Field(alias="Label")


class LinkMessage(UserMessage):
    title: str = Field(alias="Title")
    description: str = Field(alias="Description")
    url: str = Field(alias="Url")


_MESSAGE_TYPES = {
    "text": TextMessage,
    "image": ImageMessage,
    "voice": VoiceMessage,
    "video": VideoMessage,
    "shortvideo": ShortVideoMessage,
    "location": LocationMessage,
    "link": LinkMessage,
}
