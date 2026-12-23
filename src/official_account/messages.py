"""普通消息的 XML 字段与类型."""

from typing import Annotated, Optional

from pydantic import ConfigDict, Field

from ..core.models import _AliasedFields

_Identifier = Annotated[str, Field(min_length=1)]


class PushFields(_AliasedFields):
    """保留微信新增字段，允许直接读取 XML 协议字段名."""

    model_config = ConfigDict(
        serialize_by_alias=True, extra="allow", frozen=True, hide_input_in_errors=True
    )


class Message(PushFields):
    """公众号来信中的收发方和消息类型.

    Attributes:
        to_user_name: 接收消息的公众号。协议字段为 ToUserName。
        from_user_name: 发送者的 OpenID。协议字段为 FromUserName。
        create_time: 创建时间。协议字段为 CreateTime。
        msg_type: 消息类型。协议字段为 MsgType。
    """

    to_user_name: _Identifier = Field(alias="ToUserName")
    from_user_name: _Identifier = Field(alias="FromUserName")
    create_time: int = Field(alias="CreateTime")
    msg_type: _Identifier = Field(alias="MsgType")


class UserMessage(Message):
    """公众号收到的用户消息.

    Attributes:
        msg_id: 消息 ID。协议字段为 MsgId。
        msg_data_id: 消息数据 ID。协议字段为 MsgDataId。
        idx: 序号。协议字段为 Idx。
    """

    msg_id: int = Field(alias="MsgId")
    msg_data_id: Optional[str] = Field(None, alias="MsgDataId")
    idx: Optional[int] = Field(None, alias="Idx")


class TextMessage(UserMessage):
    """用户发送的文本消息.

    Attributes:
        content: 正文内容。协议字段为 Content。
    """

    content: str = Field(alias="Content")


class ImageMessage(UserMessage):
    """用户发送的图片消息.

    Attributes:
        pic_url: 图片地址。协议字段为 PicUrl。
        media_id: 素材 ID。协议字段为 MediaId。
    """

    pic_url: str = Field(alias="PicUrl")
    media_id: str = Field(alias="MediaId")


class VoiceMessage(UserMessage):
    """用户发送的语音消息.

    Attributes:
        media_id: 素材 ID。协议字段为 MediaId。
        format: 格式。协议字段为 Format。
        media_id_16k: 16k 音频素材 ID。协议字段为 MediaId16K。
        recognition: 语音识别结果。协议字段为 Recognition。
    """

    media_id: str = Field(alias="MediaId")
    format: str = Field(alias="Format")
    media_id_16k: Optional[str] = Field(None, alias="MediaId16K")
    recognition: Optional[str] = Field(None, alias="Recognition")


class VideoMessage(UserMessage):
    """用户发送的视频消息.

    Attributes:
        media_id: 素材 ID。协议字段为 MediaId。
        thumb_media_id: 视频缩略图的素材 ID。协议字段为 ThumbMediaId。
    """

    media_id: str = Field(alias="MediaId")
    thumb_media_id: str = Field(alias="ThumbMediaId")


class ShortVideoMessage(VideoMessage):
    """用户发送的小视频消息."""

    pass


class LocationMessage(UserMessage):
    """用户分享的地理位置.

    Attributes:
        location_x: 纬度。协议字段为 Location_X。
        location_y: 经度。协议字段为 Location_Y。
        scale: 缩放比例。协议字段为 Scale。
        label: 标签。协议字段为 Label。
    """

    location_x: float = Field(alias="Location_X")
    location_y: float = Field(alias="Location_Y")
    scale: int = Field(alias="Scale")
    label: str = Field(alias="Label")


class LinkMessage(UserMessage):
    """用户发送的链接消息.

    Attributes:
        title: 标题。协议字段为 Title。
        description: 描述。协议字段为 Description。
        url: 链接地址。协议字段为 Url。
    """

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
