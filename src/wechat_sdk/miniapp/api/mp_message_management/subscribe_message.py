from typing import List, Optional

from wechat_sdk.core.request import JSON, parse_query, validate_request
from wechat_sdk.core.responses import (
    AccountResponse,
    account_response_parser,
    response_parser,
)
from wechat_sdk.miniapp.base_api import MiniAppAPI
from wechat_sdk.miniapp.models.mp_message_management.subscribe_message import (
    AddWxaNewTemplateRequest,
    AddWxaNewTemplateResponse,
    DelwxanewtemplateRequest,
    GetCategoryResponse,
    GetPubnewtemplatekeywordsResponse,
    GetPubNewTemplatetitlesResponse,
    GetUserNotifyRequest,
    GetUserNotifyResponse,
    GetWxaPubNewTemplateResponse,
    SendMessageRequest,
    SetUserNotifyExtRequest,
    SetUserNotifyRequest,
    StatusResponse,
    TemplateKeywordsParams,
    TemplateTitlesParams,
)


class SubscribeMessageAPI(MiniAppAPI):
    @validate_request
    def addwxanewtemplate(
        self, tid: str, kidList: List[int], sceneDesc: str
    ) -> AccountResponse[AddWxaNewTemplateResponse]:
        """接口英文名：addwxanewtemplate

        该接口用于选用模板。

        :param tid: 模板标题 id，可通过接口获取，也可登录小程序后台查看获取。
        :type tid: str
        :param kidList: 开发者自行组合好的模板关键词列表，关键词顺序可以自由搭配（例如 [3,5,4] 或 [4,5,3]），最多支持5个，最少2个关键词组合。
        :type kidList: List[int]
        :param sceneDesc: 服务场景描述，15个字以内。
        :type sceneDesc: str
        :returns: AddWxaNewTemplateResponse 对象中的 priTmplId 表示添加至帐号下的模板id，发送小程序订阅消息时所需。仅返回操作状态时为 StatusResponse。
        :rtype: AccountResponse[AddWxaNewTemplateResponse]

        适用账号：小程序、公众号（仅认证）、服务号（仅认证）、小游戏。
        调用凭据：access_token 或 authorizer_access_token。
        官方页面：https://developers.weixin.qq.com/miniprogram/dev/server/API/mp-message-management/subscribe-message/api_addwxanewtemplate.html
        Markdown：https://developers.weixin.qq.com/miniprogram/dev/server/API/mp-message-management/subscribe-message/api_addwxanewtemplate.md
        """
        return self._request(
            "POST",
            "/wxaapi/newtmpl/addtemplate",
            json=AddWxaNewTemplateRequest(
                tid=tid, kidList=kidList, sceneDesc=sceneDesc
            ).to_payload(),
            result_processor=account_response_parser(AddWxaNewTemplateResponse),
        )

    @validate_request
    def delwxanewtemplate(self, priTmplId: str) -> StatusResponse:
        """接口英文名：delwxanewtemplate

        该接口用于删除模板。

        :param priTmplId: 要删除的模板id。
        :type priTmplId: str
        :returns: StatusResponse 对象，记录微信返回的操作状态。errcode 为非零值时，客户端抛出接口异常。
        :rtype: StatusResponse

        适用账号：小程序、公众号（仅认证）、服务号（仅认证）、小游戏。
        调用凭据：access_token 或 authorizer_access_token。
        官方页面：https://developers.weixin.qq.com/miniprogram/dev/server/API/mp-message-management/subscribe-message/api_delwxanewtemplate.html
        Markdown：https://developers.weixin.qq.com/miniprogram/dev/server/API/mp-message-management/subscribe-message/api_delwxanewtemplate.md
        """
        return self._request(
            "POST",
            "/wxaapi/newtmpl/deltemplate",
            json=DelwxanewtemplateRequest(priTmplId=priTmplId).to_payload(),
            result_processor=response_parser(StatusResponse),
        )

    @validate_request
    def getcategory(self) -> AccountResponse[GetCategoryResponse]:
        """接口英文名：getCategory

        该接口用于获取类目。

        :returns: GetCategoryResponse 对象，业务结果位于 data，其中的字段有 id、name。仅返回操作状态时为 StatusResponse。
        :rtype: AccountResponse[GetCategoryResponse]

        适用账号：小程序、公众号（仅认证）、服务号（仅认证）、小游戏。
        调用凭据：access_token 或 authorizer_access_token。
        官方页面：https://developers.weixin.qq.com/miniprogram/dev/server/API/mp-message-management/subscribe-message/api_getcategory.html
        Markdown：https://developers.weixin.qq.com/miniprogram/dev/server/API/mp-message-management/subscribe-message/api_getcategory.md
        """
        return self._request(
            "GET",
            "/wxaapi/newtmpl/getcategory",
            result_processor=account_response_parser(GetCategoryResponse),
        )

    @validate_request
    def getpubnewtemplatekeywords(
        self, tid: str
    ) -> AccountResponse[GetPubnewtemplatekeywordsResponse]:
        """接口英文名：getpubnewtemplatekeywords

        该接口用于获取模板中的关键词。

        :param tid: 模板标题 id，可通过接口获取。
        :type tid: str
        :returns: GetPubnewtemplatekeywordsResponse 对象，包含 count、data。仅返回操作状态时为 StatusResponse。
        :rtype: AccountResponse[GetPubnewtemplatekeywordsResponse]

        适用账号：小程序、公众号（仅认证）、服务号（仅认证）、小游戏。
        调用凭据：access_token 或 authorizer_access_token。
        官方页面：https://developers.weixin.qq.com/miniprogram/dev/server/API/mp-message-management/subscribe-message/api_getpubnewtemplatekeywords.html
        Markdown：https://developers.weixin.qq.com/miniprogram/dev/server/API/mp-message-management/subscribe-message/api_getpubnewtemplatekeywords.md
        """
        return self._request(
            "GET",
            "/wxaapi/newtmpl/getpubtemplatekeywords",
            params=parse_query(TemplateKeywordsParams, {"tid": tid}),
            result_processor=account_response_parser(GetPubnewtemplatekeywordsResponse),
        )

    @validate_request
    def getpubnewtemplatetitles(
        self, ids: str, start: int, limit: int
    ) -> AccountResponse[GetPubNewTemplatetitlesResponse]:
        """接口英文名：getPubNewTemplatetitles

        该接口用于获取类目下的公共模板。

        :param ids: 类目 id，多个用逗号隔开。
        :type ids: str
        :param start: 用于分页，表示从 start 开始。
        :type start: int
        :param limit: 用于分页，表示拉取 limit 条记录。
        :type limit: int
        :returns: GetPubNewTemplatetitlesResponse 对象，包含 count、data。仅返回操作状态时为 StatusResponse。
        :rtype: AccountResponse[GetPubNewTemplatetitlesResponse]

        适用账号：小程序、公众号（仅认证）、服务号（仅认证）、小游戏。
        调用凭据：access_token 或 authorizer_access_token。
        官方页面：https://developers.weixin.qq.com/miniprogram/dev/server/API/mp-message-management/subscribe-message/api_getpubnewtemplatetitles.html
        Markdown：https://developers.weixin.qq.com/miniprogram/dev/server/API/mp-message-management/subscribe-message/api_getpubnewtemplatetitles.md
        """
        return self._request(
            "GET",
            "/wxaapi/newtmpl/getpubtemplatetitles",
            params=parse_query(
                TemplateTitlesParams, {"ids": ids, "start": start, "limit": limit}
            ),
            result_processor=account_response_parser(GetPubNewTemplatetitlesResponse),
        )

    @validate_request
    def getusernotify(
        self, openid: str, notify_code: str, notify_type: int
    ) -> AccountResponse[GetUserNotifyResponse]:
        """接口英文名：getUserNotify

        该接口用于查询服务卡片状态。

        :param openid: 用户身份标识符。
        :type openid: str
        :param notify_code: 动态更新令牌。
        :type notify_code: str
        :param notify_type: 卡片id。
        :type notify_type: int
        :returns: GetUserNotifyResponse 对象中的 notify_info 表示卡片状态。仅返回操作状态时为 StatusResponse。
        :rtype: AccountResponse[GetUserNotifyResponse]

        适用账号：小程序、小游戏。
        调用凭据：access_token 或 authorizer_access_token。
        官方页面：https://developers.weixin.qq.com/miniprogram/dev/server/API/mp-message-management/subscribe-message/api_getusernotify.html
        Markdown：https://developers.weixin.qq.com/miniprogram/dev/server/API/mp-message-management/subscribe-message/api_getusernotify.md
        """
        return self._request(
            "POST",
            "/wxa/get_user_notify",
            json=GetUserNotifyRequest(
                openid=openid, notify_code=notify_code, notify_type=notify_type
            ).to_payload(),
            result_processor=account_response_parser(GetUserNotifyResponse),
        )

    @validate_request
    def getwxapubnewtemplate(self) -> AccountResponse[GetWxaPubNewTemplateResponse]:
        """接口英文名：getwxapubnewtemplate

        该接口用于获取已有模板列表。

        :returns: GetWxaPubNewTemplateResponse 对象，业务结果位于 data，其中的字段有 priTmplId、title、content。仅返回操作状态时为 StatusResponse。
        :rtype: AccountResponse[GetWxaPubNewTemplateResponse]

        适用账号：小程序、公众号（仅认证）、服务号（仅认证）、小游戏。
        调用凭据：access_token 或 authorizer_access_token。
        官方页面：https://developers.weixin.qq.com/miniprogram/dev/server/API/mp-message-management/subscribe-message/api_getwxapubnewtemplate.html
        Markdown：https://developers.weixin.qq.com/miniprogram/dev/server/API/mp-message-management/subscribe-message/api_getwxapubnewtemplate.md
        """
        return self._request(
            "GET",
            "/wxaapi/newtmpl/gettemplate",
            result_processor=account_response_parser(GetWxaPubNewTemplateResponse),
        )

    @validate_request
    def sendmessage(
        self,
        template_id: str,
        touser: str,
        data: JSON,
        *,
        miniprogram_state: Optional[str] = None,
        lang: Optional[str] = "zh_CN",
        page: Optional[str] = None,
    ) -> StatusResponse:
        """接口英文名：sendMessage

        该接口用于发送订阅消息。

        :param template_id: 所需下发的订阅模板id。
        :type template_id: str
        :param touser: 接收者（用户）的 openid。
        :type touser: str
        :param data: 按所选模板的关键词名传入对象，每个关键词包含 value 字段。例如 ``{"phrase3": {"value": "审核通过"}}``。
        :type data: JSON
        :param miniprogram_state: 跳转小程序类型：developer为开发版。
        :type miniprogram_state: Optional[str]
        :param lang: 进入小程序查看”的语言类型，支持zh_CN(简体中文)、en_US(英文)、zh_HK(繁体中文)、zh_TW(繁体中文)，默认为zh_CN。
        :type lang: Optional[str]
        :param page: 点击模板卡片后的跳转页面，仅限本小程序内的页面。
        :type page: Optional[str]
        :returns: StatusResponse 对象，记录微信返回的操作状态。errcode 为非零值时，客户端抛出接口异常。
        :rtype: StatusResponse

        适用账号：小程序、小游戏。
        调用凭据：access_token 或 authorizer_access_token。
        官方页面：https://developers.weixin.qq.com/miniprogram/dev/server/API/mp-message-management/subscribe-message/api_sendmessage.html
        Markdown：https://developers.weixin.qq.com/miniprogram/dev/server/API/mp-message-management/subscribe-message/api_sendmessage.md
        """
        return self._request(
            "POST",
            "/cgi-bin/message/subscribe/send",
            json=SendMessageRequest(
                template_id=template_id,
                page=page,
                touser=touser,
                data=data,
                miniprogram_state=miniprogram_state,
                lang=lang,
            ).to_payload(),
            result_processor=response_parser(StatusResponse),
        )

    @validate_request
    def setusernotify(
        self,
        openid: str,
        notify_type: int,
        notify_code: str,
        content_json: str,
        *,
        check_json: Optional[str] = None,
    ) -> StatusResponse:
        """接口英文名：setUserNotify

        该接口用于激活与更新服务卡片。

        :param openid: 用户身份标识符。
        :type openid: str
        :param notify_type: 卡片id。
        :type notify_type: int
        :param notify_code: 动态更新令牌。
        :type notify_code: str
        :param content_json: 卡片状态及业务字段组成的 JSON 字符串。cur_status 和其余字段的取值按卡片模板定义。
        :type content_json: str
        :param check_json: 使用微信支付订单号激活卡片时必填的 JSON 字符串。pay_amount 和 pay_time 均为无符号整数，分别为支付金额和秒级支付时间戳。可选 pay_channel 为 0（普通微信支付）或 1001（支付分）。
        :type check_json: Optional[str]
        :returns: StatusResponse 对象，记录微信返回的操作状态。errcode 为非零值时，客户端抛出接口异常。
        :rtype: StatusResponse

        适用账号：小程序、小游戏。
        调用凭据：access_token 或 authorizer_access_token。
        官方页面：https://developers.weixin.qq.com/miniprogram/dev/server/API/mp-message-management/subscribe-message/api_setusernotify.html
        Markdown：https://developers.weixin.qq.com/miniprogram/dev/server/API/mp-message-management/subscribe-message/api_setusernotify.md
        """
        return self._request(
            "POST",
            "/wxa/set_user_notify",
            json=SetUserNotifyRequest(
                openid=openid,
                notify_type=notify_type,
                notify_code=notify_code,
                content_json=content_json,
                check_json=check_json,
            ).to_payload(),
            result_processor=response_parser(StatusResponse),
        )

    @validate_request
    def setusernotifyext(
        self, openid: str, notify_type: int, notify_code: str, ext_json: str
    ) -> StatusResponse:
        """接口英文名：setUserNotifyExt

        该接口用于更新服务卡片扩展信息。

        :param openid: 用户身份标识符。
        :type openid: str
        :param notify_type: 卡片id。
        :type notify_type: int
        :param notify_code: 动态更新令牌。
        :type notify_code: str
        :param ext_json: 扩展信息，不同卡片的定义不同，可在文中（1.1中各模版定义链接）中查阅。
        :type ext_json: str
        :returns: StatusResponse 对象，记录微信返回的操作状态。errcode 为非零值时，客户端抛出接口异常。
        :rtype: StatusResponse

        适用账号：小程序、小游戏。
        调用凭据：access_token 或 authorizer_access_token。
        官方页面：https://developers.weixin.qq.com/miniprogram/dev/server/API/mp-message-management/subscribe-message/api_setusernotifyext.html
        Markdown：https://developers.weixin.qq.com/miniprogram/dev/server/API/mp-message-management/subscribe-message/api_setusernotifyext.md
        """
        return self._request(
            "POST",
            "/wxa/set_user_notifyext",
            json=SetUserNotifyExtRequest(
                openid=openid,
                notify_type=notify_type,
                notify_code=notify_code,
                ext_json=ext_json,
            ).to_payload(),
            result_processor=response_parser(StatusResponse),
        )
