"""微信公众号 notify/notify 接口。"""

from typing import Optional

from wechat_sdk.core.request import parse_query, validate_request
from wechat_sdk.core.responses import (
    AccountResponse,
    account_response_parser,
    response_parser,
)
from wechat_sdk.official_account.models.notify.notify import (
    AddWxaNewTemplateRequest,
    AddWxaNewTemplateResponse,
    DelwxanewtemplateRequest,
    GetCategoryResponse,
    GetPubnewtemplatekeywordsResponse,
    GetPubNewTemplatetitlesResponse,
    GetWxaPubNewTemplateResponse,
    SendNewSubscribeMsgRequest,
    StatusResponse,
    TemplateKeywordsParams,
    TemplateTitlesParams,
)

from ....core.request import JSON
from ...base_api import OfficialAccountAPI


class SubscribeNotifyAPI(OfficialAccountAPI):
    @validate_request
    def addwxanewtemplate(
        self, tid: str, kidList: list[int], sceneDesc: str
    ) -> AccountResponse[AddWxaNewTemplateResponse]:
        """接口英文名：addwxanewtemplate

        该接口用于从公共模板库选取关键词，生成账号可用的订阅通知模板。

        :param tid: 模板标题 id，可通过接口获取，也可登录小程序后台查看获取。
        :type tid: str
        :param kidList: 开发者自行组合好的模板关键词列表，关键词顺序可以自由搭配（例如 [3,5,4] 或 [4,5,3]），最多支持5个，最少2个关键词组合。
        :type kidList: list[int]
        :param sceneDesc: 服务场景描述，15个字以内。
        :type sceneDesc: str
        :returns: AddWxaNewTemplateResponse 对象中的 priTmplId 表示添加至帐号下的模板id，发送小程序订阅消息时所需。仅返回操作状态时为 StatusResponse。
        :rtype: AccountResponse[AddWxaNewTemplateResponse]

        适用账号：服务号（仅认证）。
        官方页面：https://developers.weixin.qq.com/doc/service/api/notify/notify/api_addwxanewtemplate.html
        官方 Markdown：https://developers.weixin.qq.com/doc/service/api/notify/notify/api_addwxanewtemplate.md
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

        该接口用于从账号的私有模板库删除指定订阅通知模板。

        :param priTmplId: 要删除的模板id。
        :type priTmplId: str
        :returns: StatusResponse 对象，记录微信返回的操作状态。errcode 为非零值时，客户端抛出接口异常。
        :rtype: StatusResponse

        适用账号：服务号（仅认证）。
        官方页面：https://developers.weixin.qq.com/doc/service/api/notify/notify/api_delwxanewtemplate.html
        官方 Markdown：https://developers.weixin.qq.com/doc/service/api/notify/notify/api_delwxanewtemplate.md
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

        该接口用于查询账号所属类目，以便查找可选用的公共订阅通知模板。

        :returns: GetCategoryResponse 对象，业务结果位于 data，其中的字段有 id、name。仅返回操作状态时为 StatusResponse。
        :rtype: AccountResponse[GetCategoryResponse]

        适用账号：服务号（仅认证）。
        官方页面：https://developers.weixin.qq.com/doc/service/api/notify/notify/api_getcategory.html
        官方 Markdown：https://developers.weixin.qq.com/doc/service/api/notify/notify/api_getcategory.md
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

        该接口用于查询指定公共订阅通知模板可选用的关键词。

        :param tid: 模板标题 id，可通过接口获取。
        :type tid: str
        :returns: GetPubnewtemplatekeywordsResponse 对象，包含 count、data。仅返回操作状态时为 StatusResponse。
        :rtype: AccountResponse[GetPubnewtemplatekeywordsResponse]

        适用账号：服务号（仅认证）。
        官方页面：https://developers.weixin.qq.com/doc/service/api/notify/notify/api_getpubnewtemplatekeywords.html
        官方 Markdown：https://developers.weixin.qq.com/doc/service/api/notify/notify/api_getpubnewtemplatekeywords.md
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

        该接口用于按账号类目查询公共订阅通知模板列表。

        :param ids: 类目 id，多个用逗号隔开。
        :type ids: str
        :param start: 用于分页，表示从 start 开始。
        :type start: int
        :param limit: 用于分页，表示拉取 limit 条记录。
        :type limit: int
        :returns: GetPubNewTemplatetitlesResponse 对象，包含 count、data。仅返回操作状态时为 StatusResponse。
        :rtype: AccountResponse[GetPubNewTemplatetitlesResponse]

        适用账号：服务号（仅认证）。
        官方页面：https://developers.weixin.qq.com/doc/service/api/notify/notify/api_getpubnewtemplatetitles.html
        官方 Markdown：https://developers.weixin.qq.com/doc/service/api/notify/notify/api_getpubnewtemplatetitles.md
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
    def getwxapubnewtemplate(self) -> AccountResponse[GetWxaPubNewTemplateResponse]:
        """接口英文名：getwxapubnewtemplate

        该接口用于查询当前账号已选用的订阅通知模板。

        :returns: GetWxaPubNewTemplateResponse 对象，业务结果位于 data，其中的字段有 priTmplId、title、content。仅返回操作状态时为 StatusResponse。
        :rtype: AccountResponse[GetWxaPubNewTemplateResponse]

        适用账号：服务号（仅认证）。
        官方页面：https://developers.weixin.qq.com/doc/service/api/notify/notify/api_getwxapubnewtemplate.html
        官方 Markdown：https://developers.weixin.qq.com/doc/service/api/notify/notify/api_getwxapubnewtemplate.md
        """
        return self._request(
            "GET",
            "/wxaapi/newtmpl/gettemplate",
            result_processor=account_response_parser(GetWxaPubNewTemplateResponse),
        )

    @validate_request
    def sendnewsubscribemsg(
        self,
        touser: str,
        template_id: str,
        data: JSON,
        *,
        page: Optional[str] = None,
        miniprogram_state: Optional[str] = None,
        lang: Optional[str] = "zh_CN",
        miniprogram: Optional[JSON] = None,
        client_msg_id: Optional[str] = None,
    ) -> StatusResponse:
        """接口英文名：sendNewSubscribeMsg

        该接口用于向已订阅的用户发送指定模板的订阅通知。

        :param touser: 接收者（用户）的 openid。
        :type touser: str
        :param template_id: 所需下发的订阅模板id。
        :type template_id: str
        :param data: 按所选模板的关键词名传入对象，每个关键词包含 value 字段。例如 ``{"phrase3": {"value": "审核通过"}}``。
        :type data: JSON
        :param page: 点击模板卡片后的跳转页面，仅限本小程序内的页面。
        :type page: Optional[str]
        :param miniprogram_state: 跳转小程序类型：developer为开发版。
        :type miniprogram_state: Optional[str]
        :param lang: 进入小程序查看”的语言类型，支持zh_CN(简体中文)、en_US(英文)、zh_HK(繁体中文)、zh_TW(繁体中文)，默认为zh_CN。
        :type lang: Optional[str]
        :param miniprogram: 消息关联的小程序信息。
        :type miniprogram: Optional[JSON]
        :param client_msg_id: 调用方生成的消息标识。
        :type client_msg_id: Optional[str]
        :returns: StatusResponse 对象，记录微信返回的操作状态。errcode 为非零值时，客户端抛出接口异常。
        :rtype: StatusResponse

        适用账号：服务号（仅认证）。
        官方页面：https://developers.weixin.qq.com/doc/service/api/notify/notify/api_sendnewsubscribemsg.html
        官方 Markdown：https://developers.weixin.qq.com/doc/service/api/notify/notify/api_sendnewsubscribemsg.md
        """
        return self._request(
            "POST",
            "/cgi-bin/message/subscribe/bizsend",
            json=SendNewSubscribeMsgRequest(
                touser=touser,
                template_id=template_id,
                data=data,
                page=page,
                miniprogram_state=miniprogram_state,
                lang=lang,
                miniprogram=miniprogram,
                client_msg_id=client_msg_id,
            ).to_payload(),
            result_processor=response_parser(StatusResponse),
        )
