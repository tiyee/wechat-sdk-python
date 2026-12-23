"""公众号通知消息的数据模型."""

from typing import Annotated, List, Optional, Union

from pydantic import Field

from ....core.models import (
    BaseRequest,
    BaseResponse,
    JSONNumber,
    JSONObject,
    JSONValue,
    RequestFields,
    RequestObject,
    max_utf8_bytes,
)
from ....core.models import StatusResponse as StatusResponse


class CardExtFields(RequestFields, total=False):
    """卡券的扩展参数.

    Attributes:
        code: 用户卡券码。
        openid: 用户 OpenID。
        timestamp: 时间戳。
        signature: 签名。
    """

    code: Optional[str]
    openid: Optional[str]
    timestamp: Optional[str]
    signature: Optional[str]


class WxCardFields(RequestFields, total=False):
    """卡券消息的字段.

    Attributes:
        card_id: 卡券 ID。
        card_ext: 卡券扩展信息。
    """

    card_id: Optional[str]
    card_ext: Optional[CardExtFields]


class FilterFields(RequestFields, total=False):
    """目标范围的筛选条件.

    Attributes:
        is_to_all: 是否面向所有人。
        tag_id: 标签 ID。
    """

    is_to_all: Optional[Union[bool, str]]
    tag_id: Optional[Union[int, str]]


class MpNewsFields(RequestFields, total=False):
    """图文消息的字段.

    Attributes:
        media_id: 素材 ID。
    """

    media_id: Optional[str]


class TextFields(RequestFields, total=False):
    """文本消息的字段.

    Attributes:
        content: 正文内容。
    """

    content: Optional[str]


class VoiceFields(RequestFields, total=False):
    """语音消息的字段.

    Attributes:
        media_id: 素材 ID。
    """

    media_id: Optional[str]


class ImagesFields(RequestFields, total=False):
    """图片消息的字段.

    Attributes:
        media_ids: 素材 ID 列表。
        recommend: 推荐信息。
        title: 标题。
        need_open_comment: 是否打开评论，0 不打开，1 打开。
        only_fans_can_comment: 0 所有人可评论，1 粉丝才可评论。
    """

    media_ids: Optional[list[JSONValue]]
    recommend: Optional[str]
    title: Optional[str]
    need_open_comment: Optional[JSONNumber]
    only_fans_can_comment: Optional[JSONNumber]


class MpVideoFields(RequestFields, total=False):
    """视频消息的字段.

    Attributes:
        media_id: 素材 ID。
    """

    media_id: Optional[str]


class SendAllWxCardFields(RequestFields, total=False):
    """卡券消息的字段.

    Attributes:
        card_id: 卡券 ID。
    """

    card_id: Optional[str]


class ArticlesFields(RequestFields, total=False):
    """图文消息条目.

    Attributes:
        title: 标题。
        author: 作者。
        thumb_media_id: 缩略图素材 ID。
        content: 正文内容。
        content_source_url: 原文链接。
        digest: 图文消息的描述，如本字段为空，则默认抓取正文前 64 个字。
        show_cover_pic: 是否显示封面，1 为显示，0 为不显示。
        need_open_comment: 是否打开评论，0 不打开，1 打开。
    """

    title: Optional[str]
    author: Optional[str]
    thumb_media_id: Optional[str]
    content: Optional[str]
    content_source_url: Optional[str]
    digest: Optional[str]
    show_cover_pic: Optional[JSONNumber]
    need_open_comment: Optional[JSONNumber]


class MassSendMpVideoFields(RequestFields, total=False):
    """视频消息的字段.

    Attributes:
        media_id: 素材 ID。
        title: 标题。
        description: 描述。
    """

    media_id: Optional[str]
    title: Optional[str]
    description: Optional[str]


class GetSpeedResponse(BaseResponse):
    """查询账号当前的消息群发速度的响应数据.

    Attributes:
        speed: 群发速度的级别。
        real_speed: 群发速度的真实值 单位：万/分钟。协议字段为 realspeed。
    """

    speed: Optional[JSONNumber] = Field(None, description="群发速度的级别")
    real_speed: Optional[JSONNumber] = Field(
        None, alias="realspeed", description="群发速度的真实值 单位：万/分钟"
    )


class MassMsgGetResponse(BaseResponse):
    """根据消息 ID 查询群发任务的发送状态的响应数据.

    Attributes:
        msg_id: 群发消息后返回的消息id。
        msg_status: 消息发送后的状态，SEND_SUCCESS表示发送成功，SENDING表示发送中，SEND_FAIL表示发送失败，DELETE表示已删除。
    """

    msg_id: Optional[Union[str, int]] = Field(
        None, description="群发消息后返回的消息id"
    )
    msg_status: Optional[str] = Field(
        None,
        description="消息发送后的状态，SEND_SUCCESS表示发送成功，SENDING表示发送中，SEND_FAIL表示发送失败，DELETE表示已删除",
    )


class SendAllResponse(BaseResponse):
    """向指定标签下的用户或全部关注者群发消息的响应数据.

    Attributes:
        type: 媒体文件类型，分别有图片（image）、语音（voice）、视频（video）和缩略图（thumb），次数为news，即图文消息。
        msg_id: 消息发送任务的ID。
        msg_data_id: 消息的数据ID，，该字段只有在群发图文消息时，才会出现。
    """

    type: Optional[str] = Field(
        None,
        description="媒体文件类型，分别有图片（image）、语音（voice）、视频（video）和缩略图（thumb），次数为news，即图文消息",
    )
    msg_id: Optional[int] = Field(None, description="消息发送任务的ID")
    msg_data_id: Optional[int] = Field(
        None, description="消息的数据ID，，该字段只有在群发图文消息时，才会出现"
    )


class UploadImageResponse(BaseResponse):
    """上传文章或贴图中使用的图片，并返回可插入正文的图片 URL的响应数据.

    Attributes:
        url: 图片URL。
    """

    url: Optional[str] = Field(None, description="图片URL")


class UploadNewsMsgResponse(BaseResponse):
    """上传旧版群发接口使用的图文消息素材的响应数据.

    Attributes:
        type: 媒体文件类型，图文消息（news）。
        media_id: 图文消息上传后获取的唯一标识。
        created_at: 媒体文件上传时间。
    """

    type: Optional[str] = Field(None, description="媒体文件类型，图文消息（news）")
    media_id: Optional[str] = Field(None, description="图文消息上传后获取的唯一标识")
    created_at: Optional[Union[str, int]] = Field(None, description="媒体文件上传时间")


class MassSendResponse(BaseResponse):
    """向 OpenID 列表中的用户群发消息的响应数据.

    Attributes:
        type: 媒体文件类型，分别有图片（image）、语音（voice）、视频（video）和缩略图（thumb），次数为news，即图文消息。
        msg_id: 消息发送任务的ID。
        msg_data_id: 消息的数据ID，，该字段只有在群发图文消息时，才会出现。
    """

    type: Optional[str] = Field(
        None,
        description="媒体文件类型，分别有图片（image）、语音（voice）、视频（video）和缩略图（thumb），次数为news，即图文消息",
    )
    msg_id: Optional[int] = Field(None, description="消息发送任务的ID")
    msg_data_id: Optional[int] = Field(
        None, description="消息的数据ID，，该字段只有在群发图文消息时，才会出现"
    )


class DeleteMassMsgRequest(BaseRequest):
    """根据消息 ID 删除已群发的消息的请求参数.

    Attributes:
        msg_id: 发送出去的消息ID。
        article_idx: 要删除的内容在消息中的位置，第一篇编号为1，该字段不填或填0会删除全部内容。
        url: 要删除的内容url，当msg_id未指定时该参数才生效。
    """

    msg_id: Optional[int] = Field(None, description="发送出去的消息ID。")
    article_idx: Optional[int] = Field(
        0,
        description="要删除的内容在消息中的位置，第一篇编号为1，该字段不填或填0会删除全部内容。",
    )
    url: Optional[str] = Field(
        None, description="要删除的内容url，当msg_id未指定时该参数才生效。"
    )


class MassMsgGetRequest(BaseRequest):
    """根据消息 ID 查询群发任务的发送状态的请求参数.

    Attributes:
        msg_id: 群发消息后返回的消息id。
    """

    msg_id: str = Field(description="群发消息后返回的消息id。")


class PreviewRequest(BaseRequest):
    """将待群发的消息发给指定用户，以便在手机上预览的请求参数.

    Attributes:
        to_user: 接收消息用户对应该公众号的openid（touser、towxname二选一）。
        to_wx_name: 接收消息用户微信号，实现对微信号的预览（touser、towxname二选一）。
        msg_type: 群发的消息类型，文章为mpnews，文本消息为text，语音为voice，音乐为music，贴图为image，视频为mpvideo，卡券为wxcard。协议字段为 msgtype。
        mp_news: 文章。协议字段为 mpnews。
        text: 文本消息。
        voice: 语音消息。
        music: 音乐消息。
        image: 贴图消息。
        mp_video: 视频消息。协议字段为 mpvideo。
        wx_card: 卡券消息。协议字段为 wxcard。
    """

    to_user: Optional[str] = Field(
        None,
        alias="touser",
        description="接收消息用户对应该公众号的openid（touser、towxname二选一）。",
    )
    to_wx_name: Optional[str] = Field(
        None,
        alias="towxname",
        description="接收消息用户微信号，实现对微信号的预览（touser、towxname二选一）。",
    )
    msg_type: str = Field(
        alias="msgtype",
        description="群发的消息类型，文章为mpnews，文本消息为text，语音为voice，音乐为music，贴图为image，视频为mpvideo，卡券为wxcard。",
    )
    mp_news: Optional[JSONObject] = Field(None, alias="mpnews", description="文章。")
    text: Optional[JSONObject] = Field(None, description="文本消息。")
    voice: Optional[JSONObject] = Field(None, description="语音消息。")
    music: Optional[JSONObject] = Field(None, description="音乐消息。")
    image: Optional[JSONObject] = Field(None, description="贴图消息。")
    mp_video: Optional[JSONObject] = Field(
        None, alias="mpvideo", description="视频消息。"
    )
    wx_card: Optional[RequestObject[WxCardFields]] = Field(
        None, alias="wxcard", description="卡券消息。"
    )


class SendAllRequest(BaseRequest):
    """向指定标签下的用户或全部关注者群发消息的请求参数.

    Attributes:
        filter: 用于设定图文消息的接收者。
        msg_type: 群发的消息类型，图文消息为mpnews，文本消息为text，语音为voice，音乐为music，图片为image，视频为mpvideo，卡券为wxcard。协议字段为 msgtype。
        mp_news: 图文消息。协议字段为 mpnews。
        text: 文本消息。
        voice: 语音消息。
        images: 图片消息。
        mp_video: 视频消息。协议字段为 mpvideo。
        wx_card: 卡券消息。协议字段为 wxcard。
        client_msg_id: 开发者侧群发msgid，长度限制32字节，如不填，则后台默认以群发范围和群发内容的摘要值做为 clientmsgid。
        send_ignore_reprint: 是否继续发送被判定为转载的内容。
    """

    filter: RequestObject[FilterFields] = Field(
        description="用于设定图文消息的接收者。"
    )
    msg_type: str = Field(
        alias="msgtype",
        description="群发的消息类型，图文消息为mpnews，文本消息为text，语音为voice，音乐为music，图片为image，视频为mpvideo，卡券为wxcard。",
    )
    mp_news: Optional[RequestObject[MpNewsFields]] = Field(
        None, alias="mpnews", description="图文消息。"
    )
    text: Optional[RequestObject[TextFields]] = Field(None, description="文本消息。")
    voice: Optional[RequestObject[VoiceFields]] = Field(None, description="语音消息。")
    images: Optional[RequestObject[ImagesFields]] = Field(
        None, description="图片消息。"
    )
    mp_video: Optional[RequestObject[MpVideoFields]] = Field(
        None, alias="mpvideo", description="视频消息。"
    )
    wx_card: Optional[RequestObject[SendAllWxCardFields]] = Field(
        None, alias="wxcard", description="卡券消息。"
    )
    client_msg_id: Optional[Annotated[str, max_utf8_bytes(32)]] = Field(
        None,
        alias="clientmsgid",
        description="开发者侧群发msgid，长度限制32字节，如不填，则后台默认以群发范围和群发内容的摘要值做为 clientmsgid。",
    )
    send_ignore_reprint: Optional[int] = Field(
        None, description="是否继续发送被判定为转载的内容。"
    )


class SetSpeedRequest(BaseRequest):
    """调整账号的消息群发速度的请求参数.

    Attributes:
        speed: 群发速率，单位为万条/分钟。级别 0、1、2、3、4 分别对应 80、60、45、30、10。
    """

    speed: int = Field(
        description="群发速率，单位为万条/分钟。级别 0、1、2、3、4 分别对应 80、60、45、30、10。"
    )


class UploadNewsMsgRequest(BaseRequest):
    """上传旧版群发接口使用的图文消息素材的请求参数.

    Attributes:
        articles: 图文消息，一个图文消息支持1到8条图文。
    """

    articles: List[RequestObject[ArticlesFields]] = Field(
        min_length=1, max_length=8, description="图文消息，一个图文消息支持1到8条图文。"
    )


class MassSendRequest(BaseRequest):
    """向 OpenID 列表中的用户群发消息的请求参数.

    Attributes:
        to_user: 填写图文消息的接收者，一串OpenID列表，OpenID最少2个，最多10000个。协议字段为 touser。
        msg_type: 群发的消息类型，图文消息为mpnews，文本消息为text，语音为voice，音乐为music，图片为image，视频为video，卡券为wxcard。协议字段为 msgtype。
        send_ignore_reprint: 图文消息被判定为转载时，是否继续群发。 1为继续群发（转载），0为停止群发。 该参数默认为0。
        mp_news: 图文消息。协议字段为 mpnews。
        text: 文本消息。
        voice: 语音消息。
        images: 图片消息。
        mp_video: 视频消息。协议字段为 mpvideo。
        wx_card: 卡券消息。协议字段为 wxcard。
        client_msg_id: 开发者侧群发msgid，长度限制32字节，如不填，则后台默认以群发范围和群发内容的摘要值做为 clientmsgid。
    """

    to_user: List[str] = Field(
        alias="touser",
        min_length=2,
        max_length=10000,
        description="填写图文消息的接收者，一串OpenID列表，OpenID最少2个，最多10000个。",
    )
    msg_type: str = Field(
        alias="msgtype",
        description="群发的消息类型，图文消息为mpnews，文本消息为text，语音为voice，音乐为music，图片为image，视频为video，卡券为wxcard。",
    )
    send_ignore_reprint: Optional[int] = Field(
        0,
        description="图文消息被判定为转载时，是否继续群发。 1为继续群发（转载），0为停止群发。 该参数默认为0。",
    )
    mp_news: Optional[RequestObject[MpNewsFields]] = Field(
        None, alias="mpnews", description="图文消息。"
    )
    text: Optional[RequestObject[TextFields]] = Field(None, description="文本消息。")
    voice: Optional[RequestObject[VoiceFields]] = Field(None, description="语音消息。")
    images: Optional[RequestObject[ImagesFields]] = Field(
        None, description="图片消息。"
    )
    mp_video: Optional[RequestObject[MassSendMpVideoFields]] = Field(
        None, alias="mpvideo", description="视频消息。"
    )
    wx_card: Optional[RequestObject[SendAllWxCardFields]] = Field(
        None, alias="wxcard", description="卡券消息。"
    )
    client_msg_id: Optional[Annotated[str, max_utf8_bytes(32)]] = Field(
        None,
        alias="clientmsgid",
        description="开发者侧群发msgid，长度限制32字节，如不填，则后台默认以群发范围和群发内容的摘要值做为 clientmsgid。",
    )
