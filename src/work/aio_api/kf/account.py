# Generated from src/work/api/kf/account.py by tools/generate_aio_api.py.
"""企业微信客服账号接口."""

from typing_extensions import Unpack

from ....core.models import StatusResponse
from ....core.responses import response_parser
from ..._field_names import wire_body
from ...models.kf.account import (
    AddBody,
    AddResponse,
    DelBody,
    ListBody,
    ListResponse,
    UpdateBody,
)
from .. import WorkAPI


class AccountAPI(WorkAPI):
    """企业微信客服账号接口."""

    async def add(self, **fields: Unpack[AddBody]) -> AddResponse:
        """接口英文名：add.

        该接口用于添加客服账号。

        Args:
            **fields (Unpack[AddBody]): 必填参数为 name、media_id。按 AddBody 的 Python 字段名传参，嵌套字典使用微信协议字段名。

        Returns:
            AddResponse: 包含 open_kf_id。

        Notes:
            https://developer.work.weixin.qq.com/document/path/94662
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/kf/account/add",
            json=self._checked_body(AddBody, fields),
            result_processor=response_parser(AddResponse),
        )

    async def del_(self, **fields: Unpack[DelBody]) -> StatusResponse:
        """接口英文名：del.

        该接口用于删除客服账号。

        Args:
            **fields (Unpack[DelBody]): 必填参数为 open_kf_id。按 DelBody 的 Python 字段名传参，嵌套字典使用微信协议字段名。

        Returns:
            StatusResponse: 微信返回的操作状态，包含错误码和状态说明。

        Notes:
            https://developer.work.weixin.qq.com/document/path/94663
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/kf/account/del",
            json=self._checked_body(DelBody, fields),
            result_processor=response_parser(StatusResponse),
        )

    async def list(self, **fields: Unpack[ListBody]) -> ListResponse:
        """接口英文名：list.

        该接口用于获取客服账号列表。

        Args:
            **fields (Unpack[ListBody]): 按 ListBody 的 Python 字段名传参，嵌套字典使用微信协议字段名。

        Returns:
            ListResponse: 包含 account_list。

        Notes:
            https://developer.work.weixin.qq.com/document/path/94661
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/kf/account/list",
            json=wire_body(ListBody, fields),
            result_processor=response_parser(ListResponse),
        )

    async def update(self, **fields: Unpack[UpdateBody]) -> StatusResponse:
        """接口英文名：update.

        该接口用于修改客服账号。

        Args:
            **fields (Unpack[UpdateBody]): 必填参数为 open_kf_id。按 UpdateBody 的 Python 字段名传参，嵌套字典使用微信协议字段名。

        Returns:
            StatusResponse: 微信返回的操作状态，包含错误码和状态说明。

        Notes:
            https://developer.work.weixin.qq.com/document/path/94664
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/kf/account/update",
            json=self._checked_body(UpdateBody, fields),
            result_processor=response_parser(StatusResponse),
        )
