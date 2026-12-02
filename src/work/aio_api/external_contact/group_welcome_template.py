# Generated from src/work/api/external_contact/group_welcome_template.py by tools/generate_aio_api.py.
from typing_extensions import Unpack

from wechat_sdk.core.models import StatusResponse
from wechat_sdk.core.responses import response_parser
from wechat_sdk.work._field_names import wire_body
from wechat_sdk.work.aio_api import WorkAPI
from wechat_sdk.work.models.external_contact.group_welcome_template import (
    AddBody,
    AddResponse,
    DelBody,
    EditBody,
    GetBody,
    GetResponse,
)


class GroupWelcomeTemplateAPI(WorkAPI):
    async def add(self, **fields: Unpack[AddBody]) -> AddResponse:
        """接口英文名：add

        该接口用于添加入群欢迎语素材。

        :param fields: 已声明的关键字参数使用蛇形命名，嵌套字典使用微信协议字段名。
        :type fields: Unpack[AddBody]
        :returns: AddResponse 对象，保留微信返回的业务字段。
        :rtype: AddResponse

        https://developer.work.weixin.qq.com/document/path/92366
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/externalcontact/group_welcome_template/add",
            json=wire_body(AddBody, fields),
            result_processor=response_parser(AddResponse),
        )

    async def del_(self, **fields: Unpack[DelBody]) -> StatusResponse:
        """接口英文名：del

        该接口用于删除入群欢迎语素材。

        :param fields: 已声明的关键字参数使用蛇形命名，嵌套字典使用微信协议字段名。
        :type fields: Unpack[DelBody]
        :returns: StatusResponse 对象，保留微信返回的业务字段。
        :rtype: StatusResponse

        https://developer.work.weixin.qq.com/document/path/92366
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/externalcontact/group_welcome_template/del",
            json=self._checked_body(DelBody, fields),
            result_processor=response_parser(StatusResponse),
        )

    async def edit(self, **fields: Unpack[EditBody]) -> StatusResponse:
        """接口英文名：edit

        该接口用于编辑入群欢迎语素材。

        :param fields: 已声明的关键字参数使用蛇形命名，嵌套字典使用微信协议字段名。
        :type fields: Unpack[EditBody]
        :returns: StatusResponse 对象，保留微信返回的业务字段。
        :rtype: StatusResponse

        https://developer.work.weixin.qq.com/document/path/92366
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/externalcontact/group_welcome_template/edit",
            json=self._checked_body(EditBody, fields),
            result_processor=response_parser(StatusResponse),
        )

    async def get(self, **fields: Unpack[GetBody]) -> GetResponse:
        """接口英文名：get

        该接口用于获取入群欢迎语素材。

        :param fields: 已声明的关键字参数使用蛇形命名，嵌套字典使用微信协议字段名。
        :type fields: Unpack[GetBody]
        :returns: GetResponse 对象，保留微信返回的业务字段。
        :rtype: GetResponse

        https://developer.work.weixin.qq.com/document/path/92366
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/externalcontact/group_welcome_template/get",
            json=self._checked_body(GetBody, fields),
            result_processor=response_parser(GetResponse),
        )
