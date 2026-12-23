# Generated from src/work/api/external_contact/group_welcome_template.py by tools/generate_aio_api.py.
"""企业微信客户联系入群欢迎语模板接口."""

from typing_extensions import Unpack

from ....core.models import StatusResponse
from ....core.responses import response_parser
from ..._field_names import wire_body
from ...models.external_contact.group_welcome_template import (
    AddBody,
    AddResponse,
    DelBody,
    EditBody,
    GetBody,
    GetResponse,
)
from .. import WorkAPI


class GroupWelcomeTemplateAPI(WorkAPI):
    """企业微信客户联系入群欢迎语模板接口."""

    async def add(self, **fields: Unpack[AddBody]) -> AddResponse:
        """接口英文名：add.

        该接口用于添加入群欢迎语素材。

        Args:
            **fields (Unpack[AddBody]): 按 AddBody 的 Python 字段名传参，嵌套字典使用微信协议字段名。

        Returns:
            AddResponse: 包含 template_id。

        Notes:
            https://developer.work.weixin.qq.com/document/path/92366
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/externalcontact/group_welcome_template/add",
            json=wire_body(AddBody, fields),
            result_processor=response_parser(AddResponse),
        )

    async def del_(self, **fields: Unpack[DelBody]) -> StatusResponse:
        """接口英文名：del.

        该接口用于删除入群欢迎语素材。

        Args:
            **fields (Unpack[DelBody]): 必填参数为 template_id。按 DelBody 的 Python 字段名传参，嵌套字典使用微信协议字段名。

        Returns:
            StatusResponse: 微信返回的操作状态，包含错误码和状态说明。

        Notes:
            https://developer.work.weixin.qq.com/document/path/92366
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/externalcontact/group_welcome_template/del",
            json=self._checked_body(DelBody, fields),
            result_processor=response_parser(StatusResponse),
        )

    async def edit(self, **fields: Unpack[EditBody]) -> StatusResponse:
        """接口英文名：edit.

        该接口用于编辑入群欢迎语素材。

        Args:
            **fields (Unpack[EditBody]): 必填参数为 template_id。按 EditBody 的 Python 字段名传参，嵌套字典使用微信协议字段名。

        Returns:
            StatusResponse: 微信返回的操作状态，包含错误码和状态说明。

        Notes:
            https://developer.work.weixin.qq.com/document/path/92366
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/externalcontact/group_welcome_template/edit",
            json=self._checked_body(EditBody, fields),
            result_processor=response_parser(StatusResponse),
        )

    async def get(self, **fields: Unpack[GetBody]) -> GetResponse:
        """接口英文名：get.

        该接口用于获取入群欢迎语素材。

        Args:
            **fields (Unpack[GetBody]): 必填参数为 template_id。按 GetBody 的 Python 字段名传参，嵌套字典使用微信协议字段名。

        Returns:
            GetResponse: 包含 text、image、link、mini_program 等业务字段。

        Notes:
            https://developer.work.weixin.qq.com/document/path/92366
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/externalcontact/group_welcome_template/get",
            json=self._checked_body(GetBody, fields),
            result_processor=response_parser(GetResponse),
        )
