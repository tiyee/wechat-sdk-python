# Generated from src/work/api/contact_rule.py by tools/generate_aio_api.py.
from typing_extensions import Unpack

from wechat_sdk.core.models import JSONValue, StatusResponse
from wechat_sdk.core.responses import response_parser
from wechat_sdk.work.aio_api import WorkAPI
from wechat_sdk.work.models.contact_rule import (
    CreateBody,
    CreateResponse,
    DeleteBody,
    ListResponse,
    UpdateBody,
    UpdateResponse,
)


class ContactRuleAPI(WorkAPI):
    async def create(self, **fields: Unpack[CreateBody]) -> CreateResponse:
        """接口英文名：create

        该接口用于创建规则。

        :param fields: 已声明的关键字参数使用蛇形命名，嵌套字典使用微信协议字段名。
        :type fields: Unpack[CreateBody]
        :returns: CreateResponse 对象，保留微信返回的业务字段。
        :rtype: CreateResponse

        https://developer.work.weixin.qq.com/document/path/101536
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/contactrule/create",
            json=self._checked_body(CreateBody, fields),
            result_processor=response_parser(CreateResponse),
        )

    async def delete(self, **fields: Unpack[DeleteBody]) -> StatusResponse:
        """接口英文名：delete

        该接口用于删除规则。

        :param fields: 已声明的关键字参数使用蛇形命名，嵌套字典使用微信协议字段名。
        :type fields: Unpack[DeleteBody]
        :returns: StatusResponse 对象，保留微信返回的业务字段。
        :rtype: StatusResponse

        https://developer.work.weixin.qq.com/document/path/101540
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/contactrule/delete",
            json=self._checked_body(DeleteBody, fields),
            result_processor=response_parser(StatusResponse),
        )

    async def list(self, **fields: JSONValue) -> ListResponse:
        """接口英文名：list

        该接口用于读取规则列表。

        :param fields: 按微信字段名传入 JSON 请求体，嵌套对象使用字典。
        :type fields: JSONValue
        :returns: ListResponse 对象，保留微信返回的业务字段。
        :rtype: ListResponse

        https://developer.work.weixin.qq.com/document/path/101537
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/contactrule/list",
            json=fields,
            result_processor=response_parser(ListResponse),
        )

    async def update(self, **fields: Unpack[UpdateBody]) -> UpdateResponse:
        """接口英文名：update

        该接口用于修改规则。

        :param fields: 已声明的关键字参数使用蛇形命名，嵌套字典使用微信协议字段名。
        :type fields: Unpack[UpdateBody]
        :returns: UpdateResponse 对象，保留微信返回的业务字段。
        :rtype: UpdateResponse

        https://developer.work.weixin.qq.com/document/path/101539
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/contactrule/update",
            json=self._checked_body(UpdateBody, fields),
            result_processor=response_parser(UpdateResponse),
        )


ContactruleAPI = ContactRuleAPI
