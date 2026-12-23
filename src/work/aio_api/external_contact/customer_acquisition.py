# Generated from src/work/api/external_contact/customer_acquisition.py by tools/generate_aio_api.py.
"""企业微信客户联系获客助手接口."""

from typing_extensions import Unpack

from ....core.models import JSONValue, StatusResponse, validate_json_object
from ....core.responses import response_parser
from ..._field_names import wire_body
from ...models.external_contact.customer_acquisition import (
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
from .. import WorkAPI


class CustomerAcquisitionAPI(WorkAPI):
    """企业微信客户联系获客助手接口."""

    async def create_link(self, **fields: Unpack[CreateLinkBody]) -> CreateLinkResponse:
        """接口英文名：create_link.

        该接口用于创建获客链接。

        Args:
            **fields (Unpack[CreateLinkBody]): 必填参数为 link_name。按 CreateLinkBody 的 Python 字段名传参，嵌套字典使用微信协议字段名。

        Returns:
            CreateLinkResponse: 包含 link。

        Notes:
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
        """接口英文名：create_once_key.

        该接口用于生成代支付key。

        Args:
            **fields (Unpack[CreateOnceKeyBody]): 必填参数为 link_id。按 CreateOnceKeyBody 的 Python 字段名传参，嵌套字典使用微信协议字段名。

        Returns:
            CreateOnceKeyResponse: 包含 keys。

        Notes:
            https://developer.work.weixin.qq.com/document/path/99603
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/externalcontact/customer_acquisition/create_once_key",
            json=self._checked_body(CreateOnceKeyBody, fields),
            result_processor=response_parser(CreateOnceKeyResponse),
        )

    async def customer(self, **fields: Unpack[CustomerBody]) -> CustomerResponse:
        """接口英文名：customer.

        该接口用于获取由获客链接添加的客户信息。

        Args:
            **fields (Unpack[CustomerBody]): 必填参数为 link_id。按 CustomerBody 的 Python 字段名传参，嵌套字典使用微信协议字段名。

        Returns:
            CustomerResponse: 包含 customer_list、next_cursor。

        Notes:
            https://developer.work.weixin.qq.com/document/path/97298
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/externalcontact/customer_acquisition/customer",
            json=self._checked_body(CustomerBody, fields),
            result_processor=response_parser(CustomerResponse),
        )

    async def delete_link(self, **fields: Unpack[DeleteLinkBody]) -> StatusResponse:
        """接口英文名：delete_link.

        该接口用于删除获客链接。

        Args:
            **fields (Unpack[DeleteLinkBody]): 必填参数为 link_id。按 DeleteLinkBody 的 Python 字段名传参，嵌套字典使用微信协议字段名。

        Returns:
            StatusResponse: 微信返回的操作状态，包含错误码和状态说明。

        Notes:
            https://developer.work.weixin.qq.com/document/path/97297
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/externalcontact/customer_acquisition/delete_link",
            json=self._checked_body(DeleteLinkBody, fields),
            result_processor=response_parser(StatusResponse),
        )

    async def get(self, **fields: Unpack[GetBody]) -> GetResponse:
        """接口英文名：get.

        该接口用于获取获客链接详情。

        Args:
            **fields (Unpack[GetBody]): 必填参数为 link_id。按 GetBody 的 Python 字段名传参，嵌套字典使用微信协议字段名。

        Returns:
            GetResponse: 包含 link、range、priority_option。

        Notes:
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
        """接口英文名：get_chat_info.

        该接口用于获取成员多次收消息详情。

        Args:
            **fields (Unpack[GetChatInfoBody]): 必填参数为 chat_key。按 GetChatInfoBody 的 Python 字段名传参，嵌套字典使用微信协议字段名。

        Returns:
            GetChatInfoResponse: 包含 user_id、external_user_id、chat_info。

        Notes:
            https://developer.work.weixin.qq.com/document/path/100130
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/externalcontact/customer_acquisition/get_chat_info",
            json=self._checked_body(GetChatInfoBody, fields),
            result_processor=response_parser(GetChatInfoResponse),
        )

    async def get_comp_auth_info(self, **fields: JSONValue) -> GetCompAuthInfoResponse:
        """接口英文名：get_comp_auth_info.

        该接口用于获取组件授权信息。

        Args:
            **fields (JSONValue): 按微信字段名传入 JSON 请求体，嵌套对象使用字典。

        Returns:
            GetCompAuthInfoResponse: 包含 pay_mode、price、link_auth_mode、auth_apps。

        Notes:
            https://developer.work.weixin.qq.com/document/path/99610
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/externalcontact/customer_acquisition/get_comp_auth_info",
            json=validate_json_object(fields),
            result_processor=response_parser(GetCompAuthInfoResponse),
        )

    async def list_link(self, **fields: Unpack[ListLinkBody]) -> ListLinkResponse:
        """接口英文名：list_link.

        该接口用于获取获客链接列表。

        Args:
            **fields (Unpack[ListLinkBody]): 按 ListLinkBody 的 Python 字段名传参，嵌套字典使用微信协议字段名。

        Returns:
            ListLinkResponse: 包含 link_id_list、next_cursor。

        Notes:
            https://developer.work.weixin.qq.com/document/path/97297
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/externalcontact/customer_acquisition/list_link",
            json=wire_body(ListLinkBody, fields),
            result_processor=response_parser(ListLinkResponse),
        )

    async def statistic(self, **fields: Unpack[StatisticBody]) -> StatisticResponse:
        """接口英文名：statistic.

        该接口用于查询链接使用详情。

        Args:
            **fields (Unpack[StatisticBody]): 必填参数为 link_id、start_time、end_time。按 StatisticBody 的 Python 字段名传参，嵌套字典使用微信协议字段名。

        Returns:
            StatisticResponse: 包含 click_link_customer_cnt、new_customer_cnt。

        Notes:
            https://developer.work.weixin.qq.com/document/path/97375
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/externalcontact/customer_acquisition/statistic",
            json=self._checked_body(StatisticBody, fields),
            result_processor=response_parser(StatisticResponse),
        )

    async def update_link(self, **fields: Unpack[UpdateLinkBody]) -> StatusResponse:
        """接口英文名：update_link.

        该接口用于编辑获客链接。

        Args:
            **fields (Unpack[UpdateLinkBody]): 必填参数为 link_id。按 UpdateLinkBody 的 Python 字段名传参，嵌套字典使用微信协议字段名。

        Returns:
            StatusResponse: 微信返回的操作状态，包含错误码和状态说明。

        Notes:
            https://developer.work.weixin.qq.com/document/path/97297
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/externalcontact/customer_acquisition/update_link",
            json=self._checked_body(UpdateLinkBody, fields),
            result_processor=response_parser(StatusResponse),
        )
