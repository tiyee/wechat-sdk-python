# Generated from src/official_account/api/customer/message.py by tools/generate_aio_api.py.
"""微信公众号 customer/message 接口。"""

from typing import Optional

from wechat_sdk.core.request import renamed_keywords, validate_request
from wechat_sdk.core.responses import response_parser
from wechat_sdk.official_account.aio_api._base import OfficialAccountAPI
from wechat_sdk.official_account.models.customer.message import (
    GetMsgListRequest,
    GetMsgListResponse,
    SendCustomMessageRequest,
    StatusResponse,
    TypingRequest,
)

from ....core.request import JSON


class MessageAPI(OfficialAccountAPI):
    @renamed_keywords(starttime="start_time", endtime="end_time", msgid="msg_id")
    @validate_request
    async def get_msg_list(
        self, start_time: int, end_time: int, msg_id: int, number: int
    ) -> GetMsgListResponse:
        """接口英文名：getMsgList

        该接口用于按时间段查询客服与用户的聊天记录。

        :param start_time: 查询起始时间。
        :type start_time: int
        :param end_time: 查询结束时间。
        :type end_time: int
        :param msg_id: 消息 ID。
        :type msg_id: int
        :param number: 本次查询的消息条数。
        :type number: int
        :returns: GetMsgListResponse 对象，包含 record_list、number、msg_id。
        :rtype: GetMsgListResponse

        适用账号：公众号（仅认证）、服务号（仅认证）。
        按官方请求示例发送查询时段、消息游标与条数。
        官方页面：https://developers.weixin.qq.com/doc/subscription/api/customer/message/api_getmsglist.html
        Markdown：https://developers.weixin.qq.com/doc/subscription/api/customer/message/api_getmsglist.md
        服务号页面：https://developers.weixin.qq.com/doc/service/api/customer/message/api_getmsglist.html
        服务号 Markdown：https://developers.weixin.qq.com/doc/service/api/customer/message/api_getmsglist.md
        """
        return await self._arequest(
            "POST",
            "/customservice/msgrecord/getmsglist",
            json=GetMsgListRequest(
                start_time=start_time, end_time=end_time, msg_id=msg_id, number=number
            ).to_payload(),
            result_processor=response_parser(GetMsgListResponse),
        )

    @renamed_keywords(
        touser="to_user",
        msgtype="msg_type",
        mpnews="mp_news",
        mpnewsarticle="mp_news_article",
        msgmenu="msg_menu",
        wxcard="wx_card",
        miniprogrampage="mini_program_page",
        customservice="custom_service",
        aimsgcontext="ai_msg_context",
        businessid="business_id",
    )
    @validate_request
    async def send_custom_message(
        self,
        to_user: str,
        msg_type: str,
        *,
        text: Optional[JSON] = None,
        image: Optional[JSON] = None,
        voice: Optional[JSON] = None,
        video: Optional[JSON] = None,
        music: Optional[JSON] = None,
        news: Optional[JSON] = None,
        mp_news: Optional[JSON] = None,
        mp_news_article: Optional[JSON] = None,
        msg_menu: Optional[JSON] = None,
        wx_card: Optional[JSON] = None,
        mini_program_page: Optional[JSON] = None,
        custom_service: Optional[JSON] = None,
        ai_msg_context: Optional[JSON] = None,
        business_id: Optional[str] = None,
    ) -> StatusResponse:
        """接口英文名：sendCustomMessage

        该接口用于向指定用户发送文本、图片等客服消息。

        :param to_user: 用户的 OpenID。
        :type to_user: str
        :param msg_type: 消息类型。
        :type msg_type: str
        :param text: 文本消息，msg_type="text" 时必填。

            - content（str）

        :type text: Optional[JSON]
        :param image: 图片消息，msg_type="image" 时必填。

            - media_id（str，媒体ID，通过素材上传接口获得）

        :type image: Optional[JSON]
        :param voice: 语音消息，msg_type="voice" 时必填。

            - media_id（str，媒体ID，通过素材上传接口获得）

        :type voice: Optional[JSON]
        :param video: 视频消息，msg_type="video" 时必填。

            - media_id（str，媒体ID，通过素材上传接口获得）
            - thumb_media_id（str，缩略图媒体ID，通过素材上传接口获得）
            - title（str，视频标题）
            - description（str，视频描述）

        :type video: Optional[JSON]
        :param music: 音乐消息，msg_type="music" 时必填。

            - title（str，音乐标题）
            - description（str，音乐描述）
            - musicurl（str，音乐链接）
            - hqmusicurl（str，高质量音乐链接）
            - thumb_media_id（str，缩略图媒体ID）

        :type music: Optional[JSON]
        :param news: 图文消息（点击跳转到外链），msg_type="news" 时必填。

            - articles（对象列表，图文消息条数限制在1条以内）

        :type news: Optional[JSON]
        :param mp_news: 图文消息（点击跳转到图文消息页面），msg_type="mpnews" 时必填，图文消息条数限制在1条以内，注意，如果图文数超过1，则将会返回错误码45008。

            - media_id（str，素材ID，通过素材上传接口获得）

        :type mp_news: Optional[JSON]
        :param mp_news_article: 图文消息（点击跳转到图文消息页面），msg_type="mpnewsarticle" 时必填，使用通过 “发布” 系列接口得到的 article_id。
        :type mp_news_article: Optional[JSON]
        :param msg_menu: 菜单消息，msg_type="msgmenu" 时必填。

            - head_content（str，菜单描述）
            - list（对象列表，菜单内容）
            - tail_content（str，菜单结尾）

        :type msg_menu: Optional[JSON]
        :param wx_card: 卡券信息，msg_type="wxcard"时必填。

            - card_id（str，卡券ID）

        :type wx_card: Optional[JSON]
        :param mini_program_page: 小程序消息，msg_type="miniprogrampage"时必填。

            - title（str，小程序卡片标题）
            - appid（str，小程序APPID）
            - pagepath（str）
            - thumb_media_id（str）

        :type mini_program_page: Optional[JSON]
        :param custom_service: 以某个客服账号来发消息。

            - kf_account（str，客服账号）

        :type custom_service: Optional[JSON]
        :param ai_msg_context: ai 消息上下文。

            - is_ai_msg（数值，消息下方增加灰色 wording “内容由第三方AI生成” 0 不增加 1 增加）

        :type ai_msg_context: Optional[JSON]
        :param business_id: 子商户ID，普通账号无需传。
        :type business_id: Optional[str]
        :returns: StatusResponse 对象，记录微信返回的操作状态。errcode 为非零值时，客户端抛出接口异常。
        :rtype: StatusResponse

        适用账号：公众号（仅认证）、服务号（仅认证）。
        官方页面：https://developers.weixin.qq.com/doc/subscription/api/customer/message/api_sendcustommessage.html
        Markdown：https://developers.weixin.qq.com/doc/subscription/api/customer/message/api_sendcustommessage.md
        服务号页面：https://developers.weixin.qq.com/doc/service/api/customer/message/api_sendcustommessage.html
        服务号 Markdown：https://developers.weixin.qq.com/doc/service/api/customer/message/api_sendcustommessage.md
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/message/custom/send",
            json=SendCustomMessageRequest(
                to_user=to_user,
                msg_type=msg_type,
                text=text,
                image=image,
                voice=voice,
                video=video,
                music=music,
                news=news,
                mp_news=mp_news,
                mp_news_article=mp_news_article,
                msg_menu=msg_menu,
                wx_card=wx_card,
                mini_program_page=mini_program_page,
                custom_service=custom_service,
                ai_msg_context=ai_msg_context,
                business_id=business_id,
            ).to_payload(),
            result_processor=response_parser(StatusResponse),
        )

    @renamed_keywords(touser="to_user", businessid="business_id")
    @validate_request
    async def typing(
        self,
        to_user: str,
        command: str,
        *,
        business_id: Optional[str] = None,
    ) -> StatusResponse:
        """接口英文名：typing

        该接口用于向用户显示或取消客服正在输入的提示。

        :param to_user: 用户的 OpenID。
        :type to_user: str
        :param command: 命令。
        :type command: str
        :param business_id: 子商户 ID，普通账号无需填写。
        :type business_id: Optional[str]
        :returns: StatusResponse 对象，记录微信返回的操作状态。errcode 为非零值时，客户端抛出接口异常。
        :rtype: StatusResponse

        适用账号：公众号（仅认证）、服务号（仅认证）。
        官方页面：https://developers.weixin.qq.com/doc/subscription/api/customer/message/api_typing.html
        Markdown：https://developers.weixin.qq.com/doc/subscription/api/customer/message/api_typing.md
        服务号页面：https://developers.weixin.qq.com/doc/service/api/customer/message/api_typing.html
        服务号 Markdown：https://developers.weixin.qq.com/doc/service/api/customer/message/api_typing.md
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/message/custom/typing",
            json=TypingRequest(
                to_user=to_user, command=command, business_id=business_id
            ).to_payload(),
            result_processor=response_parser(StatusResponse),
        )
