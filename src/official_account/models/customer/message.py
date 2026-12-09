from typing import Optional

from pydantic import Field

from ....core.models import (
    BaseRequest,
    BaseResponse,
    JSONNumber,
    RequestFields,
    RequestObject,
)
from ....core.models import StatusResponse as StatusResponse


class TextFields(RequestFields, total=False):
    content: Optional[str]


class ImageFields(RequestFields, total=False):
    media_id: Optional[str]


class VoiceFields(RequestFields, total=False):
    media_id: Optional[str]


class VideoFields(RequestFields, total=False):
    media_id: Optional[str]
    thumb_media_id: Optional[str]
    title: Optional[str]
    description: Optional[str]


class MusicFields(RequestFields, total=False):
    title: Optional[str]
    description: Optional[str]
    musicurl: Optional[str]
    hqmusicurl: Optional[str]
    thumb_media_id: Optional[str]


class ArticlesFields(RequestFields, total=False):
    title: Optional[str]
    description: Optional[str]
    picurl: Optional[str]
    url: Optional[str]


class NewsFields(RequestFields, total=False):
    articles: Optional[list[ArticlesFields]]


class MpNewsFields(RequestFields, total=False):
    media_id: Optional[str]


class MpNewsArticleFields(RequestFields, total=False):
    article_id: Optional[str]


class ListFields(RequestFields, total=False):
    id: Optional[str]
    content: Optional[str]


class MsgMenuFields(RequestFields, total=False):
    head_content: Optional[str]
    list: Optional[list[ListFields]]
    tail_content: Optional[str]


class WxCardFields(RequestFields, total=False):
    card_id: Optional[str]


class MiniProgramPageFields(RequestFields, total=False):
    title: Optional[str]
    appid: Optional[str]
    pagepath: Optional[str]
    thumb_media_id: Optional[str]


class CustomServiceFields(RequestFields, total=False):
    kf_account: Optional[str]


class AiMsgContextFields(RequestFields, total=False):
    is_ai_msg: Optional[JSONNumber]


class GetMsgListRecordList(BaseResponse):
    open_id: Optional[str] = Field(None, alias="openid", description="用户openid")
    oper_code: Optional[JSONNumber] = Field(
        None,
        alias="opercode",
        description="操作码，2002（客服发送信息），2003（客服接收消息）",
    )
    text: Optional[str] = Field(None, description="聊天记录")
    time: Optional[int] = Field(None, description="操作时间")
    worker: Optional[str] = Field(
        None, description="完整客服账号，格式为：账号前缀@公众号微信号"
    )


class GetMsgListResponse(BaseResponse):
    record_list: Optional[list[GetMsgListRecordList]] = Field(
        None, alias="recordlist", description="消息内容"
    )
    number: Optional[int] = Field(None, description="消息数量")
    msg_id: Optional[JSONNumber] = Field(None, alias="msgid", description="消息id")


class GetMsgListRequest(BaseRequest):
    start_time: int = Field(alias="starttime", description="查询起始时间。")
    end_time: int = Field(alias="endtime", description="查询结束时间。")
    msg_id: int = Field(alias="msgid", description="消息 ID。")
    number: int = Field(description="本次查询的消息条数。")


class SendCustomMessageRequest(BaseRequest):
    to_user: str = Field(alias="touser", description="用户的 OpenID。")
    msg_type: str = Field(alias="msgtype", description="消息类型。")
    text: Optional[RequestObject[TextFields]] = Field(
        None, description='文本消息，msgtype="text" 时必填。'
    )
    image: Optional[RequestObject[ImageFields]] = Field(
        None, description='图片消息，msgtype="image" 时必填。'
    )
    voice: Optional[RequestObject[VoiceFields]] = Field(
        None, description='语音消息，msgtype="voice" 时必填。'
    )
    video: Optional[RequestObject[VideoFields]] = Field(
        None, description='视频消息，msgtype="video" 时必填。'
    )
    music: Optional[RequestObject[MusicFields]] = Field(
        None, description='音乐消息，msgtype="music" 时必填。'
    )
    news: Optional[RequestObject[NewsFields]] = Field(
        None, description='图文消息（点击跳转到外链），msgtype="news" 时必填。'
    )
    mp_news: Optional[RequestObject[MpNewsFields]] = Field(
        None,
        alias="mpnews",
        description='图文消息（点击跳转到图文消息页面），msgtype="mpnews" 时必填，图文消息条数限制在1条以内，注意，如果图文数超过1，则将会返回错误码45008。',
    )
    mp_news_article: Optional[RequestObject[MpNewsArticleFields]] = Field(
        None,
        alias="mpnewsarticle",
        description='图文消息（点击跳转到图文消息页面），msgtype="mpnewsarticle" 时必填，使用通过 “发布” 系列接口得到的 article_id。',
    )
    msg_menu: Optional[RequestObject[MsgMenuFields]] = Field(
        None, alias="msgmenu", description='菜单消息，msgtype="msgmenu" 时必填。'
    )
    wx_card: Optional[RequestObject[WxCardFields]] = Field(
        None, alias="wxcard", description='卡券信息，msgtype="wxcard"时必填。'
    )
    mini_program_page: Optional[RequestObject[MiniProgramPageFields]] = Field(
        None,
        alias="miniprogrampage",
        description='小程序消息，msgtype="miniprogrampage"时必填。',
    )
    custom_service: Optional[RequestObject[CustomServiceFields]] = Field(
        None, alias="customservice", description="以某个客服账号来发消息。"
    )
    ai_msg_context: Optional[RequestObject[AiMsgContextFields]] = Field(
        None, alias="aimsgcontext", description="ai 消息上下文。"
    )
    business_id: Optional[str] = Field(
        None, alias="businessid", description="子商户ID，普通账号无需传。"
    )


class TypingRequest(BaseRequest):
    to_user: str = Field(alias="touser", description="用户的 OpenID。")
    command: str = Field(description="命令。")
    business_id: Optional[str] = Field(
        None, alias="businessid", description="子商户 ID，普通账号无需填写。"
    )
