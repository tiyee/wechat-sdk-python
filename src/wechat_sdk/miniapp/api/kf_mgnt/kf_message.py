from typing import Optional, Union

from wechat_sdk.core.api import WECHAT_MEDIA_HOSTS
from wechat_sdk.core.request import JSON, File, fields, parse_query, validate_request
from wechat_sdk.core.responses import (
    AccountResponse,
    account_response_parser,
    media_response_parser,
    response_parser,
)
from wechat_sdk.miniapp.base_api import MiniAppAPI
from wechat_sdk.miniapp.models.kf_mgnt.kf_message import (
    AddkfaccountRequest,
    CustomerServiceAdminParams,
    CustomerServiceListParams,
    DelkfaccountRequest,
    GetKfListResponse,
    GetMediaResponse,
    GetOnlinekflistResponse,
    MediaIdParams,
    MediaTypeParams,
    SendCustomMessageRequest,
    StatusResponse,
    TypingRequest,
    UploadTempMediaResponse,
)


class KfMessageAPI(MiniAppAPI):
    DOWNLOAD_HOSTS = WECHAT_MEDIA_HOSTS
    DOWNLOAD_SUBDOMAINS = ("wxapp.tc.qq.com",)

    @validate_request
    def addkfaccount(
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
        return self._request(
            "POST",
            "/customservice/kfaccount/add",
            json=AddkfaccountRequest(
                kf_account=kf_account, nickname=nickname, business_id=business_id
            ).to_payload(),
            result_processor=response_parser(StatusResponse),
        )

    @validate_request
    def cancelkfadmin(
        self,
        kf_openid: str,
        *,
        business_id: Optional[str] = None,
    ) -> StatusResponse:
        """接口英文名：cancelkfadmin

        该接口用于取消客服管理员。

        :param kf_openid: 账号openid。
        :type kf_openid: str
        :param business_id: 客服子商户的business_id，对于普通账号客服不需要填business_id。
        :type business_id: Optional[str]
        :returns: StatusResponse 对象，记录微信返回的操作状态。errcode 为非零值时，客户端抛出接口异常。
        :rtype: StatusResponse

        适用账号：小程序、公众号（仅认证）、服务号（仅认证）、小游戏。
        调用凭据：access_token 或 authorizer_access_token。
        官方页面：https://developers.weixin.qq.com/miniprogram/dev/server/API/kf-mgnt/kf-message/api_cancelkfadmin.html
        Markdown：https://developers.weixin.qq.com/miniprogram/dev/server/API/kf-mgnt/kf-message/api_cancelkfadmin.md
        """
        return self._request(
            "GET",
            "/customservice/kfaccount/canceladmin",
            params=parse_query(
                CustomerServiceAdminParams,
                {"kf_openid": kf_openid, "business_id": business_id},
            ),
            allow_retry=False,
            result_processor=response_parser(StatusResponse),
        )

    @validate_request
    def delkfaccount(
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
        return self._request(
            "POST",
            "/customservice/kfaccount/del",
            json=DelkfaccountRequest(
                kf_account=kf_account, business_id=business_id
            ).to_payload(),
            result_processor=response_parser(StatusResponse),
        )

    @validate_request
    def getkflist(
        self, *, business_id: Optional[str] = None
    ) -> AccountResponse[GetKfListResponse]:
        """接口英文名：getkflist

        该接口用于获取所有客服账号。

        :param business_id: 客服子商户的business_id，对于普通账号（小程序、公众号、服务号）客服不需要填business_id。
        :type business_id: Optional[str]
        :returns: GetKfListResponse 对象中的 kf_list 表示客服列表。仅返回操作状态时为 StatusResponse。
        :rtype: AccountResponse[GetKfListResponse]

        适用账号：小程序、公众号（仅认证）、服务号（仅认证）、小游戏。
        调用凭据：access_token 或 authorizer_access_token。
        官方页面：https://developers.weixin.qq.com/miniprogram/dev/server/API/kf-mgnt/kf-message/api_getkflist.html
        Markdown：https://developers.weixin.qq.com/miniprogram/dev/server/API/kf-mgnt/kf-message/api_getkflist.md
        """
        return self._request(
            "GET",
            "/cgi-bin/customservice/getkflist",
            params=parse_query(CustomerServiceListParams, {"business_id": business_id}),
            result_processor=account_response_parser(GetKfListResponse),
        )

    @validate_request
    def getmedia(
        self, media_id: str
    ) -> Union[bytes, AccountResponse[GetMediaResponse]]:
        """接口英文名：getMedia

        该接口用于获取临时素材。

        :param media_id: 媒体文件ID。
        :type media_id: str
        :returns: 文件内容为原始字节。收到 JSON 时，GetMediaResponse 对象中的 video_url 表示视频消息素材下载地址。仅返回操作状态时为 StatusResponse。
        :rtype: Union[bytes, AccountResponse[GetMediaResponse]]

        适用账号：小程序、公众号、服务号、小游戏。
        调用凭据：access_token 或 authorizer_access_token。
        官方页面：https://developers.weixin.qq.com/miniprogram/dev/server/API/kf-mgnt/kf-message/api_getmedia.html
        Markdown：https://developers.weixin.qq.com/miniprogram/dev/server/API/kf-mgnt/kf-message/api_getmedia.md
        """
        return self._request(
            "GET",
            "/cgi-bin/media/get",
            params=parse_query(MediaIdParams, {"media_id": media_id}),
            response_decoder=self.client.response_decoder.media,
            result_processor=self._with_download_urls(
                media_response_parser(GetMediaResponse), "video_url"
            ),
        )

    @validate_request
    def getonlinekflist(
        self, *, business_id: Optional[str] = None
    ) -> AccountResponse[GetOnlinekflistResponse]:
        """接口英文名：getonlinekflist

        该接口用于获取在线客服列表。

        :param business_id: 客服子商户的business_id，对于普通小程序客服不需要填business_id。
        :type business_id: Optional[str]
        :returns: GetOnlinekflistResponse 对象中的 kf_online_list 表示在线客服列表。仅返回操作状态时为 StatusResponse。
        :rtype: AccountResponse[GetOnlinekflistResponse]

        适用账号：小程序、公众号（仅认证）、服务号（仅认证）、小游戏。
        调用凭据：access_token 或 authorizer_access_token。
        官方页面：https://developers.weixin.qq.com/miniprogram/dev/server/API/kf-mgnt/kf-message/api_getonlinekflist.html
        Markdown：https://developers.weixin.qq.com/miniprogram/dev/server/API/kf-mgnt/kf-message/api_getonlinekflist.md
        """
        return self._request(
            "GET",
            "/cgi-bin/customservice/getonlinekflist",
            params=parse_query(CustomerServiceListParams, {"business_id": business_id}),
            result_processor=account_response_parser(GetOnlinekflistResponse),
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

        该接口用于发送客服消息。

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

        适用账号：小程序、公众号（仅认证）、服务号（仅认证）、小游戏。
        调用凭据：access_token 或 authorizer_access_token。
        支持服务通信二次加密与签名。
        官方页面：https://developers.weixin.qq.com/miniprogram/dev/server/API/kf-mgnt/kf-message/api_sendcustommessage.html
        Markdown：https://developers.weixin.qq.com/miniprogram/dev/server/API/kf-mgnt/kf-message/api_sendcustommessage.md
        """
        return self._encryptable_request(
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
    def setkfadmin(
        self,
        kf_openid: str,
        *,
        business_id: Optional[str] = None,
    ) -> StatusResponse:
        """接口英文名：setkfadmin

        该接口用于设置客服管理员。

        :param kf_openid: 账号openid。
        :type kf_openid: str
        :param business_id: 客服子商户的business_id，对于普通账号客服不需要填business_id。
        :type business_id: Optional[str]
        :returns: StatusResponse 对象，记录微信返回的操作状态。errcode 为非零值时，客户端抛出接口异常。
        :rtype: StatusResponse

        适用账号：小程序、公众号（仅认证）、服务号（仅认证）、小游戏。
        调用凭据：access_token 或 authorizer_access_token。
        官方页面：https://developers.weixin.qq.com/miniprogram/dev/server/API/kf-mgnt/kf-message/api_setkfadmin.html
        Markdown：https://developers.weixin.qq.com/miniprogram/dev/server/API/kf-mgnt/kf-message/api_setkfadmin.md
        """
        return self._request(
            "GET",
            "/customservice/kfaccount/setadmin",
            params=parse_query(
                CustomerServiceAdminParams,
                {"kf_openid": kf_openid, "business_id": business_id},
            ),
            allow_retry=False,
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

        该接口用于设置用户看到的客服输入状态。

        :param touser: 用户的 OpenID。
        :type touser: str
        :param command: 命令。
        :type command: str
        :param businessid: 子商户 ID，普通账号无需填写。
        :type businessid: Optional[str]
        :returns: StatusResponse 对象，记录微信返回的操作状态。errcode 为非零值时，客户端抛出接口异常。
        :rtype: StatusResponse

        适用账号：小程序、公众号（仅认证）、服务号（仅认证）、小游戏。
        调用凭据：access_token 或 authorizer_access_token。
        官方页面：https://developers.weixin.qq.com/miniprogram/dev/server/API/kf-mgnt/kf-message/api_typing.html
        Markdown：https://developers.weixin.qq.com/miniprogram/dev/server/API/kf-mgnt/kf-message/api_typing.md
        """
        return self._request(
            "POST",
            "/cgi-bin/message/custom/business/typing",
            json=TypingRequest(
                touser=touser, command=command, businessid=businessid
            ).to_payload(),
            result_processor=response_parser(StatusResponse),
        )

    @validate_request
    def uploadtempmedia(
        self, type: str, media: File
    ) -> AccountResponse[UploadTempMediaResponse]:
        """接口英文名：uploadTempMedia

        该接口用于新增临时素材。

        :param type: 媒体文件类型，分别有图片（image）、语音（voice）、视频（video）和缩略图（thumb）。
        :type type: str
        :param media: form-data 中媒体文件标识，有filename、filelength、content-type等信息。
        :type media: File
        :returns: UploadTempMediaResponse 对象，包含 type、media_id、created_at。仅返回操作状态时为 StatusResponse。
        :rtype: AccountResponse[UploadTempMediaResponse]

        适用账号：小程序、公众号、服务号、小游戏。
        调用凭据：access_token 或 authorizer_access_token。
        官方页面：https://developers.weixin.qq.com/miniprogram/dev/server/API/kf-mgnt/kf-message/api_uploadtempmedia.html
        Markdown：https://developers.weixin.qq.com/miniprogram/dev/server/API/kf-mgnt/kf-message/api_uploadtempmedia.md
        """
        return self._multipart(
            "/cgi-bin/media/upload",
            fields(media=media),
            fields(),
            parse_query(MediaTypeParams, {"type": type}),
            result_processor=account_response_parser(UploadTempMediaResponse),
        )
