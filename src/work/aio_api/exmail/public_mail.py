# Generated from src/work/api/exmail/public_mail.py by tools/generate_aio_api.py.
from typing import Optional

from typing_extensions import Unpack

from ....core.models import StatusResponse
from ....core.responses import response_parser
from ...models.exmail.public_mail import (
    CreateBody,
    CreateResponse,
    DeleteAuthCodeBody,
    DeleteBody,
    GetAuthCodeListBody,
    GetAuthCodeListResponse,
    GetBody,
    GetResponse,
    SearchResponse,
    UpdateBody,
    UpdateResponse,
)
from ...models.query import MailSearchParams
from .. import WorkAPI


class PublicMailAPI(WorkAPI):
    async def create(self, **fields: Unpack[CreateBody]) -> CreateResponse:
        """接口英文名：create

        该接口用于创建公共邮箱。

        :param fields: 已声明的关键字参数使用蛇形命名，嵌套字典使用微信协议字段名。
        :type fields: Unpack[CreateBody]
        :returns: CreateResponse 对象，保留微信返回的业务字段。
        :rtype: CreateResponse

        https://developer.work.weixin.qq.com/document/path/95511
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/exmail/publicmail/create",
            json=self._checked_body(CreateBody, fields),
            result_processor=response_parser(CreateResponse),
        )

    async def delete(self, **fields: Unpack[DeleteBody]) -> StatusResponse:
        """接口英文名：delete

        该接口用于删除公共邮箱。

        :param fields: 已声明的关键字参数使用蛇形命名，嵌套字典使用微信协议字段名。
        :type fields: Unpack[DeleteBody]
        :returns: StatusResponse 对象，保留微信返回的业务字段。
        :rtype: StatusResponse

        https://developer.work.weixin.qq.com/document/path/98001
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/exmail/publicmail/delete",
            json=self._checked_body(DeleteBody, fields),
            result_processor=response_parser(StatusResponse),
        )

    async def delete_auth_code(
        self, **fields: Unpack[DeleteAuthCodeBody]
    ) -> StatusResponse:
        """接口英文名：delete_auth_code

        该接口用于删除客户端专用密码。

        :param fields: 已声明的关键字参数使用蛇形命名，嵌套字典使用微信协议字段名。
        :type fields: Unpack[DeleteAuthCodeBody]
        :returns: StatusResponse 对象，保留微信返回的业务字段。
        :rtype: StatusResponse

        https://developer.work.weixin.qq.com/document/path/100184
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/exmail/publicmail/delete_auth_code",
            json=self._checked_body(DeleteAuthCodeBody, fields),
            result_processor=response_parser(StatusResponse),
        )

    async def get(self, **fields: Unpack[GetBody]) -> GetResponse:
        """接口英文名：get

        该接口用于获取公共邮箱详情。

        :param fields: 已声明的关键字参数使用蛇形命名，嵌套字典使用微信协议字段名。
        :type fields: Unpack[GetBody]
        :returns: GetResponse 对象，保留微信返回的业务字段。
        :rtype: GetResponse

        https://developer.work.weixin.qq.com/document/path/98002
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/exmail/publicmail/get",
            json=self._checked_body(GetBody, fields),
            result_processor=response_parser(GetResponse),
        )

    async def get_auth_code_list(
        self, **fields: Unpack[GetAuthCodeListBody]
    ) -> GetAuthCodeListResponse:
        """接口英文名：get_auth_code_list

        该接口用于获取客户端专用密码列表。

        :param fields: 已声明的关键字参数使用蛇形命名，嵌套字典使用微信协议字段名。
        :type fields: Unpack[GetAuthCodeListBody]
        :returns: GetAuthCodeListResponse 对象，保留微信返回的业务字段。
        :rtype: GetAuthCodeListResponse

        https://developer.work.weixin.qq.com/document/path/100183
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/exmail/publicmail/get_auth_code_list",
            json=self._checked_body(GetAuthCodeListBody, fields),
            result_processor=response_parser(GetAuthCodeListResponse),
        )

    async def search(
        self, *, fuzzy: int, email: Optional[str] = None
    ) -> SearchResponse:
        """接口英文名：search

        该接口用于模糊搜索公共邮箱。

        :param fuzzy: 搜索模式，1 表示模糊搜索，0 表示获取全部。
        :type fuzzy: int
        :param email: 用于匹配公共邮箱的邮件地址。
        :type email: Optional[str]
        :returns: SearchResponse 对象，保留微信返回的业务字段。
        :rtype: SearchResponse

        https://developer.work.weixin.qq.com/document/path/98003
        """
        return await self._arequest(
            "GET",
            "/cgi-bin/exmail/publicmail/search",
            params=MailSearchParams(fuzzy=fuzzy, email=email).to_payload(),
            result_processor=response_parser(SearchResponse),
        )

    async def update(self, **fields: Unpack[UpdateBody]) -> UpdateResponse:
        """接口英文名：update

        该接口用于更新公共邮箱。

        :param fields: 已声明的关键字参数使用蛇形命名，嵌套字典使用微信协议字段名。
        :type fields: Unpack[UpdateBody]
        :returns: UpdateResponse 对象，保留微信返回的业务字段。
        :rtype: UpdateResponse

        https://developer.work.weixin.qq.com/document/path/98000
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/exmail/publicmail/update",
            json=self._checked_body(UpdateBody, fields),
            result_processor=response_parser(UpdateResponse),
        )


PublicmailAPI = PublicMailAPI
