"""公众号通知自动回复的数据模型."""

from typing import List, Optional

from pydantic import Field

from ....core.models import BaseResponse, JSONNumber
from ....core.models import StatusResponse as StatusResponse


class GetCurrentAutoReplyInfoAddFriendAutoReplyInfo(BaseResponse):
    """关注后自动回复信息.

    Attributes:
        type: 自动回复的类型。
        content: 对于文本类型，content是文本内容，对于图文、图片、语音、视频类型，content是mediaID。
    """

    type: Optional[str] = Field(None, description="自动回复的类型")
    content: Optional[str] = Field(
        None,
        description="对于文本类型，content是文本内容，对于图文、图片、语音、视频类型，content是mediaID",
    )


class GetCurrentAutoReplyInfoMessageDefaultAutoReplyInfo(BaseResponse):
    """消息自动回复信息.

    Attributes:
        type: 自动回复的类型。
        content: 对于文本类型，content是文本内容，对于图文、图片、语音、视频类型，content是mediaID。
    """

    type: Optional[str] = Field(None, description="自动回复的类型")
    content: Optional[str] = Field(
        None,
        description="对于文本类型，content是文本内容，对于图文、图片、语音、视频类型，content是mediaID",
    )


class GetCurrentAutoReplyInfoKeywordAutoReplyInfoListKeywordListInfo(BaseResponse):
    """匹配的关键词条目.

    Attributes:
        type: 自动回复的类型。
        content: 对于文本类型，content是文本内容，对于图文、图片、语音、视频类型，content是mediaID。
        match_mode: 匹配模式，contain代表消息中含有该关键词即可，equal表示消息内容必须和关键词严格相同。
    """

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
    """图文消息条目.

    Attributes:
        title: 图文消息的标题。
        digest: 摘要。
        author: 作者。
        show_cover: 是否显示封面，0为不显示，1为显示。
        cover_url: 封面图片的URL。
        content_url: 正文的URL。
        source_url: 原文的URL，若置空则无查看原文入口。
    """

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
    """图文消息信息.

    Attributes:
        list: 图文消息列表。
    """

    list: Optional[
        List[GetCurrentAutoReplyInfoKeywordAutoReplyInfoListReplyListInfoNewsInfoList]
    ] = Field(None, description="图文消息列表")


class GetCurrentAutoReplyInfoKeywordAutoReplyInfoListReplyListInfo(BaseResponse):
    """回复条目.

    Attributes:
        type: 自动回复的类型。
        content: 对于文本类型，content是文本内容，对于图文、图片、语音、视频类型，content是mediaID。
        news_info: 图文消息的信息。
    """

    type: Optional[str] = Field(None, description="自动回复的类型")
    content: Optional[str] = Field(
        None,
        description="对于文本类型，content是文本内容，对于图文、图片、语音、视频类型，content是mediaID",
    )
    news_info: Optional[
        GetCurrentAutoReplyInfoKeywordAutoReplyInfoListReplyListInfoNewsInfo
    ] = Field(None, description="图文消息的信息")


class GetCurrentAutoReplyInfoKeywordAutoReplyInfoList(BaseResponse):
    """自动回复条目.

    Attributes:
        rule_name: 规则名称。
        create_time: 创建时间。
        reply_mode: 回复模式，reply_all代表全部回复，random_one代表随机回复其中一条。
        keyword_list_info: 匹配的关键词列表。
        reply_list_info: 回复列表。
    """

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
    """关键词自动回复信息.

    Attributes:
        list: 自动回复列表。
    """

    list: Optional[List[GetCurrentAutoReplyInfoKeywordAutoReplyInfoList]] = Field(
        None, description="自动回复列表"
    )


class GetCurrentAutoReplyInfoResponse(BaseResponse):
    """查询关注后回复、消息回复和关键词回复的当前配置的响应数据.

    Attributes:
        is_add_friend_reply_open: 关注后自动回复是否开启(0-未开启 1-开启)。
        is_auto_reply_open: 消息自动回复是否开启(0-未开启 1-开启)。协议字段为 is_autoreply_open。
        add_friend_auto_reply_info: 关注后自动回复的信息。协议字段为 add_friend_autoreply_info。
        message_default_auto_reply_info: 消息自动回复的信息。协议字段为 message_default_autoreply_info。
        keyword_auto_reply_info: 关键词自动回复的信息。协议字段为 keyword_autoreply_info。
    """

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
