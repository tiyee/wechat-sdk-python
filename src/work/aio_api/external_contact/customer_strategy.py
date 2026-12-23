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
            **fields (Unpack[CreateBody]): CreateBody 定义的关键字参数。除必填项和注明条件的字段外均可省略。
                strategy_name: 必填。规则组名称。
                admin_list: 必填。规则组管理员userid列表。
                parent_id: 父规则组id， 如果当前规则组没父规则组，则为0。
                privilege: 权限配置，如果为空则不对权限做编辑，如果有则覆盖旧的权限配置。
                    可传 view_customer_list、view_customer_data、view_room_list 等。
                range: 业务规则适用的成员或部门范围。每项可传 type、userid、partyid。

        Returns:
            CreateResponse: 包含 strategy_id。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。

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
            **fields (Unpack[DelBody]): DelBody 定义的关键字参数。
                strategy_id: 必填。规则组id。

        Returns:
            StatusResponse: 微信返回的操作状态，包含错误码和状态说明。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。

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
            **fields (Unpack[EditBody]): EditBody 定义的关键字参数。除必填项和注明条件的字段外均可省略。
                strategy_id: 必填。规则组id。
                strategy_name: 规则组名称。
                admin_list: 规则组管理员userid列表。
                privilege: 权限配置，如果为空则不对权限做编辑，如果有则覆盖旧的权限配置。
                    可传 view_customer_list、view_customer_data、view_room_list 等。
                range_add: 新纳入规则的对象。每项可传 type、userid、partyid。
                range_del: 从规则范围中移除的对象。每项可传 type、userid、partyid。

        Returns:
            StatusResponse: 微信返回的操作状态，包含错误码和状态说明。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。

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
            **fields (Unpack[GetBody]): GetBody 定义的关键字参数。
                strategy_id: 必填。规则组id。

        Returns:
            GetResponse: 包含 strategy。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。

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
            **fields (Unpack[GetRangeBody]): GetRangeBody 定义的关键字参数。除必填项和注明条件的字段外均可省略。
                strategy_id: 必填。规则组id。
                cursor: 分页查询游标，首次调用可不填。
                limit: 分页大小,默认为1000，最大不超过1000。

        Returns:
            GetRangeResponse: 包含 range、next_cursor。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。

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
            **fields (Unpack[ListBody]): ListBody 定义的关键字参数。除必填项和注明条件的字段外均可省略。
                cursor: 分页查询游标，首次调用可不填。
                limit: 分页大小,默认为1000，最大不超过1000。

        Returns:
            ListResponse: 包含 strategy、next_cursor。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。

        Notes:
            https://developer.work.weixin.qq.com/document/path/94883
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/externalcontact/customer_strategy/list",
            json=wire_body(ListBody, fields),
            result_processor=response_parser(ListResponse),
        )
