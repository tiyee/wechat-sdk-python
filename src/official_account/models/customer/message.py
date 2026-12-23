"""公众号客服消息的数据模型."""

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
    """文本消息的字段.

    Attributes:
        content: 正文内容。
    """

    content: Optional[str]


class ImageFields(RequestFields, total=False):
    """图片消息的字段.

    Attributes:
        media_id: 素材 ID。
    """

    media_id: Optional[str]


class VoiceFields(RequestFields, total=False):
    """语音消息的字段.

    Attributes:
        media_id: 素材 ID。
    """

    media_id: Optional[str]


class VideoFields(RequestFields, total=False):
    """视频消息的字段.

    Attributes:
        media_id: 素材 ID。
        thumb_media_id: 缩略图素材 ID。
        title: 标题。
        description: 描述。
    """

    media_id: Optional[str]
    thumb_media_id: Optional[str]
    title: Optional[str]
    description: Optional[str]


class MusicFields(RequestFields, total=False):
    """音乐消息的字段.

    Attributes:
        title: 标题。
        description: 描述。
        musicurl: 音乐地址。
        hqmusicurl: 高清音乐地址。
        thumb_media_id: 缩略图素材 ID。
    """

    title: Optional[str]
    description: Optional[str]
    musicurl: Optional[str]
    hqmusicurl: Optional[str]
    thumb_media_id: Optional[str]


class ArticlesFields(RequestFields, total=False):
    """图文消息中的文章.

    Attributes:
        title: 标题。
        description: 描述。
        picurl: 图片地址。
        url: 链接地址。
    """

    title: Optional[str]
    description: Optional[str]
    picurl: Optional[str]
    url: Optional[str]


class NewsFields(RequestFields, total=False):
    """图文消息的字段.

    Attributes:
        articles: 图文内容列表。
    """

    articles: Optional[list[ArticlesFields]]


class MpNewsFields(RequestFields, total=False):
    """图文消息内容.

    Attributes:
        media_id: 素材 ID。
    """

    media_id: Optional[str]


class MpNewsArticleFields(RequestFields, total=False):
    """图文消息的单篇文章.

    Attributes:
        article_id: 图文消息 ID。
    """

    article_id: Optional[str]


class ListFields(RequestFields, total=False):
    """列表中的业务条目.

    Attributes:
        id: 标识符。
        content: 正文内容。
    """

    id: Optional[str]
    content: Optional[str]


class MsgMenuFields(RequestFields, total=False):
    """菜单消息的字段.

    Attributes:
        head_content: 头部内容。
        list: 菜单内容。
        tail_content: 尾部内容。
    """

    head_content: Optional[str]
    list: Optional[list[ListFields]]
    tail_content: Optional[str]


class WxCardFields(RequestFields, total=False):
    """卡券信息.

    Attributes:
        card_id: 卡券 ID。
    """

    card_id: Optional[str]


class MiniProgramPageFields(RequestFields, total=False):
    """小程序消息的字段.

    Attributes:
        title: 标题。
        appid: 应用 AppID。
        pagepath: 小程序页面路径。
        thumb_media_id: 缩略图素材 ID。
    """

    title: Optional[str]
    appid: Optional[str]
    pagepath: Optional[str]
    thumb_media_id: Optional[str]


class CustomServiceFields(RequestFields, total=False):
    """以某个客服账号来发消息的字段.

    Attributes:
        kf_account: 客服账号。
    """

    kf_account: Optional[str]


class AiMsgContextFields(RequestFields, total=False):
    """ai 消息上下文的字段.

    Attributes:
        is_ai_msg: 是否为 AI 消息。
    """

    is_ai_msg: Optional[JSONNumber]


class GetMsgListRecordList(BaseResponse):
    """消息内容条目.

    Attributes:
        open_id: 用户openid。
        oper_code: 操作码，2002（客服发送信息），2003（客服接收消息）。协议字段为 opercode。
        text: 聊天记录。
        time: 操作时间。
        worker: 完整客服账号，格式为：账号前缀@公众号微信号。
    """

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
    """按时间段查询客服与用户的聊天记录的响应数据.

    Attributes:
        record_list: 消息内容。协议字段为 recordlist。
        number: 消息数量。
        msg_id: 消息id。协议字段为 msgid。
    """

    record_list: Optional[list[GetMsgListRecordList]] = Field(
        None, alias="recordlist", description="消息内容"
    )
    number: Optional[int] = Field(None, description="消息数量")
    msg_id: Optional[JSONNumber] = Field(None, alias="msgid", description="消息id")


class GetMsgListRequest(BaseRequest):
    """按时间段查询客服与用户的聊天记录的请求参数.

    Attributes:
        start_time: 查询起始时间。协议字段为 starttime。
        end_time: 查询结束时间。协议字段为 endtime。
        msg_id: 消息 ID。协议字段为 msgid。
        number: 本次查询的消息条数。
    """

    start_time: int = Field(alias="starttime", description="查询起始时间。")
    end_time: int = Field(alias="endtime", description="查询结束时间。")
    msg_id: int = Field(alias="msgid", description="消息 ID。")
    number: int = Field(description="本次查询的消息条数。")


class SendCustomMessageRequest(BaseRequest):
    """向指定用户发送文本、图片等客服消息的请求参数.

    Attributes:
        to_user: 用户的 OpenID。协议字段为 touser。
        msg_type: 消息类型。协议字段为 msgtype。
        text: 文本消息，msgtype="text" 时必填。
        image: 图片消息，msgtype="image" 时必填。
        voice: 语音消息，msgtype="voice" 时必填。
        video: 视频消息，msgtype="video" 时必填。
        music: 音乐消息，msgtype="music" 时必填。
        news: 图文消息（点击跳转到外链），msgtype="news" 时必填。
        mp_news: 图文消息（点击跳转到图文消息页面），msgtype="mpnews" 时必填，图文消息条数限制在1条以内，注意，如果图文数超过1，则将会返回错误码45008。
        mp_news_article: 图文消息（点击跳转到图文消息页面），msgtype="mpnewsarticle" 时必填，使用通过 “发布” 系列接口得到的 article_id。
        msg_menu: 菜单消息，msgtype="msgmenu" 时必填。
        wx_card: 卡券信息，msgtype="wxcard"时必填。
        mini_program_page: 小程序消息，msgtype="miniprogrampage"时必填。
        custom_service: 以某个客服账号来发消息。协议字段为 customservice。
        ai_msg_context: ai 消息上下文。协议字段为 aimsgcontext。
        business_id: 子商户ID，普通账号无需传。协议字段为 businessid。
    """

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
    """向用户显示或取消客服正在输入的提示的请求参数.

    Attributes:
        to_user: 用户的 OpenID。协议字段为 touser。
        command: 命令。
        business_id: 子商户 ID，普通账号无需填写。协议字段为 businessid。
    """

    to_user: str = Field(alias="touser", description="用户的 OpenID。")
    command: str = Field(description="命令。")
    business_id: Optional[str] = Field(
        None, alias="businessid", description="子商户 ID，普通账号无需填写。"
    )
