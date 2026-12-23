# Generated from src/work/api/exmail/public_mail.py by tools/generate_aio_api.py.
"""企业微信邮箱公共邮箱接口."""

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
    """企业微信邮箱公共邮箱接口."""

    async def create(self, **fields: Unpack[CreateBody]) -> CreateResponse:
        """接口英文名：create.

        该接口用于创建公共邮箱。

        Args:
            **fields (Unpack[CreateBody]): 必填参数为 email、name。按 CreateBody 的 Python 字段名传参，嵌套字典使用微信协议字段名。

        Returns:
            CreateResponse: 包含 id、auth_code_id、auth_code。

        Notes:
            https://developer.work.weixin.qq.com/document/path/95511
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/exmail/publicmail/create",
            json=self._checked_body(CreateBody, fields),
            result_processor=response_parser(CreateResponse),
        )

    async def delete(self, **fields: Unpack[DeleteBody]) -> StatusResponse:
        """接口英文名：delete.

        该接口用于删除公共邮箱。

        Args:
            **fields (Unpack[DeleteBody]): 必填参数为 id。按 DeleteBody 的 Python 字段名传参，嵌套字典使用微信协议字段名。

        Returns:
            StatusResponse: 微信返回的操作状态，包含错误码和状态说明。

        Notes:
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
        """接口英文名：delete_auth_code.

        该接口用于删除客户端专用密码。

        Args:
            **fields (Unpack[DeleteAuthCodeBody]): 必填参数为 id、auth_code_id。按 DeleteAuthCodeBody 的 Python 字段名传参，嵌套字典使用微信协议字段名。

        Returns:
            StatusResponse: 微信返回的操作状态，包含错误码和状态说明。

        Notes:
            https://developer.work.weixin.qq.com/document/path/100184
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/exmail/publicmail/delete_auth_code",
            json=self._checked_body(DeleteAuthCodeBody, fields),
            result_processor=response_parser(StatusResponse),
        )

    async def get(self, **fields: Unpack[GetBody]) -> GetResponse:
        """接口英文名：get.

        该接口用于获取公共邮箱详情。

        Args:
            **fields (Unpack[GetBody]): 必填参数为 id_list。按 GetBody 的 Python 字段名传参，嵌套字典使用微信协议字段名。

        Returns:
            GetResponse: 包含 list。

        Notes:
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
        """接口英文名：get_auth_code_list.

        该接口用于获取客户端专用密码列表。

        Args:
            **fields (Unpack[GetAuthCodeListBody]): 必填参数为 id。按 GetAuthCodeListBody 的 Python 字段名传参，嵌套字典使用微信协议字段名。

        Returns:
            GetAuthCodeListResponse: 包含 auth_code_list。

        Notes:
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
        """接口英文名：search.

        该接口用于模糊搜索公共邮箱。

        Args:
            fuzzy (int): 搜索模式，1 表示模糊搜索，0 表示获取全部。
            email (Optional[str]): 用于匹配公共邮箱的邮件地址。

        Returns:
            SearchResponse: 包含 list。

        Notes:
            https://developer.work.weixin.qq.com/document/path/98003
        """
        return await self._arequest(
            "GET",
            "/cgi-bin/exmail/publicmail/search",
            params=MailSearchParams(fuzzy=fuzzy, email=email).to_payload(),
            result_processor=response_parser(SearchResponse),
        )

    async def update(self, **fields: Unpack[UpdateBody]) -> UpdateResponse:
        """接口英文名：update.

        该接口用于更新公共邮箱。

        Args:
            **fields (Unpack[UpdateBody]): 必填参数为 id。按 UpdateBody 的 Python 字段名传参，嵌套字典使用微信协议字段名。

        Returns:
            UpdateResponse: 包含 auth_code_id、auth_code。

        Notes:
            https://developer.work.weixin.qq.com/document/path/98000
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/exmail/publicmail/update",
            json=self._checked_body(UpdateBody, fields),
            result_processor=response_parser(UpdateResponse),
        )


PublicmailAPI = PublicMailAPI
