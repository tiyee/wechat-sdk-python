# Generated from src/work/api/exmail/group.py by tools/generate_aio_api.py.
"""企业微信邮箱邮件组接口."""

from typing import Optional

from typing_extensions import Unpack

from ....core.models import StatusResponse
from ....core.request import renamed_keywords
from ....core.responses import response_parser
from ...models.exmail.group import (
    CreateBody,
    DeleteBody,
    GetResponse,
    SearchResponse,
    UpdateBody,
)
from ...models.query import GroupIdParams, MailGroupSearchParams
from .. import WorkAPI


class GroupAPI(WorkAPI):
    """企业微信邮箱邮件组接口."""

    async def create(self, **fields: Unpack[CreateBody]) -> StatusResponse:
        """接口英文名：create.

        该接口用于创建邮件群组。

        Args:
            **fields (Unpack[CreateBody]): 必填参数为 group_id、group_name。按 CreateBody 的 Python 字段名传参，嵌套字典使用微信协议字段名。

        Returns:
            StatusResponse: 微信返回的操作状态，包含错误码和状态说明。

        Notes:
            https://developer.work.weixin.qq.com/document/path/95510
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/exmail/group/create",
            json=self._checked_body(CreateBody, fields),
            result_processor=response_parser(StatusResponse),
        )

    async def delete(self, **fields: Unpack[DeleteBody]) -> StatusResponse:
        """接口英文名：delete.

        该接口用于删除邮件群组。

        Args:
            **fields (Unpack[DeleteBody]): 必填参数为 group_id。按 DeleteBody 的 Python 字段名传参，嵌套字典使用微信协议字段名。

        Returns:
            StatusResponse: 微信返回的操作状态，包含错误码和状态说明。

        Notes:
            https://developer.work.weixin.qq.com/document/path/97996
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/exmail/group/delete",
            json=self._checked_body(DeleteBody, fields),
            result_processor=response_parser(StatusResponse),
        )

    @renamed_keywords(groupid="group_id")
    async def get(self, *, group_id: str) -> GetResponse:
        """接口英文名：get.

        该接口用于获取邮件群组详情。

        Args:
            group_id (str): 邮件群组的邮箱地址，用作群组 ID。

        Returns:
            GetResponse: 包含 group_id、group_name、email_list、tag_list 等业务字段。

        Notes:
            https://developer.work.weixin.qq.com/document/path/97997
        """
        return await self._arequest(
            "GET",
            "/cgi-bin/exmail/group/get",
            params=GroupIdParams(group_id=group_id).to_payload(),
            result_processor=response_parser(GetResponse),
        )

    @renamed_keywords(groupid="group_id")
    async def search(
        self, *, fuzzy: int, group_id: Optional[str] = None
    ) -> SearchResponse:
        """接口英文名：search.

        该接口用于模糊搜索邮件群组。

        Args:
            fuzzy (int): 搜索模式，1 表示模糊搜索，0 表示获取全部。
            group_id (Optional[str]): 模糊搜索邮件群组时用于匹配邮箱地址的搜索词。

        Returns:
            SearchResponse: 包含 count、groups。

        Notes:
            https://developer.work.weixin.qq.com/document/path/97998
        """
        return await self._arequest(
            "GET",
            "/cgi-bin/exmail/group/search",
            params=MailGroupSearchParams(fuzzy=fuzzy, group_id=group_id).to_payload(),
            result_processor=response_parser(SearchResponse),
        )

    async def update(self, **fields: Unpack[UpdateBody]) -> StatusResponse:
        """接口英文名：update.

        该接口用于更新邮件群组。

        Args:
            **fields (Unpack[UpdateBody]): 必填参数为 group_id。按 UpdateBody 的 Python 字段名传参，嵌套字典使用微信协议字段名。

        Returns:
            StatusResponse: 微信返回的操作状态，包含错误码和状态说明。

        Notes:
            https://developer.work.weixin.qq.com/document/path/97995
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/exmail/group/update",
            json=self._checked_body(UpdateBody, fields),
            result_processor=response_parser(StatusResponse),
        )
