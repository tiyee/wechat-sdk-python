# Generated from src/work/api/department.py by tools/generate_aio_api.py.
from typing import Optional

from typing_extensions import Unpack

from ...core.models import StatusResponse
from ...core.request import renamed_keywords
from ...core.responses import response_parser
from ..models.department import (
    CreateBody,
    CreateRequestBody,
    CreateResponse,
    GetResponse,
    ListResponse,
    SimpleListResponse,
    UpdateBody,
    UpdateRequestBody,
)
from ..models.query import DepartmentIdParams, OptionalDepartmentIdParams
from . import WorkAPI


class DepartmentAPI(WorkAPI):
    @renamed_keywords(parentid="parent_id")
    async def create(
        self, *, name: str, parent_id: int, **fields: Unpack[CreateBody]
    ) -> CreateResponse:
        """接口英文名：create

        该接口用于创建部门。

        :param name: 新建部门的名称。
        :type name: str
        :param parent_id: 新部门所属的上级部门 ID。
        :type parent_id: int
        :param fields: 已声明的关键字参数使用蛇形命名，嵌套字典使用微信协议字段名。
        :type fields: Unpack[CreateBody]
        :returns: CreateResponse 对象，保留微信返回的业务字段。
        :rtype: CreateResponse

        https://developer.work.weixin.qq.com/document/path/90205
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/department/create",
            json=self._checked_body(
                CreateRequestBody, {"name": name, "parent_id": parent_id, **fields}
            ),
            result_processor=response_parser(CreateResponse),
        )

    @renamed_keywords(id="department_id")
    async def delete(self, *, department_id: int) -> StatusResponse:
        """接口英文名：delete

        该接口用于删除部门。

        :param department_id: 要操作的通讯录部门 ID。
        :type department_id: int
        :returns: StatusResponse 对象，保留微信返回的业务字段。
        :rtype: StatusResponse

        https://developer.work.weixin.qq.com/document/path/90207
        """
        return await self._arequest(
            "GET",
            "/cgi-bin/department/delete",
            params=DepartmentIdParams(department_id=department_id).to_payload(),
            allow_retry=False,
            result_processor=response_parser(StatusResponse),
        )

    @renamed_keywords(id="department_id")
    async def get(self, *, department_id: int) -> GetResponse:
        """接口英文名：get

        该接口用于获取单个部门详情。

        :param department_id: 要操作的通讯录部门 ID。
        :type department_id: int
        :returns: GetResponse 对象，保留微信返回的业务字段。
        :rtype: GetResponse

        https://developer.work.weixin.qq.com/document/path/95351
        """
        return await self._arequest(
            "GET",
            "/cgi-bin/department/get",
            params=DepartmentIdParams(department_id=department_id).to_payload(),
            result_processor=response_parser(GetResponse),
        )

    @renamed_keywords(id="department_id")
    async def list(self, *, department_id: Optional[int] = None) -> ListResponse:
        """接口英文名：list

        该接口用于获取部门列表。

        :param department_id: 用于限定查询范围的部门 ID。
        :type department_id: Optional[int]
        :returns: ListResponse 对象，保留微信返回的业务字段。
        :rtype: ListResponse

        https://developer.work.weixin.qq.com/document/path/90208
        """
        return await self._arequest(
            "GET",
            "/cgi-bin/department/list",
            params=OptionalDepartmentIdParams(department_id=department_id).to_payload(),
            result_processor=response_parser(ListResponse),
        )

    @renamed_keywords(id="department_id")
    async def simple_list(
        self, *, department_id: Optional[int] = None
    ) -> SimpleListResponse:
        """接口英文名：simplelist

        该接口用于获取子部门ID列表。

        :param department_id: 用于限定查询范围的部门 ID。
        :type department_id: Optional[int]
        :returns: SimpleListResponse 对象，保留微信返回的业务字段。
        :rtype: SimpleListResponse

        https://developer.work.weixin.qq.com/document/path/95350
        """
        return await self._arequest(
            "GET",
            "/cgi-bin/department/simplelist",
            params=OptionalDepartmentIdParams(department_id=department_id).to_payload(),
            result_processor=response_parser(SimpleListResponse),
        )

    @renamed_keywords(id="department_id")
    async def update(
        self, *, department_id: int, **fields: Unpack[UpdateBody]
    ) -> StatusResponse:
        """接口英文名：update

        该接口用于更新部门。

        :param department_id: 要操作的通讯录部门 ID。
        :type department_id: int
        :param fields: 已声明的关键字参数使用蛇形命名，嵌套字典使用微信协议字段名。
        :type fields: Unpack[UpdateBody]
        :returns: StatusResponse 对象，保留微信返回的业务字段。
        :rtype: StatusResponse

        https://developer.work.weixin.qq.com/document/path/90206
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/department/update",
            json=self._checked_body(
                UpdateRequestBody, {"department_id": department_id, **fields}
            ),
            result_processor=response_parser(StatusResponse),
        )

    simplelist = simple_list
