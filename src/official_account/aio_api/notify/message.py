# Generated from src/official_account/api/notify/message.py by tools/generate_aio_api.py.
"""公众号通知消息接口."""

from typing import Optional

from ....core.models import EmptyRequest
from ....core.request import JSON, File, renamed_keywords, validate_request
from ....core.responses import response_parser
from ...models.notify.message import (
    DeleteMassMsgRequest,
    GetSpeedResponse,
    MassMsgGetRequest,
    MassMsgGetResponse,
    MassSendRequest,
    MassSendResponse,
    PreviewRequest,
    SendAllRequest,
    SendAllResponse,
    SetSpeedRequest,
    StatusResponse,
    UploadImageResponse,
    UploadNewsMsgRequest,
    UploadNewsMsgResponse,
)
from .._base import OfficialAccountAPI


class MessageAPI(OfficialAccountAPI):
    """公众号通知消息接口."""

    @validate_request
    async def delete_mass_msg(
        self,
        *,
        msg_id: Optional[int] = None,
        article_idx: Optional[int] = 0,
        url: Optional[str] = None,
    ) -> StatusResponse:
        """接口英文名：deleteMassMsg.

        该接口用于根据消息 ID 删除已群发的消息。

        Args:
            msg_id (Optional[int]): 发送出去的消息ID。
            article_idx (Optional[int]): 要删除的内容在消息中的位置，第一篇编号为1，该字段不填或填0会删除全部内容。
            url (Optional[str]): 要删除的内容url，当msg_id未指定时该参数才生效。

        Returns:
            StatusResponse: 记录微信返回的操作状态。errcode 为非零值时，客户端抛出接口异常。

        Notes:
            适用账号：公众号（仅认证）、服务号（仅认证）。
            以 msg_id 或 url 指定消息。按文档说明，省略 article_idx 或传 0 会删除整条群发内容。
            官方页面：https://developers.weixin.qq.com/doc/subscription/api/notify/message/api_deletemassmsg.html
            Markdown：https://developers.weixin.qq.com/doc/subscription/api/notify/message/api_deletemassmsg.md
            服务号页面：https://developers.weixin.qq.com/doc/service/api/notify/message/api_deletemassmsg.html
            服务号 Markdown：https://developers.weixin.qq.com/doc/service/api/notify/message/api_deletemassmsg.md
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/message/mass/delete",
            json=DeleteMassMsgRequest(
                msg_id=msg_id, article_idx=article_idx, url=url
            ).to_payload(),
            result_processor=response_parser(StatusResponse),
        )

    @validate_request
    async def get_speed(self) -> GetSpeedResponse:
        """接口英文名：getSpeed.

        该接口用于查询账号当前的消息群发速度。

        Returns:
            GetSpeedResponse: 包含 speed、real_speed。

        Notes:
            适用账号：公众号（仅认证）、服务号（仅认证）。
            官方页面：https://developers.weixin.qq.com/doc/subscription/api/notify/message/api_getspeed.html
            Markdown：https://developers.weixin.qq.com/doc/subscription/api/notify/message/api_getspeed.md
            服务号页面：https://developers.weixin.qq.com/doc/service/api/notify/message/api_getspeed.html
            服务号 Markdown：https://developers.weixin.qq.com/doc/service/api/notify/message/api_getspeed.md
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/message/mass/speed/get",
            json=EmptyRequest().to_payload(),
            result_processor=response_parser(GetSpeedResponse),
        )

    @validate_request
    async def mass_msg_get(self, msg_id: str) -> MassMsgGetResponse:
        """接口英文名：massmsgget.

        该接口用于根据消息 ID 查询群发任务的发送状态。

        Args:
            msg_id (str): 群发消息后返回的消息id。

        Returns:
            MassMsgGetResponse: 包含 msg_id、msg_status。

        Notes:
            适用账号：公众号（仅认证）、服务号（仅认证）。
            官方页面：https://developers.weixin.qq.com/doc/subscription/api/notify/message/api_massmsgget.html
            Markdown：https://developers.weixin.qq.com/doc/subscription/api/notify/message/api_massmsgget.md
            服务号页面：https://developers.weixin.qq.com/doc/service/api/notify/message/api_massmsgget.html
            服务号 Markdown：https://developers.weixin.qq.com/doc/service/api/notify/message/api_massmsgget.md
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/message/mass/get",
            json=MassMsgGetRequest(msg_id=msg_id).to_payload(),
            result_processor=response_parser(MassMsgGetResponse),
        )

    @renamed_keywords(
        msgtype="msg_type",
        touser="to_user",
        towxname="to_wx_name",
        mpnews="mp_news",
        mpvideo="mp_video",
        wxcard="wx_card",
    )
    @validate_request
    async def preview(
        self,
        msg_type: str,
        *,
        to_user: Optional[str] = None,
        to_wx_name: Optional[str] = None,
        mp_news: Optional[JSON] = None,
        text: Optional[JSON] = None,
        voice: Optional[JSON] = None,
        music: Optional[JSON] = None,
        image: Optional[JSON] = None,
        mp_video: Optional[JSON] = None,
        wx_card: Optional[JSON] = None,
    ) -> StatusResponse:
        """接口英文名：preview.

        该接口用于将待群发的消息发给指定用户，以便在手机上预览。

        Args:
            msg_type (str): 群发的消息类型，文章为mpnews，文本消息为text，语音为voice，音乐为music，贴图为image，视频为mpvideo，卡券为wxcard。
            to_user (Optional[str]): 接收消息用户对应该公众号的openid（to_user、to_wx_name二选一）。
            to_wx_name (Optional[str]): 接收消息用户微信号，实现对微信号的预览（to_user、to_wx_name二选一）。
            mp_news (Optional[JSON]): 文章。

                - media_id（用于群发的消息的media_id）
            text (Optional[JSON]): 文本消息。

                - content（发送文本消息时文本的内容）
            voice (Optional[JSON]): 语音消息。

                - media_id（用于群发的消息的media_id）
            music (Optional[JSON]): 音乐消息。

                - media_id（用于群发的消息的media_id）
            image (Optional[JSON]): 贴图消息。

                - media_id（用于群发的消息的media_id）
            mp_video (Optional[JSON]): 视频消息。

                - media_id（用于群发的消息的media_id）
            wx_card (Optional[JSON]): 卡券消息。

                - card_id（str，卡券ID）
                - card_ext（对象，卡券属性）

        Returns:
            StatusResponse: 记录微信返回的操作状态。errcode 为非零值时，客户端抛出接口异常。

        Notes:
            适用账号：公众号（仅认证）、服务号（仅认证）。
            按微信号预览每天限 100 次。
            官方页面：https://developers.weixin.qq.com/doc/subscription/api/notify/message/api_preview.html
            Markdown：https://developers.weixin.qq.com/doc/subscription/api/notify/message/api_preview.md
            服务号页面：https://developers.weixin.qq.com/doc/service/api/notify/message/api_preview.html
            服务号 Markdown：https://developers.weixin.qq.com/doc/service/api/notify/message/api_preview.md
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/message/mass/preview",
            json=PreviewRequest(
                to_user=to_user,
                to_wx_name=to_wx_name,
                msg_type=msg_type,
                mp_news=mp_news,
                text=text,
                voice=voice,
                music=music,
                image=image,
                mp_video=mp_video,
                wx_card=wx_card,
            ).to_payload(),
            result_processor=response_parser(StatusResponse),
        )

    @renamed_keywords(
        filter="recipient_filter",
        msgtype="msg_type",
        mpnews="mp_news",
        mpvideo="mp_video",
        wxcard="wx_card",
        clientmsgid="client_msg_id",
    )
    @validate_request
    async def send_all(
        self,
        recipient_filter: JSON,
        msg_type: str,
        *,
        mp_news: Optional[JSON] = None,
        text: Optional[JSON] = None,
        voice: Optional[JSON] = None,
        images: Optional[JSON] = None,
        mp_video: Optional[JSON] = None,
        wx_card: Optional[JSON] = None,
        client_msg_id: Optional[str] = None,
        send_ignore_reprint: Optional[int] = None,
    ) -> SendAllResponse:
        """接口英文名：sendAll.

        该接口用于向指定标签下的用户或全部关注者群发消息。

        Args:
            recipient_filter (JSON): 用于设定图文消息的接收者。

                - is_to_all（str）
                - tag_id（str）
            msg_type (str): 群发的消息类型，图文消息为mpnews，文本消息为text，语音为voice，音乐为music，图片为image，视频为mpvideo，卡券为wxcard。
            mp_news (Optional[JSON]): 图文消息。

                - media_id（str，用于群发的图文消息的media_id）
            text (Optional[JSON]): 文本消息。

                - content（str，文本内容）
            voice (Optional[JSON]): 语音消息。

                - media_id（str，用于群发的图文消息的media_id）
            images (Optional[JSON]): 图片消息。

                - media_ids（列表，用于群发的图文消息的media_id列表）
                - recommend（str，推荐语）
                - title（str，标题）
                - need_open_comment（数值，开启评论（1-开启，0-关闭））
                - only_fans_can_comment（数值，只有粉丝能评论（1-开启，0-关闭））
            mp_video (Optional[JSON]): 视频消息。

                - media_id（str，用于群发的图文消息的media_id）
            wx_card (Optional[JSON]): 卡券消息。

                - card_id（str，卡券 ID）
            client_msg_id (Optional[str]): 开发者侧群发msgid，长度限制32字节，如不填，则后台默认以群发范围和群发内容的摘要值做为 clientmsgid。
            send_ignore_reprint (Optional[int]): 是否继续发送被判定为转载的内容。

        Returns:
            SendAllResponse: 包含 type、msg_id、msg_data_id。

        Notes:
            适用账号：公众号（仅认证）、服务号（仅认证）。
            官方页面：https://developers.weixin.qq.com/doc/subscription/api/notify/message/api_sendall.html
            Markdown：https://developers.weixin.qq.com/doc/subscription/api/notify/message/api_sendall.md
            服务号页面：https://developers.weixin.qq.com/doc/service/api/notify/message/api_sendall.html
            服务号 Markdown：https://developers.weixin.qq.com/doc/service/api/notify/message/api_sendall.md
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/message/mass/sendall",
            json=SendAllRequest(
                filter=recipient_filter,
                msg_type=msg_type,
                mp_news=mp_news,
                text=text,
                voice=voice,
                images=images,
                mp_video=mp_video,
                wx_card=wx_card,
                client_msg_id=client_msg_id,
                send_ignore_reprint=send_ignore_reprint,
            ).to_payload(),
            result_processor=response_parser(SendAllResponse),
        )

    @validate_request
    async def set_speed(self, speed: int) -> StatusResponse:
        """接口英文名：setSpeed.

        该接口用于调整账号的消息群发速度。

        Args:
            speed (int): 群发速率，单位为万条/分钟。级别 0、1、2、3、4 分别对应 80、60、45、30、10。

        Returns:
            StatusResponse: 记录微信返回的操作状态。errcode 为非零值时，客户端抛出接口异常。

        Notes:
            适用账号：公众号（仅认证）、服务号（仅认证）。
            官方页面：https://developers.weixin.qq.com/doc/subscription/api/notify/message/api_setspeed.html
            Markdown：https://developers.weixin.qq.com/doc/subscription/api/notify/message/api_setspeed.md
            服务号页面：https://developers.weixin.qq.com/doc/service/api/notify/message/api_setspeed.html
            服务号 Markdown：https://developers.weixin.qq.com/doc/service/api/notify/message/api_setspeed.md
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/message/mass/speed/set",
            json=SetSpeedRequest(speed=speed).to_payload(),
            result_processor=response_parser(StatusResponse),
        )

    @validate_request
    async def upload_image(self, media: File) -> UploadImageResponse:
        """接口英文名：uploadImage.

        该接口用于上传文章或贴图中使用的图片，并返回可插入正文的图片 URL。

        Args:
            media (File): 图片文件。

        Returns:
            UploadImageResponse: url 表示图片URL。

        Notes:
            适用账号：公众号（可调用）、服务号（可调用）。
            仅支持小于 1 MiB 的 JPEG 或 PNG。可传路径或二进制文件对象，返回含 url 的模型。
            官方页面：https://developers.weixin.qq.com/doc/subscription/api/notify/message/api_uploadimage.html
            Markdown：https://developers.weixin.qq.com/doc/subscription/api/notify/message/api_uploadimage.md
            服务号页面：https://developers.weixin.qq.com/doc/service/api/notify/message/api_uploadimage.html
            服务号 Markdown：https://developers.weixin.qq.com/doc/service/api/notify/message/api_uploadimage.md
        """
        return await self._upload_article_image(
            media, result_processor=response_parser(UploadImageResponse)
        )

    @validate_request
    async def upload_news_msg(self, articles: list[JSON]) -> UploadNewsMsgResponse:
        """接口英文名：uploadnewsmsg.

        该接口用于上传旧版群发接口使用的图文消息素材。

        Args:
            articles (list[JSON]): 图文消息，一个图文消息支持1到8条图文。
                每个元素使用以下字段。

                - title（str，图文消息的标题）
                - author（str，图文消息的作者）
                - thumb_media_id（str，图文消息缩略图的media_id，可以在素材管理-新增临时素材中获得）
                - content（str，图文消息页面的内容，支持HTML标签）
                - content_source_url（str）
                - digest（str，图文消息的描述，如本字段为空，则默认抓取正文前64个字）
                - show_cover_pic（数值，是否显示封面，1为显示，0为不显示）
                - need_open_comment（数值，是否打开评论，0不打开，1打开）
                - only_fans_can_comment（是否粉丝才可评论，0所有人可评论，1粉丝才可评论）

        Returns:
            UploadNewsMsgResponse: 包含 type、media_id、created_at。

        Notes:
            适用账号：公众号（仅认证）、服务号（仅认证）。
            已升级为草稿箱。新接入请使用 draftbox.draftmanage.draft_add。
            官方页面：https://developers.weixin.qq.com/doc/subscription/api/notify/message/api_uploadnewsmsg.html
            Markdown：https://developers.weixin.qq.com/doc/subscription/api/notify/message/api_uploadnewsmsg.md
            服务号页面：https://developers.weixin.qq.com/doc/service/api/notify/message/api_uploadnewsmsg.html
            服务号 Markdown：https://developers.weixin.qq.com/doc/service/api/notify/message/api_uploadnewsmsg.md
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/media/uploadnews",
            json=UploadNewsMsgRequest(articles=articles).to_payload(),
            result_processor=response_parser(UploadNewsMsgResponse),
        )

    @renamed_keywords(
        touser="to_user",
        msgtype="msg_type",
        mpnews="mp_news",
        mpvideo="mp_video",
        wxcard="wx_card",
        clientmsgid="client_msg_id",
    )
    @validate_request
    async def mass_send(
        self,
        to_user: list[str],
        msg_type: str,
        *,
        send_ignore_reprint: Optional[int] = 0,
        mp_news: Optional[JSON] = None,
        text: Optional[JSON] = None,
        voice: Optional[JSON] = None,
        images: Optional[JSON] = None,
        mp_video: Optional[JSON] = None,
        wx_card: Optional[JSON] = None,
        client_msg_id: Optional[str] = None,
    ) -> MassSendResponse:
        """接口英文名：massSend.

        该接口用于向 OpenID 列表中的用户群发消息。

        Args:
            to_user (list[str]): 填写图文消息的接收者，一串OpenID列表，OpenID最少2个，最多10000个。
            msg_type (str): 群发的消息类型，图文消息为mpnews，文本消息为text，语音为voice，音乐为music，图片为image，视频为video，卡券为wxcard。
            send_ignore_reprint (Optional[int]): 图文消息被判定为转载时，是否继续群发。 1为继续群发（转载），0为停止群发。 该参数默认为0。
            mp_news (Optional[JSON]): 图文消息。

                - media_id（str，用于群发的图文消息的media_id）
            text (Optional[JSON]): 文本消息。

                - content（str，文本内容）
            voice (Optional[JSON]): 语音消息。

                - media_id（str，用于群发的图文消息的media_id）
            images (Optional[JSON]): 图片消息。

                - media_ids（列表，用于群发的图文消息的media_id列表）
                - recommend（str，推荐语）
                - title（str，标题）
                - need_open_comment（数值，开启评论（1-开启，0-关闭））
                - only_fans_can_comment（数值，只有粉丝能评论（1-开启，0-关闭））
            mp_video (Optional[JSON]): 视频消息。

                - media_id（str，用于群发的图文消息的media_id）
                - title（str，标题）
                - description（str，描述）
            wx_card (Optional[JSON]): 卡券消息。

                - card_id（str，卡券 ID）
            client_msg_id (Optional[str]): 开发者侧群发msgid，长度限制32字节，如不填，则后台默认以群发范围和群发内容的摘要值做为 clientmsgid。

        Returns:
            MassSendResponse: 包含 type、msg_id、msg_data_id。

        Notes:
            适用账号：服务号（仅认证）。
            官方页面：https://developers.weixin.qq.com/doc/service/api/notify/message/api_masssend.html
            官方 Markdown：https://developers.weixin.qq.com/doc/service/api/notify/message/api_masssend.md
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/message/mass/send",
            json=MassSendRequest(
                to_user=to_user,
                msg_type=msg_type,
                send_ignore_reprint=send_ignore_reprint,
                mp_news=mp_news,
                text=text,
                voice=voice,
                images=images,
                mp_video=mp_video,
                wx_card=wx_card,
                client_msg_id=client_msg_id,
            ).to_payload(),
            result_processor=response_parser(MassSendResponse),
        )
