from typing import Optional, Union

from pydantic import Field

from wechat_sdk.core.models import BaseRequest, BaseResponse, JSONNumber, JSONObject
from wechat_sdk.core.models import StatusResponse as StatusResponse
from wechat_sdk.core.models.account import (
    CustomerServiceListParams as CustomerServiceListParams,
)
from wechat_sdk.core.models.account import MediaIdParams as MediaIdParams
from wechat_sdk.core.models.account import MediaTypeParams as MediaTypeParams


class CustomerServiceAdminParams(BaseRequest):
    kf_open_id: str = Field(alias="kf_openid", min_length=1, description="账号openid")
    business_id: Optional[str] = Field(
        None, description="客服子商户的business_id，对于普通账号客服不需要填business_id"
    )


class GetKfListKfList(BaseResponse):
    kf_account: Optional[str] = Field(
        None, description="完整客服账号，格式为：账号前缀@公众号微信号"
    )
    kf_nick: Optional[str] = Field(None, description="客服昵称")
    kf_id: Optional[str] = Field(None, description="客服编号")
    kf_head_img_url: Optional[str] = Field(
        None, alias="kf_headimgurl", description="客服头像"
    )
    kf_wx: Optional[str] = Field(
        None, description="如果客服账号已绑定了客服人员微信号， 则此处显示微信号"
    )
    invite_wx: Optional[str] = Field(
        None,
        description="如果客服账号尚未绑定微信号，但是已经发起了一个绑定邀请， 则此处显示绑定邀请的微信号",
    )
    invite_expire_time: Optional[str] = Field(
        None,
        description="如果客服账号尚未绑定微信号，但是已经发起过一个绑定邀请， 邀请的过期时间，为unix 时间戳",
    )
    invite_status: Optional[str] = Field(
        None,
        description="邀请的状态，有等待确认“waiting”，被拒绝“rejected”， 过期“expired”",
    )
    kf_open_id: Optional[str] = Field(None, alias="kf_openid", description="客服openid")


class GetKfListKfOnlineList(BaseResponse):
    kf_account: Optional[str] = Field(None, description="客服账号")
    kf_head_img_url: Optional[str] = Field(
        None, alias="kf_headimgurl", description="客服头像链接"
    )
    kf_id: Optional[str] = Field(None, description="客服编号")
    kf_nick: Optional[str] = Field(None, description="客服昵称")
    kf_wx: Optional[str] = Field(None, description="客服绑定的微信号")
    kf_open_id: Optional[str] = Field(
        None, alias="kf_openid", description="客服的 OpenID"
    )
    status: Optional[int] = Field(None, description="客服在线状态")
    accepted_case: Optional[int] = Field(None, ge=0, description="已接入的会话数")


class GetKfListResponse(BaseResponse):
    kf_list: Optional[list[GetKfListKfList]] = Field(None, description="客服列表")
    kf_online_list: Optional[list[GetKfListKfOnlineList]] = Field(
        None, description="在线客服列表"
    )


class GetMediaResponse(BaseResponse):
    video_url: Optional[str] = Field(None, description="视频消息素材下载地址")


class GetOnlineKfListKfOnlineList(BaseResponse):
    kf_account: Optional[str] = Field(
        None, description="完整客服账号，格式为：账号前缀@公众号微信号"
    )
    status: Optional[int] = Field(
        None, description="客服在线状态，目前为：0-不在线，1-web 在线"
    )
    kf_id: Optional[Union[int, str]] = Field(None, description="客服编号")
    accepted_case: Optional[JSONNumber] = Field(
        None, description="客服当前正在接待的会话数"
    )
    kf_open_id: Optional[str] = Field(None, alias="kf_openid", description="客服openid")


class GetOnlineKfListResponse(BaseResponse):
    kf_online_list: Optional[list[GetOnlineKfListKfOnlineList]] = Field(
        None, description="在线客服列表"
    )


class UploadTempMediaResponse(BaseResponse):
    type: Optional[str] = Field(None, description="媒体文件类型")
    media_id: Optional[str] = Field(None, description="媒体文件标识")
    created_at: Optional[int] = Field(None, description="上传时间戳")


class AddKfAccountRequest(BaseRequest):
    kf_account: str = Field(
        pattern=r"^[A-Za-z0-9_]{1,10}@[^@]{1,30}$",
        description="完整客服账号，格式为：账号前缀@公众号微信号，账号前缀最多10个字符，必须是英文、数字字符或者下划线，后缀为公众号微信号，长度不超过30个字符。",
    )
    nickname: str = Field(max_length=16, description="客服昵称，最长16个字。")
    business_id: Optional[str] = Field(
        None,
        description="客服子商户的business_id，对于普通账号客服不需要填business_id。",
    )


class DelKfAccountRequest(BaseRequest):
    kf_account: str = Field(description="完整客服帐号，格式为：帐号前缀@公众号微信号。")
    business_id: Optional[str] = Field(
        None,
        description="客服子商户的business_id，对于普通账号客服不需要填business_id。",
    )


class SendCustomMessageRequest(BaseRequest):
    to_user: str = Field(alias="touser", description="用户的 OpenID。")
    msg_type: str = Field(alias="msgtype", description="消息类型。")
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
    mp_news: Optional[JSONObject] = Field(
        None,
        alias="mpnews",
        description='图文消息（点击跳转到图文消息页面），msgtype="mpnews" 时必填，图文消息条数限制在1条以内，注意，如果图文数超过1，则将会返回错误码45008。',
    )
    mp_news_article: Optional[JSONObject] = Field(
        None,
        alias="mpnewsarticle",
        description='图文消息（点击跳转到图文消息页面），msgtype="mpnewsarticle" 时必填，使用通过 “发布” 系列接口得到的 article_id。',
    )
    msg_menu: Optional[JSONObject] = Field(
        None, alias="msgmenu", description='菜单消息，msgtype="msgmenu" 时必填。'
    )
    wx_card: Optional[JSONObject] = Field(
        None, alias="wxcard", description='卡券信息，msgtype="wxcard"时必填。'
    )
    mini_program_page: Optional[JSONObject] = Field(
        None,
        alias="miniprogrampage",
        description='小程序消息，msgtype="miniprogrampage"时必填。',
    )
    custom_service: Optional[JSONObject] = Field(
        None, alias="customservice", description="以某个客服账号来发消息。"
    )
    ai_msg_context: Optional[JSONObject] = Field(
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
