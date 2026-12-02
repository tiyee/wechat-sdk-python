# Generated from src/miniapp/api/mp_message_management/subscribe_message.py by tools/generate_aio_api.py.
from typing import List, Optional

from wechat_sdk.core.request import (
    JSON,
    parse_query,
    renamed_keywords,
    validate_request,
)
from wechat_sdk.core.responses import response_parser
from wechat_sdk.miniapp.aio_api._base import MiniAppAPI
from wechat_sdk.miniapp.models.mp_message_management.subscribe_message import (
    AddWxaNewTemplateRequest,
    AddWxaNewTemplateResponse,
    DelWxaNewTemplateRequest,
    GetCategoryResponse,
    GetPubNewTemplateKeywordsResponse,
    GetPubNewTemplateTitlesResponse,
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
    @renamed_keywords(kidList="kid_list", sceneDesc="scene_desc")
    @validate_request
    async def add_wxa_new_template(
        self, tid: str, kid_list: List[int], scene_desc: str
    ) -> AddWxaNewTemplateResponse:
        """接口英文名：addwxanewtemplate

        该接口用于选用模板。

        :param tid: 模板标题 id，可通过接口获取，也可登录小程序后台查看获取。
        :type tid: str
        :param kid_list: 开发者自行组合好的模板关键词列表，关键词顺序可以自由搭配（例如 [3,5,4] 或 [4,5,3]），最多支持5个，最少2个关键词组合。
        :type kid_list: List[int]
        :param scene_desc: 服务场景描述，15个字以内。
        :type scene_desc: str
        :returns: AddWxaNewTemplateResponse 对象中的 pri_tmpl_id 表示添加至帐号下的模板id，发送小程序订阅消息时所需。
        :rtype: AddWxaNewTemplateResponse

        适用账号：小程序、公众号（仅认证）、服务号（仅认证）、小游戏。
        调用凭据：access_token 或 authorizer_access_token。
        官方页面：https://developers.weixin.qq.com/miniprogram/dev/server/API/mp-message-management/subscribe-message/api_addwxanewtemplate.html
        Markdown：https://developers.weixin.qq.com/miniprogram/dev/server/API/mp-message-management/subscribe-message/api_addwxanewtemplate.md
        """
        return await self._arequest(
            "POST",
            "/wxaapi/newtmpl/addtemplate",
            json=AddWxaNewTemplateRequest(
                tid=tid, kid_list=kid_list, scene_desc=scene_desc
            ).to_payload(),
            result_processor=response_parser(AddWxaNewTemplateResponse),
        )

    @renamed_keywords(priTmplId="pri_tmpl_id")
    @validate_request
    async def del_wxa_new_template(self, pri_tmpl_id: str) -> StatusResponse:
        """接口英文名：delwxanewtemplate

        该接口用于删除模板。

        :param pri_tmpl_id: 要删除的模板id。
        :type pri_tmpl_id: str
        :returns: StatusResponse 对象，记录微信返回的操作状态。errcode 为非零值时，客户端抛出接口异常。
        :rtype: StatusResponse

        适用账号：小程序、公众号（仅认证）、服务号（仅认证）、小游戏。
        调用凭据：access_token 或 authorizer_access_token。
        官方页面：https://developers.weixin.qq.com/miniprogram/dev/server/API/mp-message-management/subscribe-message/api_delwxanewtemplate.html
        Markdown：https://developers.weixin.qq.com/miniprogram/dev/server/API/mp-message-management/subscribe-message/api_delwxanewtemplate.md
        """
        return await self._arequest(
            "POST",
            "/wxaapi/newtmpl/deltemplate",
            json=DelWxaNewTemplateRequest(pri_tmpl_id=pri_tmpl_id).to_payload(),
            result_processor=response_parser(StatusResponse),
        )

    @validate_request
    async def get_category(self) -> GetCategoryResponse:
        """接口英文名：getCategory

        该接口用于获取类目。

        :returns: GetCategoryResponse 对象，业务结果位于 data，其中的字段有 id、name。
        :rtype: GetCategoryResponse

        适用账号：小程序、公众号（仅认证）、服务号（仅认证）、小游戏。
        调用凭据：access_token 或 authorizer_access_token。
        官方页面：https://developers.weixin.qq.com/miniprogram/dev/server/API/mp-message-management/subscribe-message/api_getcategory.html
        Markdown：https://developers.weixin.qq.com/miniprogram/dev/server/API/mp-message-management/subscribe-message/api_getcategory.md
        """
        return await self._arequest(
            "GET",
            "/wxaapi/newtmpl/getcategory",
            result_processor=response_parser(GetCategoryResponse),
        )

    @validate_request
    async def get_pub_new_template_keywords(
        self, tid: str
    ) -> GetPubNewTemplateKeywordsResponse:
        """接口英文名：getpubnewtemplatekeywords

        该接口用于获取模板中的关键词。

        :param tid: 模板标题 id，可通过接口获取。
        :type tid: str
        :returns: GetPubNewTemplateKeywordsResponse 对象，包含 count、data。
        :rtype: GetPubNewTemplateKeywordsResponse

        适用账号：小程序、公众号（仅认证）、服务号（仅认证）、小游戏。
        调用凭据：access_token 或 authorizer_access_token。
        官方页面：https://developers.weixin.qq.com/miniprogram/dev/server/API/mp-message-management/subscribe-message/api_getpubnewtemplatekeywords.html
        Markdown：https://developers.weixin.qq.com/miniprogram/dev/server/API/mp-message-management/subscribe-message/api_getpubnewtemplatekeywords.md
        """
        return await self._arequest(
            "GET",
            "/wxaapi/newtmpl/getpubtemplatekeywords",
            params=parse_query(TemplateKeywordsParams, {"tid": tid}),
            result_processor=response_parser(GetPubNewTemplateKeywordsResponse),
        )

    @validate_request
    async def get_pub_new_template_titles(
        self, ids: str, start: int, limit: int
    ) -> GetPubNewTemplateTitlesResponse:
        """接口英文名：getPubNewTemplatetitles

        该接口用于获取类目下的公共模板。

        :param ids: 类目 id，多个用逗号隔开。
        :type ids: str
        :param start: 用于分页，表示从 start 开始。
        :type start: int
        :param limit: 用于分页，表示拉取 limit 条记录。
        :type limit: int
        :returns: GetPubNewTemplateTitlesResponse 对象，包含 count、data。
        :rtype: GetPubNewTemplateTitlesResponse

        适用账号：小程序、公众号（仅认证）、服务号（仅认证）、小游戏。
        调用凭据：access_token 或 authorizer_access_token。
        官方页面：https://developers.weixin.qq.com/miniprogram/dev/server/API/mp-message-management/subscribe-message/api_getpubnewtemplatetitles.html
        Markdown：https://developers.weixin.qq.com/miniprogram/dev/server/API/mp-message-management/subscribe-message/api_getpubnewtemplatetitles.md
        """
        return await self._arequest(
            "GET",
            "/wxaapi/newtmpl/getpubtemplatetitles",
            params=parse_query(
                TemplateTitlesParams, {"ids": ids, "start": start, "limit": limit}
            ),
            result_processor=response_parser(GetPubNewTemplateTitlesResponse),
        )

    @renamed_keywords(openid="open_id")
    @validate_request
    async def get_user_notify(
        self, open_id: str, notify_code: str, notify_type: int
    ) -> GetUserNotifyResponse:
        """接口英文名：getUserNotify

        该接口用于查询服务卡片状态。

        :param open_id: 用户身份标识符。
        :type open_id: str
        :param notify_code: 动态更新令牌。
        :type notify_code: str
        :param notify_type: 卡片id。
        :type notify_type: int
        :returns: GetUserNotifyResponse 对象中的 notify_info 表示卡片状态。
        :rtype: GetUserNotifyResponse

        适用账号：小程序、小游戏。
        调用凭据：access_token 或 authorizer_access_token。
        官方页面：https://developers.weixin.qq.com/miniprogram/dev/server/API/mp-message-management/subscribe-message/api_getusernotify.html
        Markdown：https://developers.weixin.qq.com/miniprogram/dev/server/API/mp-message-management/subscribe-message/api_getusernotify.md
        """
        return await self._arequest(
            "POST",
            "/wxa/get_user_notify",
            json=GetUserNotifyRequest(
                openid=open_id, notify_code=notify_code, notify_type=notify_type
            ).to_payload(),
            result_processor=response_parser(GetUserNotifyResponse),
        )

    @validate_request
    async def get_wxa_pub_new_template(self) -> GetWxaPubNewTemplateResponse:
        """接口英文名：getwxapubnewtemplate

        该接口用于获取已有模板列表。

        :returns: GetWxaPubNewTemplateResponse 对象，业务结果位于 data，其中的字段有 pri_tmpl_id、title、content。
        :rtype: GetWxaPubNewTemplateResponse

        适用账号：小程序、公众号（仅认证）、服务号（仅认证）、小游戏。
        调用凭据：access_token 或 authorizer_access_token。
        官方页面：https://developers.weixin.qq.com/miniprogram/dev/server/API/mp-message-management/subscribe-message/api_getwxapubnewtemplate.html
        Markdown：https://developers.weixin.qq.com/miniprogram/dev/server/API/mp-message-management/subscribe-message/api_getwxapubnewtemplate.md
        """
        return await self._arequest(
            "GET",
            "/wxaapi/newtmpl/gettemplate",
            result_processor=response_parser(GetWxaPubNewTemplateResponse),
        )

    @renamed_keywords(touser="to_user", miniprogram_state="mini_program_state")
    @validate_request
    async def send_message(
        self,
        template_id: str,
        to_user: str,
        data: JSON,
        *,
        mini_program_state: Optional[str] = None,
        lang: Optional[str] = "zh_CN",
        page: Optional[str] = None,
    ) -> StatusResponse:
        """接口英文名：sendMessage

        该接口用于发送订阅消息。

        :param template_id: 所需下发的订阅模板id。
        :type template_id: str
        :param to_user: 接收者（用户）的 openid。
        :type to_user: str
        :param data: 按所选模板的关键词名传入对象，每个关键词包含 value 字段。例如 ``{"phrase3": {"value": "审核通过"}}``。
        :type data: JSON
        :param mini_program_state: 跳转小程序类型：developer为开发版。
        :type mini_program_state: Optional[str]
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
        return await self._arequest(
            "POST",
            "/cgi-bin/message/subscribe/send",
            json=SendMessageRequest(
                template_id=template_id,
                page=page,
                to_user=to_user,
                data=data,
                mini_program_state=mini_program_state,
                lang=lang,
            ).to_payload(),
            result_processor=response_parser(StatusResponse),
        )

    @renamed_keywords(openid="open_id")
    @validate_request
    async def set_user_notify(
        self,
        open_id: str,
        notify_type: int,
        notify_code: str,
        content_json: str,
        *,
        check_json: Optional[str] = None,
    ) -> StatusResponse:
        """接口英文名：setUserNotify

        该接口用于激活与更新服务卡片。

        :param open_id: 用户身份标识符。
        :type open_id: str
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
        return await self._arequest(
            "POST",
            "/wxa/set_user_notify",
            json=SetUserNotifyRequest(
                openid=open_id,
                notify_type=notify_type,
                notify_code=notify_code,
                content_json=content_json,
                check_json=check_json,
            ).to_payload(),
            result_processor=response_parser(StatusResponse),
        )

    @renamed_keywords(openid="open_id")
    @validate_request
    async def set_user_notify_ext(
        self, open_id: str, notify_type: int, notify_code: str, ext_json: str
    ) -> StatusResponse:
        """接口英文名：setUserNotifyExt

        该接口用于更新服务卡片扩展信息。

        :param open_id: 用户身份标识符。
        :type open_id: str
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
        return await self._arequest(
            "POST",
            "/wxa/set_user_notifyext",
            json=SetUserNotifyExtRequest(
                openid=open_id,
                notify_type=notify_type,
                notify_code=notify_code,
                ext_json=ext_json,
            ).to_payload(),
            result_processor=response_parser(StatusResponse),
        )
