"""普通消息的 XML 字段与类型。"""

from typing import Annotated, Optional

from pydantic import BaseModel, ConfigDict, Field

_Identifier = Annotated[str, Field(min_length=1)]


class PushFields(BaseModel):
    """保留微信新增字段，允许直接读取 XML 协议字段名。"""

    model_config = ConfigDict(extra="allow", frozen=True, hide_input_in_errors=True)


class Message(PushFields):
    ToUserName: _Identifier
    FromUserName: _Identifier
    CreateTime: int
    MsgType: _Identifier


class UserMessage(Message):
    MsgId: int
    MsgDataId: Optional[str] = None
    Idx: Optional[int] = None


class TextMessage(UserMessage):
    Content: str


class ImageMessage(UserMessage):
    PicUrl: str
    MediaId: str


class VoiceMessage(UserMessage):
    MediaId: str
    Format: str
    MediaId16K: Optional[str] = None
    Recognition: Optional[str] = None


class VideoMessage(UserMessage):
    MediaId: str
    ThumbMediaId: str


class ShortVideoMessage(VideoMessage):
    pass


class LocationMessage(UserMessage):
    Location_X: float
    Location_Y: float
    Scale: int
    Label: str


class LinkMessage(UserMessage):
    Title: str
    Description: str
    Url: str


_MESSAGE_TYPES = {
    "text": TextMessage,
    "image": ImageMessage,
    "voice": VoiceMessage,
    "video": VideoMessage,
    "shortvideo": ShortVideoMessage,
    "location": LocationMessage,
    "link": LinkMessage,
}
