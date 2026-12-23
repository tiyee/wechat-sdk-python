# Generated from src/work/api/we_doc/smart_sheet/content_priv.py by tools/generate_aio_api.py.
"""企业微信智能表格内容权限接口."""

from typing_extensions import Unpack

from .....core.models import StatusResponse
from .....core.responses import response_parser
from ....models.we_doc.smart_sheet.content_priv import (
    CreateRuleBody,
    CreateRuleResponse,
    DeleteRuleBody,
    GetSheetPrivBody,
    GetSheetPrivResponse,
    ModRuleMemberBody,
    UpdateSheetPrivBody,
)
from ... import WorkAPI


class ContentPrivAPI(WorkAPI):
    """企业微信智能表格内容权限接口."""

    async def create_rule(self, **fields: Unpack[CreateRuleBody]) -> CreateRuleResponse:
        """接口英文名：create_rule.

        该接口用于新增智能表格指定成员额外权限。

        Args:
            **fields (Unpack[CreateRuleBody]): 必填参数为 doc_id、name。按 CreateRuleBody 的 Python 字段名传参，嵌套字典使用微信协议字段名。

        Returns:
            CreateRuleResponse: 包含 rule_id。

        Notes:
            https://developer.work.weixin.qq.com/document/path/99935
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/wedoc/smartsheet/content_priv/create_rule",
            json=self._checked_body(CreateRuleBody, fields),
            result_processor=response_parser(CreateRuleResponse),
        )

    async def delete_rule(self, **fields: Unpack[DeleteRuleBody]) -> StatusResponse:
        """接口英文名：delete_rule.

        该接口用于删除智能表格指定成员额外权限。

        Args:
            **fields (Unpack[DeleteRuleBody]): 必填参数为 doc_id、rule_id_list。按 DeleteRuleBody 的 Python 字段名传参，嵌套字典使用微信协议字段名。

        Returns:
            StatusResponse: 微信返回的操作状态，包含错误码和状态说明。

        Notes:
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
        """接口英文名：get_sheet_priv.

        该接口用于查询智能表格子表权限。

        Args:
            **fields (Unpack[GetSheetPrivBody]): 必填参数为 doc_id、type。按 GetSheetPrivBody 的 Python 字段名传参，嵌套字典使用微信协议字段名。

        Returns:
            GetSheetPrivResponse: 包含 rule_list。

        Notes:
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
        """接口英文名：mod_rule_member.

        该接口用于更新智能表格指定成员额外权限。

        Args:
            **fields (Unpack[ModRuleMemberBody]): 必填参数为 doc_id、rule_id。按 ModRuleMemberBody 的 Python 字段名传参，嵌套字典使用微信协议字段名。

        Returns:
            StatusResponse: 微信返回的操作状态，包含错误码和状态说明。

        Notes:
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
        """接口英文名：update_sheet_priv.

        该接口用于更新智能表格子表权限。

        Args:
            **fields (Unpack[UpdateSheetPrivBody]): 必填参数为 doc_id、type。按 UpdateSheetPrivBody 的 Python 字段名传参，嵌套字典使用微信协议字段名。

        Returns:
            StatusResponse: 微信返回的操作状态，包含错误码和状态说明。

        Notes:
            https://developer.work.weixin.qq.com/document/path/99935
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/wedoc/smartsheet/content_priv/update_sheet_priv",
            json=self._checked_body(UpdateSheetPrivBody, fields),
            result_processor=response_parser(StatusResponse),
        )
