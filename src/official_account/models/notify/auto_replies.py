from typing import List, Optional

from pydantic import Field

from wechat_sdk.core.models import BaseResponse, JSONNumber
from wechat_sdk.core.models import StatusResponse as StatusResponse


class GetCurrentAutoReplyInfoAddFriendAutoReplyInfo(BaseResponse):
    type: Optional[str] = Field(None, description="自动回复的类型")
    content: Optional[str] = Field(
        None,
        description="对于文本类型，content是文本内容，对于图文、图片、语音、视频类型，content是mediaID",
    )


class GetCurrentAutoReplyInfoMessageDefaultAutoReplyInfo(BaseResponse):
    type: Optional[str] = Field(None, description="自动回复的类型")
    content: Optional[str] = Field(
        None,
        description="对于文本类型，content是文本内容，对于图文、图片、语音、视频类型，content是mediaID",
    )


class GetCurrentAutoReplyInfoKeywordAutoReplyInfoListKeywordListInfo(BaseResponse):
    type: Optional[str] = Field(None, description="自动回复的类型")
    content: Optional[str] = Field(
        None,
        description="对于文本类型，content是文本内容，对于图文、图片、语音、视频类型，content是mediaID",
    )
    match_mode: Optional[str] = Field(
        None,
        description="匹配模式，contain代表消息中含有该关键词即可，equal表示消息内容必须和关键词严格相同",
    )


class GetCurrentAutoReplyInfoKeywordAutoReplyInfoListReplyListInfoNewsInfoList(
    BaseResponse
):
    title: Optional[str] = Field(None, description="图文消息的标题")
    digest: Optional[str] = Field(None, description="摘要")
    author: Optional[str] = Field(None, description="作者")
    show_cover: Optional[JSONNumber] = Field(
        None, description="是否显示封面，0为不显示，1为显示"
    )
    cover_url: Optional[str] = Field(None, description="封面图片的URL")
    content_url: Optional[str] = Field(None, description="正文的URL")
    source_url: Optional[str] = Field(
        None, description="原文的URL，若置空则无查看原文入口"
    )


class GetCurrentAutoReplyInfoKeywordAutoReplyInfoListReplyListInfoNewsInfo(
    BaseResponse
):
    list: Optional[
        List[GetCurrentAutoReplyInfoKeywordAutoReplyInfoListReplyListInfoNewsInfoList]
    ] = Field(None, description="图文消息列表")


class GetCurrentAutoReplyInfoKeywordAutoReplyInfoListReplyListInfo(BaseResponse):
    type: Optional[str] = Field(None, description="自动回复的类型")
    content: Optional[str] = Field(
        None,
        description="对于文本类型，content是文本内容，对于图文、图片、语音、视频类型，content是mediaID",
    )
    news_info: Optional[
        GetCurrentAutoReplyInfoKeywordAutoReplyInfoListReplyListInfoNewsInfo
    ] = Field(None, description="图文消息的信息")


class GetCurrentAutoReplyInfoKeywordAutoReplyInfoList(BaseResponse):
    rule_name: Optional[str] = Field(None, description="规则名称")
    create_time: Optional[int] = Field(None, description="创建时间")
    reply_mode: Optional[str] = Field(
        None,
        description="回复模式，reply_all代表全部回复，random_one代表随机回复其中一条",
    )
    keyword_list_info: Optional[
        list[GetCurrentAutoReplyInfoKeywordAutoReplyInfoListKeywordListInfo]
    ] = Field(None, description="匹配的关键词列表")
    reply_list_info: Optional[
        list[GetCurrentAutoReplyInfoKeywordAutoReplyInfoListReplyListInfo]
    ] = Field(None, description="回复列表")


class GetCurrentAutoReplyInfoKeywordAutoReplyInfo(BaseResponse):
    list: Optional[List[GetCurrentAutoReplyInfoKeywordAutoReplyInfoList]] = Field(
        None, description="自动回复列表"
    )


class GetCurrentAutoReplyInfoResponse(BaseResponse):
    is_add_friend_reply_open: Optional[JSONNumber] = Field(
        None, description="关注后自动回复是否开启(0-未开启 1-开启)"
    )
    is_auto_reply_open: Optional[JSONNumber] = Field(
        None,
        alias="is_autoreply_open",
        description="消息自动回复是否开启(0-未开启 1-开启)",
    )
    add_friend_auto_reply_info: Optional[
        GetCurrentAutoReplyInfoAddFriendAutoReplyInfo
    ] = Field(
        None, alias="add_friend_autoreply_info", description="关注后自动回复的信息"
    )
    message_default_auto_reply_info: Optional[
        GetCurrentAutoReplyInfoMessageDefaultAutoReplyInfo
    ] = Field(
        None, alias="message_default_autoreply_info", description="消息自动回复的信息"
    )
    keyword_auto_reply_info: Optional[GetCurrentAutoReplyInfoKeywordAutoReplyInfo] = (
        Field(None, alias="keyword_autoreply_info", description="关键词自动回复的信息")
    )
