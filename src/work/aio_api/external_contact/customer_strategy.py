# Generated from src/work/api/external_contact/customer_strategy.py by tools/generate_aio_api.py.
from typing_extensions import Unpack

from wechat_sdk.core.models import StatusResponse
from wechat_sdk.core.responses import response_parser
from wechat_sdk.work._field_names import wire_body
from wechat_sdk.work.aio_api import WorkAPI
from wechat_sdk.work.models.external_contact.customer_strategy import (
    CreateBody,
    CreateResponse,
    DelBody,
    EditBody,
    GetBody,
    GetRangeBody,
    GetRangeResponse,
    GetResponse,
    ListBody,
    ListResponse,
)


class CustomerStrategyAPI(WorkAPI):
    async def create(self, **fields: Unpack[CreateBody]) -> CreateResponse:
        """接口英文名：create

        该接口用于创建新的规则组。

        :param fields: 已声明的关键字参数使用蛇形命名，嵌套字典使用微信协议字段名。
        :type fields: Unpack[CreateBody]
        :returns: CreateResponse 对象，保留微信返回的业务字段。
        :rtype: CreateResponse

        https://developer.work.weixin.qq.com/document/path/94883
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/externalcontact/customer_strategy/create",
            json=self._checked_body(CreateBody, fields),
            result_processor=response_parser(CreateResponse),
        )

    async def del_(self, **fields: Unpack[DelBody]) -> StatusResponse:
        """接口英文名：del

        该接口用于删除规则组。

        :param fields: 已声明的关键字参数使用蛇形命名，嵌套字典使用微信协议字段名。
        :type fields: Unpack[DelBody]
        :returns: StatusResponse 对象，保留微信返回的业务字段。
        :rtype: StatusResponse

        https://developer.work.weixin.qq.com/document/path/94883
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/externalcontact/customer_strategy/del",
            json=self._checked_body(DelBody, fields),
            result_processor=response_parser(StatusResponse),
        )

    async def edit(self, **fields: Unpack[EditBody]) -> StatusResponse:
        """接口英文名：edit

        该接口用于编辑规则组及其管理范围。

        :param fields: 已声明的关键字参数使用蛇形命名，嵌套字典使用微信协议字段名。
        :type fields: Unpack[EditBody]
        :returns: StatusResponse 对象，保留微信返回的业务字段。
        :rtype: StatusResponse

        https://developer.work.weixin.qq.com/document/path/94883
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/externalcontact/customer_strategy/edit",
            json=self._checked_body(EditBody, fields),
            result_processor=response_parser(StatusResponse),
        )

    async def get(self, **fields: Unpack[GetBody]) -> GetResponse:
        """接口英文名：get

        该接口用于获取规则组详情。

        :param fields: 已声明的关键字参数使用蛇形命名，嵌套字典使用微信协议字段名。
        :type fields: Unpack[GetBody]
        :returns: GetResponse 对象，保留微信返回的业务字段。
        :rtype: GetResponse

        https://developer.work.weixin.qq.com/document/path/94883
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/externalcontact/customer_strategy/get",
            json=self._checked_body(GetBody, fields),
            result_processor=response_parser(GetResponse),
        )

    async def get_range(self, **fields: Unpack[GetRangeBody]) -> GetRangeResponse:
        """接口英文名：get_range

        该接口用于获取规则组管理范围。

        :param fields: 已声明的关键字参数使用蛇形命名，嵌套字典使用微信协议字段名。
        :type fields: Unpack[GetRangeBody]
        :returns: GetRangeResponse 对象，保留微信返回的业务字段。
        :rtype: GetRangeResponse

        https://developer.work.weixin.qq.com/document/path/94883
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/externalcontact/customer_strategy/get_range",
            json=self._checked_body(GetRangeBody, fields),
            result_processor=response_parser(GetRangeResponse),
        )

    async def list(self, **fields: Unpack[ListBody]) -> ListResponse:
        """接口英文名：list

        该接口用于获取规则组列表。

        :param fields: 已声明的关键字参数使用蛇形命名，嵌套字典使用微信协议字段名。
        :type fields: Unpack[ListBody]
        :returns: ListResponse 对象，保留微信返回的业务字段。
        :rtype: ListResponse

        https://developer.work.weixin.qq.com/document/path/94883
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/externalcontact/customer_strategy/list",
            json=wire_body(ListBody, fields),
            result_processor=response_parser(ListResponse),
        )
