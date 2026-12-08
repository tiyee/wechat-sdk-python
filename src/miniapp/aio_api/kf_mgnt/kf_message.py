# Generated from src/miniapp/api/kf_mgnt/kf_message.py by tools/generate_aio_api.py.
from typing import Optional, Union

from ....core.api import WECHAT_MEDIA_HOSTS
from ....core.request import (
    JSON,
    File,
    fields,
    parse_query,
    renamed_keywords,
    validate_request,
)
from ....core.responses import (
    media_response_parser,
    response_parser,
)
from ...models.kf_mgnt.kf_message import (
    AddKfAccountRequest,
    CustomerServiceAdminParams,
    CustomerServiceListParams,
    DelKfAccountRequest,
    GetKfListResponse,
    GetMediaResponse,
    GetOnlineKfListResponse,
    MediaIdParams,
    MediaTypeParams,
    SendCustomMessageRequest,
    StatusResponse,
    TypingRequest,
    UploadTempMediaResponse,
)
from .._base import MiniAppAPI


class KfMessageAPI(MiniAppAPI):
    DOWNLOAD_HOSTS = WECHAT_MEDIA_HOSTS
    DOWNLOAD_SUBDOMAINS = ("wxapp.tc.qq.com",)

    @validate_request
    async def add_kf_account(
        self,
        kf_account: str,
        nickname: str,
        *,
        business_id: Optional[str] = None,
    ) -> StatusResponse:
        """接口英文名：addkfaccount

        该接口用于添加客服账号。

        :param kf_account: 完整客服账号，格式为：账号前缀@公众号微信号，账号前缀最多10个字符，必须是英文、数字字符或者下划线，后缀为公众号微信号，长度不超过30个字符。
        :type kf_account: str
        :param nickname: 客服昵称，最长16个字。
        :type nickname: str
        :param business_id: 客服子商户的business_id，对于普通账号客服不需要填business_id。
        :type business_id: Optional[str]
        :returns: StatusResponse 对象，记录微信返回的操作状态。errcode 为非零值时，客户端抛出接口异常。
        :rtype: StatusResponse

        适用账号：小程序、公众号（仅认证）、服务号（仅认证）、小游戏。
        调用凭据：access_token 或 authorizer_access_token。
        官方页面：https://developers.weixin.qq.com/miniprogram/dev/server/API/kf-mgnt/kf-message/api_addkfaccount.html
        Markdown：https://developers.weixin.qq.com/miniprogram/dev/server/API/kf-mgnt/kf-message/api_addkfaccount.md
        """
        return await self._arequest(
            "POST",
            "/customservice/kfaccount/add",
            json=AddKfAccountRequest(
                kf_account=kf_account, nickname=nickname, business_id=business_id
            ).to_payload(),
            result_processor=response_parser(StatusResponse),
        )

    @renamed_keywords(kf_openid="kf_open_id")
    @validate_request
    async def cancel_kf_admin(
        self,
        kf_open_id: str,
        *,
        business_id: Optional[str] = None,
    ) -> StatusResponse:
        """接口英文名：cancelkfadmin

        该接口用于取消客服管理员。

        :param kf_open_id: 账号openid。
        :type kf_open_id: str
        :param business_id: 客服子商户的business_id，对于普通账号客服不需要填business_id。
        :type business_id: Optional[str]
        :returns: StatusResponse 对象，记录微信返回的操作状态。errcode 为非零值时，客户端抛出接口异常。
        :rtype: StatusResponse

        适用账号：小程序、公众号（仅认证）、服务号（仅认证）、小游戏。
        调用凭据：access_token 或 authorizer_access_token。
        官方页面：https://developers.weixin.qq.com/miniprogram/dev/server/API/kf-mgnt/kf-message/api_cancelkfadmin.html
        Markdown：https://developers.weixin.qq.com/miniprogram/dev/server/API/kf-mgnt/kf-message/api_cancelkfadmin.md
        """
        return await self._arequest(
            "GET",
            "/customservice/kfaccount/canceladmin",
            params=parse_query(
                CustomerServiceAdminParams,
                {"kf_openid": kf_open_id, "business_id": business_id},
            ),
            allow_retry=False,
            result_processor=response_parser(StatusResponse),
        )

    @validate_request
    async def del_kf_account(
        self,
        kf_account: str,
        *,
        business_id: Optional[str] = None,
    ) -> StatusResponse:
        """接口英文名：delkfaccount

        该接口用于删除客服账号。

        :param kf_account: 完整客服帐号，格式为：帐号前缀@公众号微信号。
        :type kf_account: str
        :param business_id: 客服子商户的business_id，对于普通账号客服不需要填business_id。
        :type business_id: Optional[str]
        :returns: StatusResponse 对象，记录微信返回的操作状态。errcode 为非零值时，客户端抛出接口异常。
        :rtype: StatusResponse

        适用账号：小程序、公众号（仅认证）、服务号（仅认证）、小游戏。
        调用凭据：access_token 或 authorizer_access_token。
        官方页面：https://developers.weixin.qq.com/miniprogram/dev/server/API/kf-mgnt/kf-message/api_delkfaccount.html
        Markdown：https://developers.weixin.qq.com/miniprogram/dev/server/API/kf-mgnt/kf-message/api_delkfaccount.md
        """
        return await self._arequest(
            "POST",
            "/customservice/kfaccount/del",
            json=DelKfAccountRequest(
                kf_account=kf_account, business_id=business_id
            ).to_payload(),
            result_processor=response_parser(StatusResponse),
        )

    @validate_request
    async def get_kf_list(
        self, *, business_id: Optional[str] = None
    ) -> GetKfListResponse:
        """接口英文名：getkflist

        该接口用于获取所有客服账号。

        :param business_id: 客服子商户的business_id，对于普通账号（小程序、公众号、服务号）客服不需要填business_id。
        :type business_id: Optional[str]
        :returns: GetKfListResponse 对象中的 kf_list 表示客服列表。
        :rtype: GetKfListResponse

        适用账号：小程序、公众号（仅认证）、服务号（仅认证）、小游戏。
        调用凭据：access_token 或 authorizer_access_token。
        官方页面：https://developers.weixin.qq.com/miniprogram/dev/server/API/kf-mgnt/kf-message/api_getkflist.html
        Markdown：https://developers.weixin.qq.com/miniprogram/dev/server/API/kf-mgnt/kf-message/api_getkflist.md
        """
        return await self._arequest(
            "GET",
            "/cgi-bin/customservice/getkflist",
            params=parse_query(CustomerServiceListParams, {"business_id": business_id}),
            result_processor=response_parser(GetKfListResponse),
        )

    @validate_request
    async def get_media(self, media_id: str) -> Union[bytes, GetMediaResponse]:
        """接口英文名：getMedia

        该接口用于获取临时素材。

        :param media_id: 媒体文件ID。
        :type media_id: str
        :returns: 文件内容为原始字节。收到 JSON 时，GetMediaResponse 对象中的 video_url 表示视频消息素材下载地址。
        :rtype: Union[bytes, GetMediaResponse]

        适用账号：小程序、公众号、服务号、小游戏。
        调用凭据：access_token 或 authorizer_access_token。
        官方页面：https://developers.weixin.qq.com/miniprogram/dev/server/API/kf-mgnt/kf-message/api_getmedia.html
        Markdown：https://developers.weixin.qq.com/miniprogram/dev/server/API/kf-mgnt/kf-message/api_getmedia.md
        """
        return await self._arequest(
            "GET",
            "/cgi-bin/media/get",
            params=parse_query(MediaIdParams, {"media_id": media_id}),
            response_decoder=self.client.response_decoder.media,
            result_processor=self._with_download_urls(
                media_response_parser(GetMediaResponse), "video_url"
            ),
        )

    @validate_request
    async def get_online_kf_list(
        self, *, business_id: Optional[str] = None
    ) -> GetOnlineKfListResponse:
        """接口英文名：getonlinekflist

        该接口用于获取在线客服列表。

        :param business_id: 客服子商户的business_id，对于普通小程序客服不需要填business_id。
        :type business_id: Optional[str]
        :returns: GetOnlineKfListResponse 对象中的 kf_online_list 表示在线客服列表。
        :rtype: GetOnlineKfListResponse

        适用账号：小程序、公众号（仅认证）、服务号（仅认证）、小游戏。
        调用凭据：access_token 或 authorizer_access_token。
        官方页面：https://developers.weixin.qq.com/miniprogram/dev/server/API/kf-mgnt/kf-message/api_getonlinekflist.html
        Markdown：https://developers.weixin.qq.com/miniprogram/dev/server/API/kf-mgnt/kf-message/api_getonlinekflist.md
        """
        return await self._arequest(
            "GET",
            "/cgi-bin/customservice/getonlinekflist",
            params=parse_query(CustomerServiceListParams, {"business_id": business_id}),
            result_processor=response_parser(GetOnlineKfListResponse),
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

        该接口用于发送客服消息。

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

        适用账号：小程序、公众号（仅认证）、服务号（仅认证）、小游戏。
        调用凭据：access_token 或 authorizer_access_token。
        支持服务通信二次加密与签名。
        官方页面：https://developers.weixin.qq.com/miniprogram/dev/server/API/kf-mgnt/kf-message/api_sendcustommessage.html
        Markdown：https://developers.weixin.qq.com/miniprogram/dev/server/API/kf-mgnt/kf-message/api_sendcustommessage.md
        """
        return await self._encryptable_request(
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

    @renamed_keywords(kf_openid="kf_open_id")
    @validate_request
    async def set_kf_admin(
        self,
        kf_open_id: str,
        *,
        business_id: Optional[str] = None,
    ) -> StatusResponse:
        """接口英文名：setkfadmin

        该接口用于设置客服管理员。

        :param kf_open_id: 账号openid。
        :type kf_open_id: str
        :param business_id: 客服子商户的business_id，对于普通账号客服不需要填business_id。
        :type business_id: Optional[str]
        :returns: StatusResponse 对象，记录微信返回的操作状态。errcode 为非零值时，客户端抛出接口异常。
        :rtype: StatusResponse

        适用账号：小程序、公众号（仅认证）、服务号（仅认证）、小游戏。
        调用凭据：access_token 或 authorizer_access_token。
        官方页面：https://developers.weixin.qq.com/miniprogram/dev/server/API/kf-mgnt/kf-message/api_setkfadmin.html
        Markdown：https://developers.weixin.qq.com/miniprogram/dev/server/API/kf-mgnt/kf-message/api_setkfadmin.md
        """
        return await self._arequest(
            "GET",
            "/customservice/kfaccount/setadmin",
            params=parse_query(
                CustomerServiceAdminParams,
                {"kf_openid": kf_open_id, "business_id": business_id},
            ),
            allow_retry=False,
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

        该接口用于设置用户看到的客服输入状态。

        :param to_user: 用户的 OpenID。
        :type to_user: str
        :param command: 命令。
        :type command: str
        :param business_id: 子商户 ID，普通账号无需填写。
        :type business_id: Optional[str]
        :returns: StatusResponse 对象，记录微信返回的操作状态。errcode 为非零值时，客户端抛出接口异常。
        :rtype: StatusResponse

        适用账号：小程序、公众号（仅认证）、服务号（仅认证）、小游戏。
        调用凭据：access_token 或 authorizer_access_token。
        官方页面：https://developers.weixin.qq.com/miniprogram/dev/server/API/kf-mgnt/kf-message/api_typing.html
        Markdown：https://developers.weixin.qq.com/miniprogram/dev/server/API/kf-mgnt/kf-message/api_typing.md
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/message/custom/business/typing",
            json=TypingRequest(
                to_user=to_user, command=command, business_id=business_id
            ).to_payload(),
            result_processor=response_parser(StatusResponse),
        )

    @renamed_keywords(type="media_type")
    @validate_request
    async def upload_temp_media(
        self, media_type: str, media: File
    ) -> UploadTempMediaResponse:
        """接口英文名：uploadTempMedia

        该接口用于新增临时素材。

        :param media_type: 媒体文件类型，分别有图片（image）、语音（voice）、视频（video）和缩略图（thumb）。
        :type media_type: str
        :param media: form-data 中媒体文件标识，有filename、filelength、content-type等信息。
        :type media: File
        :returns: UploadTempMediaResponse 对象，包含 type、media_id、created_at。
        :rtype: UploadTempMediaResponse

        适用账号：小程序、公众号、服务号、小游戏。
        调用凭据：access_token 或 authorizer_access_token。
        官方页面：https://developers.weixin.qq.com/miniprogram/dev/server/API/kf-mgnt/kf-message/api_uploadtempmedia.html
        Markdown：https://developers.weixin.qq.com/miniprogram/dev/server/API/kf-mgnt/kf-message/api_uploadtempmedia.md
        """
        return await self._multipart(
            "/cgi-bin/media/upload",
            fields(media=media),
            fields(),
            parse_query(MediaTypeParams, {"type": media_type}),
            result_processor=response_parser(UploadTempMediaResponse),
        )
