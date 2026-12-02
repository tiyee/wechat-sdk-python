# Generated from src/work/api/corp_group/rule.py by tools/generate_aio_api.py.
from typing_extensions import Unpack

from wechat_sdk.core.models import StatusResponse
from wechat_sdk.core.responses import response_parser
from wechat_sdk.work.aio_api import WorkAPI
from wechat_sdk.work.models.corp_group.rule import (
    AddRuleBody,
    AddRuleResponse,
    DeleteRuleBody,
    GetRuleInfoBody,
    GetRuleInfoResponse,
    ListIdsBody,
    ListIdsResponse,
    ModifyRuleBody,
)


class RuleAPI(WorkAPI):
    async def add_rule(self, **fields: Unpack[AddRuleBody]) -> AddRuleResponse:
        """接口英文名：add_rule

        该接口用于新增对接规则。

        :param fields: 已声明的关键字参数使用蛇形命名，嵌套字典使用微信协议字段名。
        :type fields: Unpack[AddRuleBody]
        :returns: AddRuleResponse 对象，保留微信返回的业务字段。
        :rtype: AddRuleResponse

        https://developer.work.weixin.qq.com/document/path/95634
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/corpgroup/rule/add_rule",
            json=self._checked_body(AddRuleBody, fields),
            result_processor=response_parser(AddRuleResponse),
        )

    async def delete_rule(self, **fields: Unpack[DeleteRuleBody]) -> StatusResponse:
        """接口英文名：delete_rule

        该接口用于删除对接规则。

        :param fields: 已声明的关键字参数使用蛇形命名，嵌套字典使用微信协议字段名。
        :type fields: Unpack[DeleteRuleBody]
        :returns: StatusResponse 对象，保留微信返回的业务字段。
        :rtype: StatusResponse

        https://developer.work.weixin.qq.com/document/path/95632
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/corpgroup/rule/delete_rule",
            json=self._checked_body(DeleteRuleBody, fields),
            result_processor=response_parser(StatusResponse),
        )

    async def get_rule_info(
        self, **fields: Unpack[GetRuleInfoBody]
    ) -> GetRuleInfoResponse:
        """接口英文名：get_rule_info

        该接口用于获取对接规则详情。

        :param fields: 已声明的关键字参数使用蛇形命名，嵌套字典使用微信协议字段名。
        :type fields: Unpack[GetRuleInfoBody]
        :returns: GetRuleInfoResponse 对象，保留微信返回的业务字段。
        :rtype: GetRuleInfoResponse

        https://developer.work.weixin.qq.com/document/path/95633
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/corpgroup/rule/get_rule_info",
            json=self._checked_body(GetRuleInfoBody, fields),
            result_processor=response_parser(GetRuleInfoResponse),
        )

    async def list_ids(self, **fields: Unpack[ListIdsBody]) -> ListIdsResponse:
        """接口英文名：list_ids

        该接口用于获取对接规则id列表。

        :param fields: 已声明的关键字参数使用蛇形命名，嵌套字典使用微信协议字段名。
        :type fields: Unpack[ListIdsBody]
        :returns: ListIdsResponse 对象，保留微信返回的业务字段。
        :rtype: ListIdsResponse

        https://developer.work.weixin.qq.com/document/path/95631
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/corpgroup/rule/list_ids",
            json=self._checked_body(ListIdsBody, fields),
            result_processor=response_parser(ListIdsResponse),
        )

    async def modify_rule(self, **fields: Unpack[ModifyRuleBody]) -> StatusResponse:
        """接口英文名：modify_rule

        该接口用于更新对接规则。

        :param fields: 已声明的关键字参数使用蛇形命名，嵌套字典使用微信协议字段名。
        :type fields: Unpack[ModifyRuleBody]
        :returns: StatusResponse 对象，保留微信返回的业务字段。
        :rtype: StatusResponse

        https://developer.work.weixin.qq.com/document/path/95635
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/corpgroup/rule/modify_rule",
            json=self._checked_body(ModifyRuleBody, fields),
            result_processor=response_parser(StatusResponse),
        )
