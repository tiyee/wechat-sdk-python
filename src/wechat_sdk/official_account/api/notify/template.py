"""微信公众号 notify/template 接口。"""

from typing import Optional

from wechat_sdk.core.request import validate_request
from wechat_sdk.core.responses import (
    AccountResponse,
    account_response_parser,
    response_parser,
)
from wechat_sdk.official_account.models.notify.template import (
    AddTemplateRequest,
    AddTemplateResponse,
    DeleteTemplateRequest,
    GetAllTemplatesResponse,
    GetIndustryResponse,
    QueryBlockTmplMsgRequest,
    QueryBlockTmplMsgResponse,
    SendTemplateMessageRequest,
    SendTemplateMessageResponse,
    SetIndustryRequest,
    StatusResponse,
)

from ....core.request import JSON
from ...base_api import OfficialAccountAPI


class TemplateAPI(OfficialAccountAPI):
    @validate_request
    def addtemplate(
        self, template_id_short: str, keyword_name_list: list[str]
    ) -> AccountResponse[AddTemplateResponse]:
        """接口英文名：addTemplate

        该接口用于从类目或行业模板库选用模板并获取模板 ID。

        :param template_id_short: 模板库中模板的编号，有“TM”和“OPENTMTM”等形式,对于类目模板，为纯数字ID。
        :type template_id_short: str
        :param keyword_name_list: 选用的类目模板的关键词,按顺序传入,如果为空，或者关键词不在模板库中，会返回40246错误码。
        :type keyword_name_list: list[str]
        :returns: AddTemplateResponse 对象中的 template_id 表示模板ID。仅返回操作状态时为 StatusResponse。
        :rtype: AccountResponse[AddTemplateResponse]

        适用账号：服务号（仅认证）。
        官方页面：https://developers.weixin.qq.com/doc/service/api/notify/template/api_addtemplate.html
        官方 Markdown：https://developers.weixin.qq.com/doc/service/api/notify/template/api_addtemplate.md
        """
        return self._request(
            "POST",
            "/cgi-bin/template/api_add_template",
            json=AddTemplateRequest(
                template_id_short=template_id_short, keyword_name_list=keyword_name_list
            ).to_payload(),
            result_processor=account_response_parser(AddTemplateResponse),
        )

    @validate_request
    def deletetemplate(self, template_id: str) -> StatusResponse:
        """接口英文名：deleteTemplate

        该接口用于根据模板 ID 删除账号已选用的消息模板。

        :param template_id: 公众账号下模板消息ID, 包括类目模板ID。
        :type template_id: str
        :returns: StatusResponse 对象，记录微信返回的操作状态。errcode 为非零值时，客户端抛出接口异常。
        :rtype: StatusResponse

        适用账号：服务号（仅认证）。
        官方页面：https://developers.weixin.qq.com/doc/service/api/notify/template/api_deletetemplate.html
        官方 Markdown：https://developers.weixin.qq.com/doc/service/api/notify/template/api_deletetemplate.md
        """
        return self._request(
            "POST",
            "/cgi-bin/template/del_private_template",
            json=DeleteTemplateRequest(template_id=template_id).to_payload(),
            result_processor=response_parser(StatusResponse),
        )

    @validate_request
    def getalltemplates(self) -> AccountResponse[GetAllTemplatesResponse]:
        """接口英文名：getAllTemplates

        该接口用于列出当前账号已选用的消息模板。

        :returns: GetAllTemplatesResponse 对象中的 template_list 表示模版列表。仅返回操作状态时为 StatusResponse。
        :rtype: AccountResponse[GetAllTemplatesResponse]

        适用账号：服务号（仅认证）。
        官方页面：https://developers.weixin.qq.com/doc/service/api/notify/template/api_getalltemplates.html
        官方 Markdown：https://developers.weixin.qq.com/doc/service/api/notify/template/api_getalltemplates.md
        """
        return self._request(
            "GET",
            "/cgi-bin/template/get_all_private_template",
            result_processor=account_response_parser(GetAllTemplatesResponse),
        )

    @validate_request
    def getindustry(self) -> AccountResponse[GetIndustryResponse]:
        """接口英文名：getIndustry

        该接口用于查询服务号为模板消息设置的所属行业。

        :returns: GetIndustryResponse 对象，包含 primary_industry、secondary_industry。仅返回操作状态时为 StatusResponse。
        :rtype: AccountResponse[GetIndustryResponse]

        适用账号：服务号（仅认证）。
        官方页面：https://developers.weixin.qq.com/doc/service/api/notify/template/api_getindustry.html
        官方 Markdown：https://developers.weixin.qq.com/doc/service/api/notify/template/api_getindustry.md
        """
        return self._request(
            "GET",
            "/cgi-bin/template/get_industry",
            result_processor=account_response_parser(GetIndustryResponse),
        )

    @validate_request
    def queryblocktmplmsg(
        self, tmpl_msg_id: str, largest_id: int, limit: int
    ) -> AccountResponse[QueryBlockTmplMsgResponse]:
        """接口英文名：queryBlockTmplMsg

        该接口用于查询被微信拦截的模板消息记录。

        :param tmpl_msg_id: 被拦截的模板消息id。
        :type tmpl_msg_id: str
        :param largest_id: 上一页查询结果最大的id，用于翻页，第一次传0。
        :type largest_id: int
        :param limit: 单页查询的大小，最大100。
        :type limit: int
        :returns: QueryBlockTmplMsgResponse 对象中的 msginfo 表示消息信息。仅返回操作状态时为 StatusResponse。
        :rtype: AccountResponse[QueryBlockTmplMsgResponse]

        适用账号：服务号（仅认证）。
        官方页面：https://developers.weixin.qq.com/doc/service/api/notify/template/api_queryblocktmplmsg.html
        官方 Markdown：https://developers.weixin.qq.com/doc/service/api/notify/template/api_queryblocktmplmsg.md
        """
        return self._request(
            "POST",
            "/wxa/sec/queryblocktmplmsg",
            json=QueryBlockTmplMsgRequest(
                tmpl_msg_id=tmpl_msg_id, largest_id=largest_id, limit=limit
            ).to_payload(),
            result_processor=account_response_parser(QueryBlockTmplMsgResponse),
        )

    @validate_request
    def sendtemplatemessage(
        self,
        touser: str,
        template_id: str,
        data: JSON,
        *,
        url: Optional[str] = None,
        miniprogram: Optional[JSON] = None,
        client_msg_id: Optional[str] = None,
    ) -> AccountResponse[SendTemplateMessageResponse]:
        """接口英文名：sendTemplateMessage

        该接口用于按指定模板和字段值向用户发送服务号模板消息。

        :param touser: 接收者（用户）的 openid。
        :type touser: str
        :param template_id: 所需下发的订阅模板id。
        :type template_id: str
        :param data: 模板内容。
        :type data: JSON
        :param url: 模板跳转链接（海外账号没有跳转能力,url 和 miniprogram 同时不填，无跳转，url 和 miniprogram 同时填写，优先跳转小程序）。
        :type url: Optional[str]
        :param miniprogram: 跳转小程序时填写（url 和 miniprogram 同时不填，无跳转，page 和 miniprogram 同时填写，优先跳转小程序）。

            - appid（str，小程序appid）
            - pagepath（str，小程序跳转路径）

        :type miniprogram: Optional[JSON]
        :param client_msg_id: 防重入id。
        :type client_msg_id: Optional[str]
        :returns: SendTemplateMessageResponse 对象中的 msgid 表示消息id。仅返回操作状态时为 StatusResponse。
        :rtype: AccountResponse[SendTemplateMessageResponse]

        适用账号：服务号（仅认证）。
        需先选用模板。成功响应中的 msgid 可关联消息送达结果。
        官方页面：https://developers.weixin.qq.com/doc/service/api/notify/template/api_sendtemplatemessage.html
        官方 Markdown：https://developers.weixin.qq.com/doc/service/api/notify/template/api_sendtemplatemessage.md
        """
        return self._request(
            "POST",
            "/cgi-bin/message/template/send",
            json=SendTemplateMessageRequest(
                touser=touser,
                template_id=template_id,
                url=url,
                miniprogram=miniprogram,
                data=data,
                client_msg_id=client_msg_id,
            ).to_payload(),
            result_processor=account_response_parser(SendTemplateMessageResponse),
        )

    @validate_request
    def setindustry(self, industry_id1: str, industry_id2: str) -> StatusResponse:
        """接口英文名：setIndustry

        该接口用于设置服务号模板消息所属的行业。

        :param industry_id1: 公众号模板消息所属行业编号。
        :type industry_id1: str
        :param industry_id2: 公众号模板消息所属行业编号。
        :type industry_id2: str
        :returns: StatusResponse 对象，记录微信返回的操作状态。errcode 为非零值时，客户端抛出接口异常。
        :rtype: StatusResponse

        适用账号：服务号（仅认证）。
        官方页面：https://developers.weixin.qq.com/doc/service/api/notify/template/api_setindustry.html
        官方 Markdown：https://developers.weixin.qq.com/doc/service/api/notify/template/api_setindustry.md
        """
        return self._request(
            "POST",
            "/cgi-bin/template/api_set_industry",
            json=SetIndustryRequest(
                industry_id1=industry_id1, industry_id2=industry_id2
            ).to_payload(),
            result_processor=response_parser(StatusResponse),
        )
