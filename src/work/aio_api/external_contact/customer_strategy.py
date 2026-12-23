# Generated from src/work/api/external_contact/customer_strategy.py by tools/generate_aio_api.py.
"""企业微信客户管理策略接口."""

from typing_extensions import Unpack

from ....core.models import StatusResponse
from ....core.responses import response_parser
from ..._field_names import wire_body
from ...models.external_contact.customer_strategy import (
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
from .. import WorkAPI


class CustomerStrategyAPI(WorkAPI):
    """企业微信客户管理策略接口."""

    async def create(self, **fields: Unpack[CreateBody]) -> CreateResponse:
        """接口英文名：create.

        该接口用于创建新的规则组。

        Args:
            **fields (Unpack[CreateBody]): 必填参数为 strategy_name、admin_list。按 CreateBody 的 Python 字段名传参，嵌套字典使用微信协议字段名。

        Returns:
            CreateResponse: 包含 strategy_id。

        Notes:
            https://developer.work.weixin.qq.com/document/path/94883
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/externalcontact/customer_strategy/create",
            json=self._checked_body(CreateBody, fields),
            result_processor=response_parser(CreateResponse),
        )

    async def del_(self, **fields: Unpack[DelBody]) -> StatusResponse:
        """接口英文名：del.

        该接口用于删除规则组。

        Args:
            **fields (Unpack[DelBody]): 必填参数为 strategy_id。按 DelBody 的 Python 字段名传参，嵌套字典使用微信协议字段名。

        Returns:
            StatusResponse: 微信返回的操作状态，包含错误码和状态说明。

        Notes:
            https://developer.work.weixin.qq.com/document/path/94883
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/externalcontact/customer_strategy/del",
            json=self._checked_body(DelBody, fields),
            result_processor=response_parser(StatusResponse),
        )

    async def edit(self, **fields: Unpack[EditBody]) -> StatusResponse:
        """接口英文名：edit.

        该接口用于编辑规则组及其管理范围。

        Args:
            **fields (Unpack[EditBody]): 必填参数为 strategy_id。按 EditBody 的 Python 字段名传参，嵌套字典使用微信协议字段名。

        Returns:
            StatusResponse: 微信返回的操作状态，包含错误码和状态说明。

        Notes:
            https://developer.work.weixin.qq.com/document/path/94883
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/externalcontact/customer_strategy/edit",
            json=self._checked_body(EditBody, fields),
            result_processor=response_parser(StatusResponse),
        )

    async def get(self, **fields: Unpack[GetBody]) -> GetResponse:
        """接口英文名：get.

        该接口用于获取规则组详情。

        Args:
            **fields (Unpack[GetBody]): 必填参数为 strategy_id。按 GetBody 的 Python 字段名传参，嵌套字典使用微信协议字段名。

        Returns:
            GetResponse: 包含 strategy。

        Notes:
            https://developer.work.weixin.qq.com/document/path/94883
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/externalcontact/customer_strategy/get",
            json=self._checked_body(GetBody, fields),
            result_processor=response_parser(GetResponse),
        )

    async def get_range(self, **fields: Unpack[GetRangeBody]) -> GetRangeResponse:
        """接口英文名：get_range.

        该接口用于获取规则组管理范围。

        Args:
            **fields (Unpack[GetRangeBody]): 必填参数为 strategy_id。按 GetRangeBody 的 Python 字段名传参，嵌套字典使用微信协议字段名。

        Returns:
            GetRangeResponse: 包含 range、next_cursor。

        Notes:
            https://developer.work.weixin.qq.com/document/path/94883
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/externalcontact/customer_strategy/get_range",
            json=self._checked_body(GetRangeBody, fields),
            result_processor=response_parser(GetRangeResponse),
        )

    async def list(self, **fields: Unpack[ListBody]) -> ListResponse:
        """接口英文名：list.

        该接口用于获取规则组列表。

        Args:
            **fields (Unpack[ListBody]): 按 ListBody 的 Python 字段名传参，嵌套字典使用微信协议字段名。

        Returns:
            ListResponse: 包含 strategy、next_cursor。

        Notes:
            https://developer.work.weixin.qq.com/document/path/94883
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/externalcontact/customer_strategy/list",
            json=wire_body(ListBody, fields),
            result_processor=response_parser(ListResponse),
        )
