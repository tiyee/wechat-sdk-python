"""公众号被动回复内容，字段名对应回复 XML。"""

from typing import Annotated, ClassVar, Optional

from pydantic import ConfigDict, Field

from ..core.models import _AliasedFields
from ..core.request import JSON
from .events import EventMessage
from .messages import Message

_RequiredText = Annotated[str, Field(min_length=1)]


class _Fields(_AliasedFields):
    model_config = ConfigDict(
        serialize_by_alias=True, extra="forbid", frozen=True, hide_input_in_errors=True
    )


class Reply(_Fields):
    """由 client.callback.reply 写入收发方、时间戳及签名。"""

    _msg_type: ClassVar[str]
    _element: ClassVar[Optional[str]] = None

    def _payload(self, incoming: Message) -> JSON:
        fields = self.model_dump(exclude_none=True)
        return {self._element: fields} if self._element else fields


class TextReply(Reply):
    _msg_type = "text"
    content: _RequiredText = Field(alias="Content")


class ImageReply(Reply):
    _msg_type = "image"
    _element = "Image"
    media_id: _RequiredText = Field(alias="MediaId")


class VoiceReply(Reply):
    _msg_type = "voice"
    _element = "Voice"
    media_id: _RequiredText = Field(alias="MediaId")


class VideoReply(Reply):
    _msg_type = "video"
    _element = "Video"
    media_id: _RequiredText = Field(alias="MediaId")
    title: Optional[str] = Field(None, alias="Title")
    description: Optional[str] = Field(None, alias="Description")


class MusicReply(Reply):
    _msg_type = "music"
    _element = "Music"
    thumb_media_id: _RequiredText = Field(alias="ThumbMediaId")
    title: Optional[str] = Field(None, alias="Title")
    description: Optional[str] = Field(None, alias="Description")
    music_url: Optional[str] = Field(None, alias="MusicUrl")
    hq_music_url: Optional[str] = Field(None, alias="HQMusicUrl")


class Article(_Fields):
    title: str = Field(alias="Title")
    description: str = Field(alias="Description")
    pic_url: str = Field(alias="PicUrl")
    url: str = Field(alias="Url")


class NewsReply(Reply):
    _msg_type = "news"
    articles: Annotated[tuple[Article, ...], Field(min_length=1, max_length=8)] = Field(
        alias="Articles"
    )

    def _payload(self, incoming: Message) -> JSON:
        single_article = {"text", "image", "voice", "video", "news", "location"}
        if incoming.msg_type in single_article and len(self.articles) > 1:
            raise ValueError("This message accepts only one news article")
        return {
            "ArticleCount": len(self.articles),
            "Articles": {"item": [article.model_dump() for article in self.articles]},
        }


class _TransferReply(Reply):
    def _payload(self, incoming: Message) -> JSON:
        if isinstance(incoming, EventMessage):
            raise ValueError("Only user messages can be transferred")
        return super()._payload(incoming)


class CustomerServiceReply(_TransferReply):
    _msg_type = "transfer_customer_service"
    _element = "TransInfo"
    kf_account: Optional[_RequiredText] = Field(None, alias="KfAccount")

    def _payload(self, incoming: Message) -> JSON:
        fields = super()._payload(incoming)
        return fields if self.kf_account is not None else {}


class AIReply(_TransferReply):
    """转接已在微信公众平台开通并完成文章学习的 AI 回复。"""

    _msg_type = "transfer_biz_ai_ivr"
