# Generated from src/official_account/api/notify/template.py by tools/generate_aio_api.py.
"""公众号通知模板消息接口."""

from typing import Optional

from ....core.request import JSON, renamed_keywords, validate_request
from ....core.responses import response_parser
from ...models.notify.template import (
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
from .._base import OfficialAccountAPI


class TemplateAPI(OfficialAccountAPI):
    """公众号通知模板消息接口."""

    @validate_request
    async def add_template(
        self, template_id_short: str, keyword_name_list: list[str]
    ) -> AddTemplateResponse:
        """接口英文名：addTemplate.

        该接口用于从类目或行业模板库选用模板并获取模板 ID。

        Args:
            template_id_short (str): 模板库中模板的编号，有“TM”和“OPENTMTM”等形式,对于类目模板，为纯数字ID。
            keyword_name_list (list[str]): 选用的类目模板的关键词,按顺序传入,如果为空，或者关键词不在模板库中，会返回40246错误码。

        Returns:
            AddTemplateResponse: template_id 表示模板ID。

        Notes:
            适用账号：服务号（仅认证）。
            官方页面：https://developers.weixin.qq.com/doc/service/api/notify/template/api_addtemplate.html
            官方 Markdown：https://developers.weixin.qq.com/doc/service/api/notify/template/api_addtemplate.md
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/template/api_add_template",
            json=AddTemplateRequest(
                template_id_short=template_id_short, keyword_name_list=keyword_name_list
            ).to_payload(),
            result_processor=response_parser(AddTemplateResponse),
        )

    @validate_request
    async def delete_template(self, template_id: str) -> StatusResponse:
        """接口英文名：deleteTemplate.

        该接口用于根据模板 ID 删除账号已选用的消息模板。

        Args:
            template_id (str): 公众账号下模板消息ID, 包括类目模板ID。

        Returns:
            StatusResponse: 记录微信返回的操作状态。errcode 为非零值时，客户端抛出接口异常。

        Notes:
            适用账号：服务号（仅认证）。
            官方页面：https://developers.weixin.qq.com/doc/service/api/notify/template/api_deletetemplate.html
            官方 Markdown：https://developers.weixin.qq.com/doc/service/api/notify/template/api_deletetemplate.md
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/template/del_private_template",
            json=DeleteTemplateRequest(template_id=template_id).to_payload(),
            result_processor=response_parser(StatusResponse),
        )

    @validate_request
    async def get_all_templates(self) -> GetAllTemplatesResponse:
        """接口英文名：getAllTemplates.

        该接口用于列出当前账号已选用的消息模板。

        Returns:
            GetAllTemplatesResponse: template_list 表示模版列表。

        Notes:
            适用账号：服务号（仅认证）。
            官方页面：https://developers.weixin.qq.com/doc/service/api/notify/template/api_getalltemplates.html
            官方 Markdown：https://developers.weixin.qq.com/doc/service/api/notify/template/api_getalltemplates.md
        """
        return await self._arequest(
            "GET",
            "/cgi-bin/template/get_all_private_template",
            result_processor=response_parser(GetAllTemplatesResponse),
        )

    @validate_request
    async def get_industry(self) -> GetIndustryResponse:
        """接口英文名：getIndustry.

        该接口用于查询服务号为模板消息设置的所属行业。

        Returns:
            GetIndustryResponse: 包含 primary_industry、secondary_industry。

        Notes:
            适用账号：服务号（仅认证）。
            官方页面：https://developers.weixin.qq.com/doc/service/api/notify/template/api_getindustry.html
            官方 Markdown：https://developers.weixin.qq.com/doc/service/api/notify/template/api_getindustry.md
        """
        return await self._arequest(
            "GET",
            "/cgi-bin/template/get_industry",
            result_processor=response_parser(GetIndustryResponse),
        )

    @validate_request
    async def query_block_tmpl_msg(
        self, tmpl_msg_id: str, largest_id: int, limit: int
    ) -> QueryBlockTmplMsgResponse:
        """接口英文名：queryBlockTmplMsg.

        该接口用于查询被微信拦截的模板消息记录。

        Args:
            tmpl_msg_id (str): 被拦截的模板消息id。
            largest_id (int): 上一页查询结果最大的id，用于翻页，第一次传0。
            limit (int): 单页查询的大小，最大100。

        Returns:
            QueryBlockTmplMsgResponse: msg_info 表示消息信息。

        Notes:
            适用账号：服务号（仅认证）。
            官方页面：https://developers.weixin.qq.com/doc/service/api/notify/template/api_queryblocktmplmsg.html
            官方 Markdown：https://developers.weixin.qq.com/doc/service/api/notify/template/api_queryblocktmplmsg.md
        """
        return await self._arequest(
            "POST",
            "/wxa/sec/queryblocktmplmsg",
            json=QueryBlockTmplMsgRequest(
                tmpl_msg_id=tmpl_msg_id, largest_id=largest_id, limit=limit
            ).to_payload(),
            result_processor=response_parser(QueryBlockTmplMsgResponse),
        )

    @renamed_keywords(touser="to_user", miniprogram="mini_program")
    @validate_request
    async def send_template_message(
        self,
        to_user: str,
        template_id: str,
        data: JSON,
        *,
        url: Optional[str] = None,
        mini_program: Optional[JSON] = None,
        client_msg_id: Optional[str] = None,
    ) -> SendTemplateMessageResponse:
        """接口英文名：sendTemplateMessage.

        该接口用于按指定模板和字段值向用户发送服务号模板消息。

        Args:
            to_user (str): 接收者（用户）的 openid。
            template_id (str): 所需下发的订阅模板id。
            data (JSON): 模板内容。
            url (Optional[str]): 模板跳转链接（海外账号没有跳转能力,url 和 miniprogram 同时不填，无跳转，url 和 miniprogram 同时填写，优先跳转小程序）。
            mini_program (Optional[JSON]): 跳转小程序时填写（url 和 miniprogram 同时不填，无跳转，page 和 miniprogram 同时填写，优先跳转小程序）。

                - appid（str，小程序appid）
                - pagepath（str，小程序跳转路径）
            client_msg_id (Optional[str]): 防重入id。

        Returns:
            SendTemplateMessageResponse: msg_id 表示消息id。

        Notes:
            适用账号：服务号（仅认证）。
            需先选用模板。成功响应中的 msgid 可关联消息送达结果。
            官方页面：https://developers.weixin.qq.com/doc/service/api/notify/template/api_sendtemplatemessage.html
            官方 Markdown：https://developers.weixin.qq.com/doc/service/api/notify/template/api_sendtemplatemessage.md
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/message/template/send",
            json=SendTemplateMessageRequest(
                to_user=to_user,
                template_id=template_id,
                url=url,
                mini_program=mini_program,
                data=data,
                client_msg_id=client_msg_id,
            ).to_payload(),
            result_processor=response_parser(SendTemplateMessageResponse),
        )

    @validate_request
    async def set_industry(
        self, industry_id1: str, industry_id2: str
    ) -> StatusResponse:
        """接口英文名：setIndustry.

        该接口用于设置服务号模板消息所属的行业。

        Args:
            industry_id1 (str): 公众号模板消息所属行业编号。
            industry_id2 (str): 公众号模板消息所属行业编号。

        Returns:
            StatusResponse: 记录微信返回的操作状态。errcode 为非零值时，客户端抛出接口异常。

        Notes:
            适用账号：服务号（仅认证）。
            官方页面：https://developers.weixin.qq.com/doc/service/api/notify/template/api_setindustry.html
            官方 Markdown：https://developers.weixin.qq.com/doc/service/api/notify/template/api_setindustry.md
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/template/api_set_industry",
            json=SetIndustryRequest(
                industry_id1=industry_id1, industry_id2=industry_id2
            ).to_payload(),
            result_processor=response_parser(StatusResponse),
        )
