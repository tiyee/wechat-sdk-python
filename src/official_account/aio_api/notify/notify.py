# Generated from src/official_account/api/notify/notify.py by tools/generate_aio_api.py.
"""公众号通知接口."""

from typing import Optional

from ....core.request import (
    JSON,
    parse_query,
    renamed_keywords,
    validate_request,
)
from ....core.responses import response_parser
from ...models.notify.notify import (
    AddWxaNewTemplateRequest,
    AddWxaNewTemplateResponse,
    DelWxaNewTemplateRequest,
    GetCategoryResponse,
    GetPubNewTemplateKeywordsResponse,
    GetPubNewTemplateTitlesResponse,
    GetWxaPubNewTemplateResponse,
    SendNewSubscribeMsgRequest,
    StatusResponse,
    TemplateKeywordsParams,
    TemplateTitlesParams,
)
from .._base import OfficialAccountAPI


class SubscribeNotifyAPI(OfficialAccountAPI):
    """公众号通知接口."""

    @renamed_keywords(kidList="kid_list", sceneDesc="scene_desc")
    @validate_request
    async def add_wxa_new_template(
        self, tid: str, kid_list: list[int], scene_desc: str
    ) -> AddWxaNewTemplateResponse:
        """接口英文名：addwxanewtemplate.

        该接口用于从公共模板库选取关键词，生成账号可用的订阅通知模板。

        Args:
            tid (str): 模板标题 id，可通过接口获取，也可登录小程序后台查看获取。
            kid_list (list[int]): 开发者自行组合好的模板关键词列表，关键词顺序可以自由搭配（例如 [3,5,4] 或 [4,5,3]），最多支持5个，最少2个关键词组合。
            scene_desc (str): 服务场景描述，15个字以内。

        Returns:
            AddWxaNewTemplateResponse: pri_tmpl_id 表示添加至帐号下的模板id，发送小程序订阅消息时所需。

        Notes:
            适用账号：服务号（仅认证）。
            官方页面：https://developers.weixin.qq.com/doc/service/api/notify/notify/api_addwxanewtemplate.html
            官方 Markdown：https://developers.weixin.qq.com/doc/service/api/notify/notify/api_addwxanewtemplate.md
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
        """接口英文名：delwxanewtemplate.

        该接口用于从账号的私有模板库删除指定订阅通知模板。

        Args:
            pri_tmpl_id (str): 要删除的模板id。

        Returns:
            StatusResponse: 记录微信返回的操作状态。errcode 为非零值时，客户端抛出接口异常。

        Notes:
            适用账号：服务号（仅认证）。
            官方页面：https://developers.weixin.qq.com/doc/service/api/notify/notify/api_delwxanewtemplate.html
            官方 Markdown：https://developers.weixin.qq.com/doc/service/api/notify/notify/api_delwxanewtemplate.md
        """
        return await self._arequest(
            "POST",
            "/wxaapi/newtmpl/deltemplate",
            json=DelWxaNewTemplateRequest(pri_tmpl_id=pri_tmpl_id).to_payload(),
            result_processor=response_parser(StatusResponse),
        )

    @validate_request
    async def get_category(self) -> GetCategoryResponse:
        """接口英文名：getCategory.

        该接口用于查询账号所属类目，以便查找可选用的公共订阅通知模板。

        Returns:
            GetCategoryResponse: 业务结果位于 data，其中的字段有 id、name。

        Notes:
            适用账号：服务号（仅认证）。
            官方页面：https://developers.weixin.qq.com/doc/service/api/notify/notify/api_getcategory.html
            官方 Markdown：https://developers.weixin.qq.com/doc/service/api/notify/notify/api_getcategory.md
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
        """接口英文名：getpubnewtemplatekeywords.

        该接口用于查询指定公共订阅通知模板可选用的关键词。

        Args:
            tid (str): 模板标题 id，可通过接口获取。

        Returns:
            GetPubNewTemplateKeywordsResponse: 包含 count、data。

        Notes:
            适用账号：服务号（仅认证）。
            官方页面：https://developers.weixin.qq.com/doc/service/api/notify/notify/api_getpubnewtemplatekeywords.html
            官方 Markdown：https://developers.weixin.qq.com/doc/service/api/notify/notify/api_getpubnewtemplatekeywords.md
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
        """接口英文名：getPubNewTemplatetitles.

        该接口用于按账号类目查询公共订阅通知模板列表。

        Args:
            ids (str): 类目 id，多个用逗号隔开。
            start (int): 用于分页，表示从 start 开始。
            limit (int): 用于分页，表示拉取 limit 条记录。

        Returns:
            GetPubNewTemplateTitlesResponse: 包含 count、data。

        Notes:
            适用账号：服务号（仅认证）。
            官方页面：https://developers.weixin.qq.com/doc/service/api/notify/notify/api_getpubnewtemplatetitles.html
            官方 Markdown：https://developers.weixin.qq.com/doc/service/api/notify/notify/api_getpubnewtemplatetitles.md
        """
        return await self._arequest(
            "GET",
            "/wxaapi/newtmpl/getpubtemplatetitles",
            params=parse_query(
                TemplateTitlesParams, {"ids": ids, "start": start, "limit": limit}
            ),
            result_processor=response_parser(GetPubNewTemplateTitlesResponse),
        )

    @validate_request
    async def get_wxa_pub_new_template(self) -> GetWxaPubNewTemplateResponse:
        """接口英文名：getwxapubnewtemplate.

        该接口用于查询当前账号已选用的订阅通知模板。

        Returns:
            GetWxaPubNewTemplateResponse: 业务结果位于 data，其中的字段有 pri_tmpl_id、title、content。

        Notes:
            适用账号：服务号（仅认证）。
            官方页面：https://developers.weixin.qq.com/doc/service/api/notify/notify/api_getwxapubnewtemplate.html
            官方 Markdown：https://developers.weixin.qq.com/doc/service/api/notify/notify/api_getwxapubnewtemplate.md
        """
        return await self._arequest(
            "GET",
            "/wxaapi/newtmpl/gettemplate",
            result_processor=response_parser(GetWxaPubNewTemplateResponse),
        )

    @renamed_keywords(
        touser="to_user",
        miniprogram_state="mini_program_state",
        miniprogram="mini_program",
    )
    @validate_request
    async def send_new_subscribe_msg(
        self,
        to_user: str,
        template_id: str,
        data: JSON,
        *,
        page: Optional[str] = None,
        mini_program_state: Optional[str] = None,
        lang: Optional[str] = "zh_CN",
        mini_program: Optional[JSON] = None,
        client_msg_id: Optional[str] = None,
    ) -> StatusResponse:
        """接口英文名：sendNewSubscribeMsg.

        该接口用于向已订阅的用户发送指定模板的订阅通知。

        Args:
            to_user (str): 接收者（用户）的 openid。
            template_id (str): 所需下发的订阅模板id。
            data (JSON): 按所选模板的关键词名传入对象，每个关键词包含 value 字段。例如 ``{"phrase3": {"value": "审核通过"}}``。
            page (Optional[str]): 点击模板卡片后的跳转页面，仅限本小程序内的页面。
            mini_program_state (Optional[str]): 跳转小程序类型：developer为开发版。
            lang (Optional[str]): 进入小程序查看”的语言类型，支持zh_CN(简体中文)、en_US(英文)、zh_HK(繁体中文)、zh_TW(繁体中文)，默认为zh_CN。
            mini_program (Optional[JSON]): 消息关联的小程序信息。
            client_msg_id (Optional[str]): 调用方生成的消息标识。

        Returns:
            StatusResponse: 记录微信返回的操作状态。errcode 为非零值时，客户端抛出接口异常。

        Notes:
            适用账号：服务号（仅认证）。
            官方页面：https://developers.weixin.qq.com/doc/service/api/notify/notify/api_sendnewsubscribemsg.html
            官方 Markdown：https://developers.weixin.qq.com/doc/service/api/notify/notify/api_sendnewsubscribemsg.md
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/message/subscribe/bizsend",
            json=SendNewSubscribeMsgRequest(
                to_user=to_user,
                template_id=template_id,
                data=data,
                page=page,
                mini_program_state=mini_program_state,
                lang=lang,
                mini_program=mini_program,
                client_msg_id=client_msg_id,
            ).to_payload(),
            result_processor=response_parser(StatusResponse),
        )
