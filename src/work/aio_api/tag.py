# Generated from src/work/api/tag.py by tools/generate_aio_api.py.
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
    async def add_tag_users(
        self, **fields: Unpack[AddTagUsersBody]
    ) -> TagUsersResponse:
        """接口英文名：addtagusers

        该接口用于增加标签成员。

        :param fields: 已声明的关键字参数使用蛇形命名，嵌套字典使用微信协议字段名。
        :type fields: Unpack[AddTagUsersBody]
        :returns: TagUsersResponse 对象，保留微信返回的业务字段。
        :rtype: TagUsersResponse

        https://developer.work.weixin.qq.com/document/path/90214
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/tag/addtagusers",
            json=self._checked_body(AddTagUsersBody, fields),
            result_processor=response_parser(TagUsersResponse),
        )

    async def create(self, **fields: Unpack[CreateBody]) -> CreateResponse:
        """接口英文名：create

        该接口用于创建标签。

        :param fields: 已声明的关键字参数使用蛇形命名，嵌套字典使用微信协议字段名。
        :type fields: Unpack[CreateBody]
        :returns: CreateResponse 对象，保留微信返回的业务字段。
        :rtype: CreateResponse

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
        """接口英文名：delete

        该接口用于删除标签。

        :param tag_id: 待操作的通讯录标签 ID。
        :type tag_id: int
        :returns: StatusResponse 对象，保留微信返回的业务字段。
        :rtype: StatusResponse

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
        """接口英文名：deltagusers

        该接口用于删除标签成员。

        :param fields: 已声明的关键字参数使用蛇形命名，嵌套字典使用微信协议字段名。
        :type fields: Unpack[DelTagUsersBody]
        :returns: TagUsersResponse 对象，保留微信返回的业务字段。
        :rtype: TagUsersResponse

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
        """接口英文名：get

        该接口用于获取标签成员。

        :param tag_id: 待操作的通讯录标签 ID。
        :type tag_id: int
        :returns: GetResponse 对象，保留微信返回的业务字段。
        :rtype: GetResponse

        https://developer.work.weixin.qq.com/document/path/90213
        """
        return await self._arequest(
            "GET",
            "/cgi-bin/tag/get",
            params=TagIdParams(tag_id=tag_id).to_payload(),
            result_processor=response_parser(GetResponse),
        )

    async def list(self) -> ListResponse:
        """接口英文名：list

        该接口用于获取标签列表。

        :returns: ListResponse 对象，保留微信返回的业务字段。
        :rtype: ListResponse

        https://developer.work.weixin.qq.com/document/path/90216
        """
        return await self._arequest(
            "GET", "/cgi-bin/tag/list", result_processor=response_parser(ListResponse)
        )

    async def update(self, **fields: Unpack[UpdateBody]) -> StatusResponse:
        """接口英文名：update

        该接口用于更新标签名字。

        :param fields: 已声明的关键字参数使用蛇形命名，嵌套字典使用微信协议字段名。
        :type fields: Unpack[UpdateBody]
        :returns: StatusResponse 对象，保留微信返回的业务字段。
        :rtype: StatusResponse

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
