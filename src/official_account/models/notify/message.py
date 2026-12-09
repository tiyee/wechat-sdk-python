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
    code: Optional[str]
    openid: Optional[str]
    timestamp: Optional[str]
    signature: Optional[str]


class WxCardFields(RequestFields, total=False):
    card_id: Optional[str]
    card_ext: Optional[CardExtFields]


class FilterFields(RequestFields, total=False):
    is_to_all: Optional[Union[bool, str]]
    tag_id: Optional[Union[int, str]]


class MpNewsFields(RequestFields, total=False):
    media_id: Optional[str]


class TextFields(RequestFields, total=False):
    content: Optional[str]


class VoiceFields(RequestFields, total=False):
    media_id: Optional[str]


class ImagesFields(RequestFields, total=False):
    media_ids: Optional[list[JSONValue]]
    recommend: Optional[str]
    title: Optional[str]
    need_open_comment: Optional[JSONNumber]
    only_fans_can_comment: Optional[JSONNumber]


class MpVideoFields(RequestFields, total=False):
    media_id: Optional[str]


class SendAllWxCardFields(RequestFields, total=False):
    card_id: Optional[str]


class ArticlesFields(RequestFields, total=False):
    title: Optional[str]
    author: Optional[str]
    thumb_media_id: Optional[str]
    content: Optional[str]
    content_source_url: Optional[str]
    digest: Optional[str]
    show_cover_pic: Optional[JSONNumber]
    need_open_comment: Optional[JSONNumber]


class MassSendMpVideoFields(RequestFields, total=False):
    media_id: Optional[str]
    title: Optional[str]
    description: Optional[str]


class GetSpeedResponse(BaseResponse):
    speed: Optional[JSONNumber] = Field(None, description="群发速度的级别")
    real_speed: Optional[JSONNumber] = Field(
        None, alias="realspeed", description="群发速度的真实值 单位：万/分钟"
    )


class MassMsgGetResponse(BaseResponse):
    msg_id: Optional[Union[str, int]] = Field(
        None, description="群发消息后返回的消息id"
    )
    msg_status: Optional[str] = Field(
        None,
        description="消息发送后的状态，SEND_SUCCESS表示发送成功，SENDING表示发送中，SEND_FAIL表示发送失败，DELETE表示已删除",
    )


class SendAllResponse(BaseResponse):
    type: Optional[str] = Field(
        None,
        description="媒体文件类型，分别有图片（image）、语音（voice）、视频（video）和缩略图（thumb），次数为news，即图文消息",
    )
    msg_id: Optional[int] = Field(None, description="消息发送任务的ID")
    msg_data_id: Optional[int] = Field(
        None, description="消息的数据ID，，该字段只有在群发图文消息时，才会出现"
    )


class UploadImageResponse(BaseResponse):
    url: Optional[str] = Field(None, description="图片URL")


class UploadNewsMsgResponse(BaseResponse):
    type: Optional[str] = Field(None, description="媒体文件类型，图文消息（news）")
    media_id: Optional[str] = Field(None, description="图文消息上传后获取的唯一标识")
    created_at: Optional[Union[str, int]] = Field(None, description="媒体文件上传时间")


class MassSendResponse(BaseResponse):
    type: Optional[str] = Field(
        None,
        description="媒体文件类型，分别有图片（image）、语音（voice）、视频（video）和缩略图（thumb），次数为news，即图文消息",
    )
    msg_id: Optional[int] = Field(None, description="消息发送任务的ID")
    msg_data_id: Optional[int] = Field(
        None, description="消息的数据ID，，该字段只有在群发图文消息时，才会出现"
    )


class DeleteMassMsgRequest(BaseRequest):
    msg_id: Optional[int] = Field(None, description="发送出去的消息ID。")
    article_idx: Optional[int] = Field(
        0,
        description="要删除的内容在消息中的位置，第一篇编号为1，该字段不填或填0会删除全部内容。",
    )
    url: Optional[str] = Field(
        None, description="要删除的内容url，当msg_id未指定时该参数才生效。"
    )


class MassMsgGetRequest(BaseRequest):
    msg_id: str = Field(description="群发消息后返回的消息id。")


class PreviewRequest(BaseRequest):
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
    speed: int = Field(
        description="群发速率，单位为万条/分钟。级别 0、1、2、3、4 分别对应 80、60、45、30、10。"
    )


class UploadNewsMsgRequest(BaseRequest):
    articles: List[RequestObject[ArticlesFields]] = Field(
        min_length=1, max_length=8, description="图文消息，一个图文消息支持1到8条图文。"
    )


class MassSendRequest(BaseRequest):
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
