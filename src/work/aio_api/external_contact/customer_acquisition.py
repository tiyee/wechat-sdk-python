# Generated from src/work/api/external_contact/customer_acquisition.py by tools/generate_aio_api.py.
from typing_extensions import Unpack

from wechat_sdk.core.models import JSONValue, StatusResponse
from wechat_sdk.core.responses import response_parser
from wechat_sdk.work._field_names import wire_body
from wechat_sdk.work.aio_api import WorkAPI
from wechat_sdk.work.models.external_contact.customer_acquisition import (
    CreateLinkBody,
    CreateLinkResponse,
    CreateOnceKeyBody,
    CreateOnceKeyResponse,
    CustomerBody,
    CustomerResponse,
    DeleteLinkBody,
    GetBody,
    GetChatInfoBody,
    GetChatInfoResponse,
    GetCompAuthInfoResponse,
    GetResponse,
    ListLinkBody,
    ListLinkResponse,
    StatisticBody,
    StatisticResponse,
    UpdateLinkBody,
)


class CustomerAcquisitionAPI(WorkAPI):
    async def create_link(self, **fields: Unpack[CreateLinkBody]) -> CreateLinkResponse:
        """接口英文名：create_link

        该接口用于创建获客链接。

        :param fields: 已声明的关键字参数使用蛇形命名，嵌套字典使用微信协议字段名。
        :type fields: Unpack[CreateLinkBody]
        :returns: CreateLinkResponse 对象，保留微信返回的业务字段。
        :rtype: CreateLinkResponse

        https://developer.work.weixin.qq.com/document/path/97297
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/externalcontact/customer_acquisition/create_link",
            json=self._checked_body(CreateLinkBody, fields),
            result_processor=response_parser(CreateLinkResponse),
        )

    async def create_once_key(
        self, **fields: Unpack[CreateOnceKeyBody]
    ) -> CreateOnceKeyResponse:
        """接口英文名：create_once_key

        该接口用于生成代支付key。

        :param fields: 已声明的关键字参数使用蛇形命名，嵌套字典使用微信协议字段名。
        :type fields: Unpack[CreateOnceKeyBody]
        :returns: CreateOnceKeyResponse 对象，保留微信返回的业务字段。
        :rtype: CreateOnceKeyResponse

        https://developer.work.weixin.qq.com/document/path/99603
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/externalcontact/customer_acquisition/create_once_key",
            json=self._checked_body(CreateOnceKeyBody, fields),
            result_processor=response_parser(CreateOnceKeyResponse),
        )

    async def customer(self, **fields: Unpack[CustomerBody]) -> CustomerResponse:
        """接口英文名：customer

        该接口用于获取由获客链接添加的客户信息。

        :param fields: 已声明的关键字参数使用蛇形命名，嵌套字典使用微信协议字段名。
        :type fields: Unpack[CustomerBody]
        :returns: CustomerResponse 对象，保留微信返回的业务字段。
        :rtype: CustomerResponse

        https://developer.work.weixin.qq.com/document/path/97298
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/externalcontact/customer_acquisition/customer",
            json=self._checked_body(CustomerBody, fields),
            result_processor=response_parser(CustomerResponse),
        )

    async def delete_link(self, **fields: Unpack[DeleteLinkBody]) -> StatusResponse:
        """接口英文名：delete_link

        该接口用于删除获客链接。

        :param fields: 已声明的关键字参数使用蛇形命名，嵌套字典使用微信协议字段名。
        :type fields: Unpack[DeleteLinkBody]
        :returns: StatusResponse 对象，保留微信返回的业务字段。
        :rtype: StatusResponse

        https://developer.work.weixin.qq.com/document/path/97297
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/externalcontact/customer_acquisition/delete_link",
            json=self._checked_body(DeleteLinkBody, fields),
            result_processor=response_parser(StatusResponse),
        )

    async def get(self, **fields: Unpack[GetBody]) -> GetResponse:
        """接口英文名：get

        该接口用于获取获客链接详情。

        :param fields: 已声明的关键字参数使用蛇形命名，嵌套字典使用微信协议字段名。
        :type fields: Unpack[GetBody]
        :returns: GetResponse 对象，保留微信返回的业务字段。
        :rtype: GetResponse

        https://developer.work.weixin.qq.com/document/path/97297
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/externalcontact/customer_acquisition/get",
            json=self._checked_body(GetBody, fields),
            result_processor=response_parser(GetResponse),
        )

    async def get_chat_info(
        self, **fields: Unpack[GetChatInfoBody]
    ) -> GetChatInfoResponse:
        """接口英文名：get_chat_info

        该接口用于获取成员多次收消息详情。

        :param fields: 已声明的关键字参数使用蛇形命名，嵌套字典使用微信协议字段名。
        :type fields: Unpack[GetChatInfoBody]
        :returns: GetChatInfoResponse 对象，保留微信返回的业务字段。
        :rtype: GetChatInfoResponse

        https://developer.work.weixin.qq.com/document/path/100130
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/externalcontact/customer_acquisition/get_chat_info",
            json=self._checked_body(GetChatInfoBody, fields),
            result_processor=response_parser(GetChatInfoResponse),
        )

    async def get_comp_auth_info(self, **fields: JSONValue) -> GetCompAuthInfoResponse:
        """接口英文名：get_comp_auth_info

        该接口用于获取组件授权信息。

        :param fields: 按微信字段名传入 JSON 请求体，嵌套对象使用字典。
        :type fields: JSONValue
        :returns: GetCompAuthInfoResponse 对象，保留微信返回的业务字段。
        :rtype: GetCompAuthInfoResponse

        https://developer.work.weixin.qq.com/document/path/99610
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/externalcontact/customer_acquisition/get_comp_auth_info",
            json=fields,
            result_processor=response_parser(GetCompAuthInfoResponse),
        )

    async def list_link(self, **fields: Unpack[ListLinkBody]) -> ListLinkResponse:
        """接口英文名：list_link

        该接口用于获取获客链接列表。

        :param fields: 已声明的关键字参数使用蛇形命名，嵌套字典使用微信协议字段名。
        :type fields: Unpack[ListLinkBody]
        :returns: ListLinkResponse 对象，保留微信返回的业务字段。
        :rtype: ListLinkResponse

        https://developer.work.weixin.qq.com/document/path/97297
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/externalcontact/customer_acquisition/list_link",
            json=wire_body(ListLinkBody, fields),
            result_processor=response_parser(ListLinkResponse),
        )

    async def statistic(self, **fields: Unpack[StatisticBody]) -> StatisticResponse:
        """接口英文名：statistic

        该接口用于查询链接使用详情。

        :param fields: 已声明的关键字参数使用蛇形命名，嵌套字典使用微信协议字段名。
        :type fields: Unpack[StatisticBody]
        :returns: StatisticResponse 对象，保留微信返回的业务字段。
        :rtype: StatisticResponse

        https://developer.work.weixin.qq.com/document/path/97375
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/externalcontact/customer_acquisition/statistic",
            json=self._checked_body(StatisticBody, fields),
            result_processor=response_parser(StatisticResponse),
        )

    async def update_link(self, **fields: Unpack[UpdateLinkBody]) -> StatusResponse:
        """接口英文名：update_link

        该接口用于编辑获客链接。

        :param fields: 已声明的关键字参数使用蛇形命名，嵌套字典使用微信协议字段名。
        :type fields: Unpack[UpdateLinkBody]
        :returns: StatusResponse 对象，保留微信返回的业务字段。
        :rtype: StatusResponse

        https://developer.work.weixin.qq.com/document/path/97297
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/externalcontact/customer_acquisition/update_link",
            json=self._checked_body(UpdateLinkBody, fields),
            result_processor=response_parser(StatusResponse),
        )
