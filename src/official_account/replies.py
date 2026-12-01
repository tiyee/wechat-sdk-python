"""公众号被动回复内容，字段名对应回复 XML。"""

from typing import Annotated, ClassVar, Optional

from pydantic import BaseModel, ConfigDict, Field

from ..core.request import JSON
from .events import EventMessage
from .messages import Message

_RequiredText = Annotated[str, Field(min_length=1)]


class _Fields(BaseModel):
    model_config = ConfigDict(extra="forbid", frozen=True, hide_input_in_errors=True)


class Reply(_Fields):
    """由 client.callback.reply 写入收发方、时间戳及签名。"""

    _msg_type: ClassVar[str]
    _element: ClassVar[Optional[str]] = None

    def _payload(self, incoming: Message) -> JSON:
        fields = self.model_dump(exclude_none=True)
        return {self._element: fields} if self._element else fields


class TextReply(Reply):
    _msg_type = "text"
    Content: _RequiredText


class ImageReply(Reply):
    _msg_type = "image"
    _element = "Image"
    MediaId: _RequiredText


class VoiceReply(Reply):
    _msg_type = "voice"
    _element = "Voice"
    MediaId: _RequiredText


class VideoReply(Reply):
    _msg_type = "video"
    _element = "Video"
    MediaId: _RequiredText
    Title: Optional[str] = None
    Description: Optional[str] = None


class MusicReply(Reply):
    _msg_type = "music"
    _element = "Music"
    ThumbMediaId: _RequiredText
    Title: Optional[str] = None
    Description: Optional[str] = None
    MusicUrl: Optional[str] = None
    HQMusicUrl: Optional[str] = None


class Article(_Fields):
    Title: str
    Description: str
    PicUrl: str
    Url: str


class NewsReply(Reply):
    _msg_type = "news"
    Articles: Annotated[tuple[Article, ...], Field(min_length=1, max_length=8)]

    def _payload(self, incoming: Message) -> JSON:
        single_article = {"text", "image", "voice", "video", "news", "location"}
        if incoming.MsgType in single_article and len(self.Articles) > 1:
            raise ValueError("This message accepts only one news article")
        return {
            "ArticleCount": len(self.Articles),
            "Articles": {"item": [article.model_dump() for article in self.Articles]},
        }


class _TransferReply(Reply):
    def _payload(self, incoming: Message) -> JSON:
        if isinstance(incoming, EventMessage):
            raise ValueError("Only user messages can be transferred")
        return super()._payload(incoming)


class CustomerServiceReply(_TransferReply):
    _msg_type = "transfer_customer_service"
    _element = "TransInfo"
    KfAccount: Optional[_RequiredText] = None

    def _payload(self, incoming: Message) -> JSON:
        fields = super()._payload(incoming)
        return fields if self.KfAccount is not None else {}


class AIReply(_TransferReply):
    """转接已在微信公众平台开通并完成文章学习的 AI 回复。"""

    _msg_type = "transfer_biz_ai_ivr"
