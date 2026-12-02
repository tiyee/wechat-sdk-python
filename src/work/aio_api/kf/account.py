# Generated from src/work/api/kf/account.py by tools/generate_aio_api.py.
from typing_extensions import Unpack

from wechat_sdk.core.models import StatusResponse
from wechat_sdk.core.responses import response_parser
from wechat_sdk.work._field_names import wire_body
from wechat_sdk.work.aio_api import WorkAPI
from wechat_sdk.work.models.kf.account import (
    AddBody,
    AddResponse,
    DelBody,
    ListBody,
    ListResponse,
    UpdateBody,
)


class AccountAPI(WorkAPI):
    async def add(self, **fields: Unpack[AddBody]) -> AddResponse:
        """接口英文名：add

        该接口用于添加客服账号。

        :param fields: 已声明的关键字参数使用蛇形命名，嵌套字典使用微信协议字段名。
        :type fields: Unpack[AddBody]
        :returns: AddResponse 对象，保留微信返回的业务字段。
        :rtype: AddResponse

        https://developer.work.weixin.qq.com/document/path/94662
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/kf/account/add",
            json=self._checked_body(AddBody, fields),
            result_processor=response_parser(AddResponse),
        )

    async def del_(self, **fields: Unpack[DelBody]) -> StatusResponse:
        """接口英文名：del

        该接口用于删除客服账号。

        :param fields: 已声明的关键字参数使用蛇形命名，嵌套字典使用微信协议字段名。
        :type fields: Unpack[DelBody]
        :returns: StatusResponse 对象，保留微信返回的业务字段。
        :rtype: StatusResponse

        https://developer.work.weixin.qq.com/document/path/94663
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/kf/account/del",
            json=self._checked_body(DelBody, fields),
            result_processor=response_parser(StatusResponse),
        )

    async def list(self, **fields: Unpack[ListBody]) -> ListResponse:
        """接口英文名：list

        该接口用于获取客服账号列表。

        :param fields: 已声明的关键字参数使用蛇形命名，嵌套字典使用微信协议字段名。
        :type fields: Unpack[ListBody]
        :returns: ListResponse 对象，保留微信返回的业务字段。
        :rtype: ListResponse

        https://developer.work.weixin.qq.com/document/path/94661
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/kf/account/list",
            json=wire_body(ListBody, fields),
            result_processor=response_parser(ListResponse),
        )

    async def update(self, **fields: Unpack[UpdateBody]) -> StatusResponse:
        """接口英文名：update

        该接口用于修改客服账号。

        :param fields: 已声明的关键字参数使用蛇形命名，嵌套字典使用微信协议字段名。
        :type fields: Unpack[UpdateBody]
        :returns: StatusResponse 对象，保留微信返回的业务字段。
        :rtype: StatusResponse

        https://developer.work.weixin.qq.com/document/path/94664
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/kf/account/update",
            json=self._checked_body(UpdateBody, fields),
            result_processor=response_parser(StatusResponse),
        )
