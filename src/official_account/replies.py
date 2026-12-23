"""公众号被动回复内容，字段名对应回复 XML."""

from typing import Annotated, ClassVar, Optional

from pydantic import ConfigDict, Field

from ..core.models import _AliasedFields
from ..core.request import JSON
from .events import EventMessage
from .messages import Message

_RequiredText = Annotated[str, Field(min_length=1)]


class _Fields(_AliasedFields):
    """公众号回复消息的字段约定."""

    model_config = ConfigDict(
        serialize_by_alias=True, extra="forbid", frozen=True, hide_input_in_errors=True
    )


class Reply(_Fields):
    """由 client.callback.reply 写入收发方、时间戳及签名."""

    _msg_type: ClassVar[str]
    _element: ClassVar[Optional[str]] = None

    def _payload(self, incoming: Message) -> JSON:
        """构造被动回复所用的 XML 字段.

        Args:
            incoming (Message): 已验签的来信。

        Returns:
            JSON: 可编码为回复消息的字段。
        """
        fields = self.model_dump(exclude_none=True)
        return {self._element: fields} if self._element else fields


class TextReply(Reply):
    """回复用户的文本内容.

    Attributes:
        content: 正文内容。协议字段为 Content。
    """

    _msg_type = "text"
    content: _RequiredText = Field(alias="Content")


class ImageReply(Reply):
    """回复用户的图片素材.

    Attributes:
        media_id: 素材 ID。协议字段为 MediaId。
    """

    _msg_type = "image"
    _element = "Image"
    media_id: _RequiredText = Field(alias="MediaId")


class VoiceReply(Reply):
    """回复用户的语音素材.

    Attributes:
        media_id: 素材 ID。协议字段为 MediaId。
    """

    _msg_type = "voice"
    _element = "Voice"
    media_id: _RequiredText = Field(alias="MediaId")


class VideoReply(Reply):
    """回复用户的视频素材.

    Attributes:
        media_id: 素材 ID。协议字段为 MediaId。
        title: 标题。协议字段为 Title。
        description: 描述。协议字段为 Description。
    """

    _msg_type = "video"
    _element = "Video"
    media_id: _RequiredText = Field(alias="MediaId")
    title: Optional[str] = Field(None, alias="Title")
    description: Optional[str] = Field(None, alias="Description")


class MusicReply(Reply):
    """回复用户的音乐内容.

    Attributes:
        thumb_media_id: 缩略图素材 ID。协议字段为 ThumbMediaId。
        title: 标题。协议字段为 Title。
        description: 描述。协议字段为 Description。
        music_url: 音乐地址。协议字段为 MusicUrl。
        hq_music_url: 高清音乐地址。协议字段为 HQMusicUrl。
    """

    _msg_type = "music"
    _element = "Music"
    thumb_media_id: _RequiredText = Field(alias="ThumbMediaId")
    title: Optional[str] = Field(None, alias="Title")
    description: Optional[str] = Field(None, alias="Description")
    music_url: Optional[str] = Field(None, alias="MusicUrl")
    hq_music_url: Optional[str] = Field(None, alias="HQMusicUrl")


class Article(_Fields):
    """图文回复中的单篇文章.

    Attributes:
        title: 标题。协议字段为 Title。
        description: 描述。协议字段为 Description。
        pic_url: 图片地址。协议字段为 PicUrl。
        url: 链接地址。协议字段为 Url。
    """

    title: str = Field(alias="Title")
    description: str = Field(alias="Description")
    pic_url: str = Field(alias="PicUrl")
    url: str = Field(alias="Url")


class NewsReply(Reply):
    """回复用户的图文消息.

    Attributes:
        articles: 图文内容列表，最小长度为 1，最大长度为 8。协议字段为 Articles。
    """

    _msg_type = "news"
    articles: Annotated[tuple[Article, ...], Field(min_length=1, max_length=8)] = Field(
        alias="Articles"
    )

    def _payload(self, incoming: Message) -> JSON:
        """构造被动回复所用的 XML 字段.

        Args:
            incoming (Message): 已验签的来信。

        Returns:
            JSON: 可编码为回复消息的字段。
        """
        single_article = {"text", "image", "voice", "video", "news", "location"}
        if incoming.msg_type in single_article and len(self.articles) > 1:
            raise ValueError("This message accepts only one news article")
        return {
            "ArticleCount": len(self.articles),
            "Articles": {"item": [article.model_dump() for article in self.articles]},
        }


class _TransferReply(Reply):
    """将收到的消息转交其他服务."""

    def _payload(self, incoming: Message) -> JSON:
        """构造被动回复所用的 XML 字段.

        Args:
            incoming (Message): 已验签的来信。

        Returns:
            JSON: 可编码为回复消息的字段。
        """
        if isinstance(incoming, EventMessage):
            raise ValueError("Only user messages can be transferred")
        return super()._payload(incoming)


class CustomerServiceReply(_TransferReply):
    """将收到的消息转交公众号客服.

    Attributes:
        kf_account: 客服账号。协议字段为 KfAccount。
    """

    _msg_type = "transfer_customer_service"
    _element = "TransInfo"
    kf_account: Optional[_RequiredText] = Field(None, alias="KfAccount")

    def _payload(self, incoming: Message) -> JSON:
        """构造被动回复所用的 XML 字段.

        Args:
            incoming (Message): 已验签的来信。

        Returns:
            JSON: 可编码为回复消息的字段。
        """
        fields = super()._payload(incoming)
        return fields if self.kf_account is not None else {}


class AIReply(_TransferReply):
    """转接已在微信公众平台开通并完成文章学习的 AI 回复."""

    _msg_type = "transfer_biz_ai_ivr"
