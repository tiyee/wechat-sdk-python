# Generated from src/work/api/we_doc/smart_sheet/content_priv.py by tools/generate_aio_api.py.
from typing_extensions import Unpack

from wechat_sdk.core.models import StatusResponse
from wechat_sdk.core.responses import response_parser
from wechat_sdk.work.aio_api import WorkAPI
from wechat_sdk.work.models.we_doc.smart_sheet.content_priv import (
    CreateRuleBody,
    CreateRuleResponse,
    DeleteRuleBody,
    GetSheetPrivBody,
    GetSheetPrivResponse,
    ModRuleMemberBody,
    UpdateSheetPrivBody,
)


class ContentPrivAPI(WorkAPI):
    async def create_rule(self, **fields: Unpack[CreateRuleBody]) -> CreateRuleResponse:
        """接口英文名：create_rule

        该接口用于新增智能表格指定成员额外权限。

        :param fields: 已声明的关键字参数使用蛇形命名，嵌套字典使用微信协议字段名。
        :type fields: Unpack[CreateRuleBody]
        :returns: CreateRuleResponse 对象，保留微信返回的业务字段。
        :rtype: CreateRuleResponse

        https://developer.work.weixin.qq.com/document/path/99935
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/wedoc/smartsheet/content_priv/create_rule",
            json=self._checked_body(CreateRuleBody, fields),
            result_processor=response_parser(CreateRuleResponse),
        )

    async def delete_rule(self, **fields: Unpack[DeleteRuleBody]) -> StatusResponse:
        """接口英文名：delete_rule

        该接口用于删除智能表格指定成员额外权限。

        :param fields: 已声明的关键字参数使用蛇形命名，嵌套字典使用微信协议字段名。
        :type fields: Unpack[DeleteRuleBody]
        :returns: StatusResponse 对象，保留微信返回的业务字段。
        :rtype: StatusResponse

        https://developer.work.weixin.qq.com/document/path/99935
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/wedoc/smartsheet/content_priv/delete_rule",
            json=self._checked_body(DeleteRuleBody, fields),
            result_processor=response_parser(StatusResponse),
        )

    async def get_sheet_priv(
        self, **fields: Unpack[GetSheetPrivBody]
    ) -> GetSheetPrivResponse:
        """接口英文名：get_sheet_priv

        该接口用于查询智能表格子表权限。

        :param fields: 已声明的关键字参数使用蛇形命名，嵌套字典使用微信协议字段名。
        :type fields: Unpack[GetSheetPrivBody]
        :returns: GetSheetPrivResponse 对象，保留微信返回的业务字段。
        :rtype: GetSheetPrivResponse

        https://developer.work.weixin.qq.com/document/path/99935
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/wedoc/smartsheet/content_priv/get_sheet_priv",
            json=self._checked_body(GetSheetPrivBody, fields),
            result_processor=response_parser(GetSheetPrivResponse),
        )

    async def mod_rule_member(
        self, **fields: Unpack[ModRuleMemberBody]
    ) -> StatusResponse:
        """接口英文名：mod_rule_member

        该接口用于更新智能表格指定成员额外权限。

        :param fields: 已声明的关键字参数使用蛇形命名，嵌套字典使用微信协议字段名。
        :type fields: Unpack[ModRuleMemberBody]
        :returns: StatusResponse 对象，保留微信返回的业务字段。
        :rtype: StatusResponse

        https://developer.work.weixin.qq.com/document/path/99935
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/wedoc/smartsheet/content_priv/mod_rule_member",
            json=self._checked_body(ModRuleMemberBody, fields),
            result_processor=response_parser(StatusResponse),
        )

    async def update_sheet_priv(
        self, **fields: Unpack[UpdateSheetPrivBody]
    ) -> StatusResponse:
        """接口英文名：update_sheet_priv

        该接口用于更新智能表格子表权限。

        :param fields: 已声明的关键字参数使用蛇形命名，嵌套字典使用微信协议字段名。
        :type fields: Unpack[UpdateSheetPrivBody]
        :returns: StatusResponse 对象，保留微信返回的业务字段。
        :rtype: StatusResponse

        https://developer.work.weixin.qq.com/document/path/99935
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/wedoc/smartsheet/content_priv/update_sheet_priv",
            json=self._checked_body(UpdateSheetPrivBody, fields),
            result_processor=response_parser(StatusResponse),
        )
