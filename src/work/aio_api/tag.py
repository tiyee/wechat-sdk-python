# Generated from src/work/api/tag.py by tools/generate_aio_api.py.
"""企业微信标签接口."""

from typing_extensions import Unpack

from ...core.models import StatusResponse
from ...core.request import renamed_keywords
from ...core.responses import response_parser
from ..models.query import TagIdParams
from ..models.tag import (
    AddTagUsersBody,
    CreateBody,
    CreateResponse,
    DelTagUsersBody,
    GetResponse,
    ListResponse,
    TagUsersResponse,
    UpdateBody,
)
from . import WorkAPI


class TagAPI(WorkAPI):
    """企业微信标签接口."""

    async def add_tag_users(
        self, **fields: Unpack[AddTagUsersBody]
    ) -> TagUsersResponse:
        """接口英文名：addtagusers.

        该接口用于增加标签成员。

        Args:
            **fields (Unpack[AddTagUsersBody]): 必填参数为 tag_id。按 AddTagUsersBody 的 Python 字段名传参，嵌套字典使用微信协议字段名。

        Returns:
            TagUsersResponse: 包含 invalid_list、invalid_party。

        Notes:
            https://developer.work.weixin.qq.com/document/path/90214
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/tag/addtagusers",
            json=self._checked_body(AddTagUsersBody, fields),
            result_processor=response_parser(TagUsersResponse),
        )

    async def create(self, **fields: Unpack[CreateBody]) -> CreateResponse:
        """接口英文名：create.

        该接口用于创建标签。

        Args:
            **fields (Unpack[CreateBody]): 必填参数为 tag_name。按 CreateBody 的 Python 字段名传参，嵌套字典使用微信协议字段名。

        Returns:
            CreateResponse: 包含 tag_id。

        Notes:
            https://developer.work.weixin.qq.com/document/path/90210
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/tag/create",
            json=self._checked_body(CreateBody, fields),
            result_processor=response_parser(CreateResponse),
        )

    @renamed_keywords(tagid="tag_id")
    async def delete(self, *, tag_id: int) -> StatusResponse:
        """接口英文名：delete.

        该接口用于删除标签。

        Args:
            tag_id (int): 待操作的通讯录标签 ID。

        Returns:
            StatusResponse: 微信返回的操作状态，包含错误码和状态说明。

        Notes:
            https://developer.work.weixin.qq.com/document/path/90212
        """
        return await self._arequest(
            "GET",
            "/cgi-bin/tag/delete",
            params=TagIdParams(tag_id=tag_id).to_payload(),
            allow_retry=False,
            result_processor=response_parser(StatusResponse),
        )

    async def del_tag_users(
        self, **fields: Unpack[DelTagUsersBody]
    ) -> TagUsersResponse:
        """接口英文名：deltagusers.

        该接口用于删除标签成员。

        Args:
            **fields (Unpack[DelTagUsersBody]): 必填参数为 tag_id。按 DelTagUsersBody 的 Python 字段名传参，嵌套字典使用微信协议字段名。

        Returns:
            TagUsersResponse: 包含 invalid_list、invalid_party。

        Notes:
            https://developer.work.weixin.qq.com/document/path/90215
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/tag/deltagusers",
            json=self._checked_body(DelTagUsersBody, fields),
            result_processor=response_parser(TagUsersResponse),
        )

    @renamed_keywords(tagid="tag_id")
    async def get(self, *, tag_id: int) -> GetResponse:
        """接口英文名：get.

        该接口用于获取标签成员。

        Args:
            tag_id (int): 待操作的通讯录标签 ID。

        Returns:
            GetResponse: 包含 tag_name、user_list、party_list。

        Notes:
            https://developer.work.weixin.qq.com/document/path/90213
        """
        return await self._arequest(
            "GET",
            "/cgi-bin/tag/get",
            params=TagIdParams(tag_id=tag_id).to_payload(),
            result_processor=response_parser(GetResponse),
        )

    async def list(self) -> ListResponse:
        """接口英文名：list.

        该接口用于获取标签列表。

        Returns:
            ListResponse: 包含 tag_list。

        Notes:
            https://developer.work.weixin.qq.com/document/path/90216
        """
        return await self._arequest(
            "GET", "/cgi-bin/tag/list", result_processor=response_parser(ListResponse)
        )

    async def update(self, **fields: Unpack[UpdateBody]) -> StatusResponse:
        """接口英文名：update.

        该接口用于更新标签名字。

        Args:
            **fields (Unpack[UpdateBody]): 必填参数为 tag_id、tag_name。按 UpdateBody 的 Python 字段名传参，嵌套字典使用微信协议字段名。

        Returns:
            StatusResponse: 微信返回的操作状态，包含错误码和状态说明。

        Notes:
            https://developer.work.weixin.qq.com/document/path/90211
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/tag/update",
            json=self._checked_body(UpdateBody, fields),
            result_processor=response_parser(StatusResponse),
        )

    addtagusers = add_tag_users
    deltagusers = del_tag_users
