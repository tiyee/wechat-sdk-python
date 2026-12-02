# Generated from src/work/api/school/department.py by tools/generate_aio_api.py.
from typing import Optional

from typing_extensions import Unpack

from wechat_sdk.core.models import StatusResponse
from wechat_sdk.core.responses import response_parser
from wechat_sdk.work.aio_api import WorkAPI
from wechat_sdk.work.models.school.department import (
    CreateBody,
    CreateResponse,
    ListResponse,
    UpdateBody,
)


class DepartmentAPI(WorkAPI):
    async def create(self, **fields: Unpack[CreateBody]) -> CreateResponse:
        """接口英文名：create

        该接口用于创建部门。

        :param fields: 已声明的关键字参数使用蛇形命名，嵌套字典使用微信协议字段名。
        :type fields: Unpack[CreateBody]
        :returns: CreateResponse 对象，保留微信返回的业务字段。
        :rtype: CreateResponse

        https://developer.work.weixin.qq.com/document/path/92340
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/school/department/create",
            json=self._checked_body(CreateBody, fields),
            result_processor=response_parser(CreateResponse),
        )

    async def delete(self, *, id: Optional[int] = None) -> StatusResponse:
        """接口英文名：delete

        该接口用于删除部门。

        :type id: Optional[int]
        :returns: StatusResponse 对象，保留微信返回的业务字段。
        :rtype: StatusResponse

        https://developer.work.weixin.qq.com/document/path/92342
        """
        return await self._arequest(
            "GET",
            "/cgi-bin/school/department/delete",
            params={"id": id},
            allow_retry=False,
            result_processor=response_parser(StatusResponse),
        )

    async def list(self, *, id: Optional[int] = None) -> ListResponse:
        """接口英文名：list

        该接口用于获取部门列表。

        :type id: Optional[int]
        :returns: ListResponse 对象，保留微信返回的业务字段。
        :rtype: ListResponse

        https://developer.work.weixin.qq.com/document/path/92343
        """
        return await self._arequest(
            "GET",
            "/cgi-bin/school/department/list",
            params={"id": id},
            result_processor=response_parser(ListResponse),
        )

    async def update(self, **fields: Unpack[UpdateBody]) -> StatusResponse:
        """接口英文名：update

        该接口用于更新部门。

        :param fields: 已声明的关键字参数使用蛇形命名，嵌套字典使用微信协议字段名。
        :type fields: Unpack[UpdateBody]
        :returns: StatusResponse 对象，保留微信返回的业务字段。
        :rtype: StatusResponse

        https://developer.work.weixin.qq.com/document/path/92341
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/school/department/update",
            json=self._checked_body(UpdateBody, fields),
            result_processor=response_parser(StatusResponse),
        )
