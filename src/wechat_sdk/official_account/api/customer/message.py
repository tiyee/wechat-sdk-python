"""微信公众号 customer/message 接口。"""

from typing import Optional

from wechat_sdk.core.request import validate_request
from wechat_sdk.core.responses import (
    AccountResponse,
    account_response_parser,
    response_parser,
)
from wechat_sdk.official_account.models.customer.message import (
    GetMsgListRequest,
    GetMsgListResponse,
    SendCustomMessageRequest,
    StatusResponse,
    TypingRequest,
)

from ....core.request import JSON
from ...base_api import OfficialAccountAPI


class MessageAPI(OfficialAccountAPI):
    @validate_request
    def getmsglist(
        self, starttime: int, endtime: int, msgid: int, number: int
    ) -> AccountResponse[GetMsgListResponse]:
        """接口英文名：getMsgList

        该接口用于按时间段查询客服与用户的聊天记录。

        :param starttime: 查询起始时间。
        :type starttime: int
        :param endtime: 查询结束时间。
        :type endtime: int
        :param msgid: 消息 ID。
        :type msgid: int
        :param number: 本次查询的消息条数。
        :type number: int
        :returns: GetMsgListResponse 对象，包含 recordlist、number、msgid。仅返回操作状态时为 StatusResponse。
        :rtype: AccountResponse[GetMsgListResponse]

        适用账号：公众号（仅认证）、服务号（仅认证）。
        按官方请求示例发送查询时段、消息游标与条数。
        官方页面：https://developers.weixin.qq.com/doc/subscription/api/customer/message/api_getmsglist.html
        Markdown：https://developers.weixin.qq.com/doc/subscription/api/customer/message/api_getmsglist.md
        服务号页面：https://developers.weixin.qq.com/doc/service/api/customer/message/api_getmsglist.html
        服务号 Markdown：https://developers.weixin.qq.com/doc/service/api/customer/message/api_getmsglist.md
        """
        return self._request(
            "POST",
            "/customservice/msgrecord/getmsglist",
            json=GetMsgListRequest(
                starttime=starttime, endtime=endtime, msgid=msgid, number=number
            ).to_payload(),
            result_processor=account_response_parser(GetMsgListResponse),
        )

    @validate_request
    def sendcustommessage(
        self,
        touser: str,
        msgtype: str,
        *,
        text: Optional[JSON] = None,
        image: Optional[JSON] = None,
        voice: Optional[JSON] = None,
        video: Optional[JSON] = None,
        music: Optional[JSON] = None,
        news: Optional[JSON] = None,
        mpnews: Optional[JSON] = None,
        mpnewsarticle: Optional[JSON] = None,
        msgmenu: Optional[JSON] = None,
        wxcard: Optional[JSON] = None,
        miniprogrampage: Optional[JSON] = None,
        customservice: Optional[JSON] = None,
        aimsgcontext: Optional[JSON] = None,
        businessid: Optional[str] = None,
    ) -> StatusResponse:
        """接口英文名：sendCustomMessage

        该接口用于向指定用户发送文本、图片等客服消息。

        :param touser: 用户的 OpenID。
        :type touser: str
        :param msgtype: 消息类型。
        :type msgtype: str
        :param text: 文本消息，msgtype="text" 时必填。

            - content（str）

        :type text: Optional[JSON]
        :param image: 图片消息，msgtype="image" 时必填。

            - media_id（str，媒体ID，通过素材上传接口获得）

        :type image: Optional[JSON]
        :param voice: 语音消息，msgtype="voice" 时必填。

            - media_id（str，媒体ID，通过素材上传接口获得）

        :type voice: Optional[JSON]
        :param video: 视频消息，msgtype="video" 时必填。

            - media_id（str，媒体ID，通过素材上传接口获得）
            - thumb_media_id（str，缩略图媒体ID，通过素材上传接口获得）
            - title（str，视频标题）
            - description（str，视频描述）

        :type video: Optional[JSON]
        :param music: 音乐消息，msgtype="music" 时必填。

            - title（str，音乐标题）
            - description（str，音乐描述）
            - musicurl（str，音乐链接）
            - hqmusicurl（str，高质量音乐链接）
            - thumb_media_id（str，缩略图媒体ID）

        :type music: Optional[JSON]
        :param news: 图文消息（点击跳转到外链），msgtype="news" 时必填。

            - articles（对象列表，图文消息条数限制在1条以内）

        :type news: Optional[JSON]
        :param mpnews: 图文消息（点击跳转到图文消息页面），msgtype="mpnews" 时必填，图文消息条数限制在1条以内，注意，如果图文数超过1，则将会返回错误码45008。

            - media_id（str，素材ID，通过素材上传接口获得）

        :type mpnews: Optional[JSON]
        :param mpnewsarticle: 图文消息（点击跳转到图文消息页面），msgtype="mpnewsarticle" 时必填，使用通过 “发布” 系列接口得到的 article_id。
        :type mpnewsarticle: Optional[JSON]
        :param msgmenu: 菜单消息，msgtype="msgmenu" 时必填。

            - head_content（str，菜单描述）
            - list（对象列表，菜单内容）
            - tail_content（str，菜单结尾）

        :type msgmenu: Optional[JSON]
        :param wxcard: 卡券信息，msgtype="wxcard"时必填。

            - card_id（str，卡券ID）

        :type wxcard: Optional[JSON]
        :param miniprogrampage: 小程序消息，msgtype="miniprogrampage"时必填。

            - title（str，小程序卡片标题）
            - appid（str，小程序APPID）
            - pagepath（str）
            - thumb_media_id（str）

        :type miniprogrampage: Optional[JSON]
        :param customservice: 以某个客服账号来发消息。

            - kf_account（str，客服账号）

        :type customservice: Optional[JSON]
        :param aimsgcontext: ai 消息上下文。

            - is_ai_msg（数值，消息下方增加灰色 wording “内容由第三方AI生成” 0 不增加 1 增加）

        :type aimsgcontext: Optional[JSON]
        :param businessid: 子商户ID，普通账号无需传。
        :type businessid: Optional[str]
        :returns: StatusResponse 对象，记录微信返回的操作状态。errcode 为非零值时，客户端抛出接口异常。
        :rtype: StatusResponse

        适用账号：公众号（仅认证）、服务号（仅认证）。
        官方页面：https://developers.weixin.qq.com/doc/subscription/api/customer/message/api_sendcustommessage.html
        Markdown：https://developers.weixin.qq.com/doc/subscription/api/customer/message/api_sendcustommessage.md
        服务号页面：https://developers.weixin.qq.com/doc/service/api/customer/message/api_sendcustommessage.html
        服务号 Markdown：https://developers.weixin.qq.com/doc/service/api/customer/message/api_sendcustommessage.md
        """
        return self._request(
            "POST",
            "/cgi-bin/message/custom/send",
            json=SendCustomMessageRequest(
                touser=touser,
                msgtype=msgtype,
                text=text,
                image=image,
                voice=voice,
                video=video,
                music=music,
                news=news,
                mpnews=mpnews,
                mpnewsarticle=mpnewsarticle,
                msgmenu=msgmenu,
                wxcard=wxcard,
                miniprogrampage=miniprogrampage,
                customservice=customservice,
                aimsgcontext=aimsgcontext,
                businessid=businessid,
            ).to_payload(),
            result_processor=response_parser(StatusResponse),
        )

    @validate_request
    def typing(
        self,
        touser: str,
        command: str,
        *,
        businessid: Optional[str] = None,
    ) -> StatusResponse:
        """接口英文名：typing

        该接口用于向用户显示或取消客服正在输入的提示。

        :param touser: 用户的 OpenID。
        :type touser: str
        :param command: 命令。
        :type command: str
        :param businessid: 子商户 ID，普通账号无需填写。
        :type businessid: Optional[str]
        :returns: StatusResponse 对象，记录微信返回的操作状态。errcode 为非零值时，客户端抛出接口异常。
        :rtype: StatusResponse

        适用账号：公众号（仅认证）、服务号（仅认证）。
        官方页面：https://developers.weixin.qq.com/doc/subscription/api/customer/message/api_typing.html
        Markdown：https://developers.weixin.qq.com/doc/subscription/api/customer/message/api_typing.md
        服务号页面：https://developers.weixin.qq.com/doc/service/api/customer/message/api_typing.html
        服务号 Markdown：https://developers.weixin.qq.com/doc/service/api/customer/message/api_typing.md
        """
        return self._request(
            "POST",
            "/cgi-bin/message/custom/typing",
            json=TypingRequest(
                touser=touser, command=command, businessid=businessid
            ).to_payload(),
            result_processor=response_parser(StatusResponse),
        )
