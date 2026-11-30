from typing import Optional

from pydantic import Field

from wechat_sdk.core.models import BaseRequest, BaseResponse, JSONNumber, JSONObject
from wechat_sdk.core.models import StatusResponse as StatusResponse


class GetMsgListRecordList(BaseResponse):
    openid: Optional[str] = Field(None, description="用户openid")
    opercode: Optional[JSONNumber] = Field(
        None, description="操作码，2002（客服发送信息），2003（客服接收消息）"
    )
    text: Optional[str] = Field(None, description="聊天记录")
    time: Optional[int] = Field(None, description="操作时间")
    worker: Optional[str] = Field(
        None, description="完整客服账号，格式为：账号前缀@公众号微信号"
    )


class GetMsgListResponse(BaseResponse):
    recordlist: Optional[list[GetMsgListRecordList]] = Field(
        None, description="消息内容"
    )
    number: Optional[int] = Field(None, description="消息数量")
    msgid: Optional[JSONNumber] = Field(None, description="消息id")


class GetMsgListRequest(BaseRequest):
    starttime: int = Field(description="查询起始时间。")
    endtime: int = Field(description="查询结束时间。")
    msgid: int = Field(description="消息 ID。")
    number: int = Field(description="本次查询的消息条数。")


class SendCustomMessageRequest(BaseRequest):
    touser: str = Field(description="用户的 OpenID。")
    msgtype: str = Field(description="消息类型。")
    text: Optional[JSONObject] = Field(
        None, description='文本消息，msgtype="text" 时必填。'
    )
    image: Optional[JSONObject] = Field(
        None, description='图片消息，msgtype="image" 时必填。'
    )
    voice: Optional[JSONObject] = Field(
        None, description='语音消息，msgtype="voice" 时必填。'
    )
    video: Optional[JSONObject] = Field(
        None, description='视频消息，msgtype="video" 时必填。'
    )
    music: Optional[JSONObject] = Field(
        None, description='音乐消息，msgtype="music" 时必填。'
    )
    news: Optional[JSONObject] = Field(
        None, description='图文消息（点击跳转到外链），msgtype="news" 时必填。'
    )
    mpnews: Optional[JSONObject] = Field(
        None,
        description='图文消息（点击跳转到图文消息页面），msgtype="mpnews" 时必填，图文消息条数限制在1条以内，注意，如果图文数超过1，则将会返回错误码45008。',
    )
    mpnewsarticle: Optional[JSONObject] = Field(
        None,
        description='图文消息（点击跳转到图文消息页面），msgtype="mpnewsarticle" 时必填，使用通过 “发布” 系列接口得到的 article_id。',
    )
    msgmenu: Optional[JSONObject] = Field(
        None, description='菜单消息，msgtype="msgmenu" 时必填。'
    )
    wxcard: Optional[JSONObject] = Field(
        None, description='卡券信息，msgtype="wxcard"时必填。'
    )
    miniprogrampage: Optional[JSONObject] = Field(
        None, description='小程序消息，msgtype="miniprogrampage"时必填。'
    )
    customservice: Optional[JSONObject] = Field(
        None, description="以某个客服账号来发消息。"
    )
    aimsgcontext: Optional[JSONObject] = Field(None, description="ai 消息上下文。")
    businessid: Optional[str] = Field(None, description="子商户ID，普通账号无需传。")


class TypingRequest(BaseRequest):
    touser: str = Field(description="用户的 OpenID。")
    command: str = Field(description="命令。")
    businessid: Optional[str] = Field(None, description="子商户 ID，普通账号无需填写。")
