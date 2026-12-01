from typing import Optional

from typing_extensions import Unpack

from wechat_sdk.core.models import StatusResponse
from wechat_sdk.core.request import renamed_keywords
from wechat_sdk.core.responses import response_parser
from wechat_sdk.work._field_names import wire_body
from wechat_sdk.work.api import WorkAPI
from wechat_sdk.work.models.department import (
    CreateBody,
    CreateResponse,
    GetResponse,
    ListResponse,
    SimplelistResponse,
    UpdateBody,
)


class DepartmentAPI(WorkAPI):
    @renamed_keywords(parentid="parent_id")
    def create(
        self, *, name: str, parent_id: int, **fields: Unpack[CreateBody]
    ) -> CreateResponse:
        """接口英文名：create

        该接口用于创建部门。

        :type name: str
        :type parent_id: int
        :param fields: 已声明的关键字参数使用蛇形命名，嵌套字典使用微信协议字段名。
        :type fields: Unpack[CreateBody]
        :returns: CreateResponse 对象，保留微信返回的业务字段。
        :rtype: CreateResponse

        https://developer.work.weixin.qq.com/document/path/90205
        """
        return self._request(
            "POST",
            "/cgi-bin/department/create",
            json={"name": name, "parentid": parent_id, **wire_body(CreateBody, fields)},
            result_processor=response_parser(CreateResponse),
        )

    def delete(self, *, id: int) -> StatusResponse:
        """接口英文名：delete

        该接口用于删除部门。

        :type id: int
        :returns: StatusResponse 对象，保留微信返回的业务字段。
        :rtype: StatusResponse

        https://developer.work.weixin.qq.com/document/path/90207
        """
        return self._request(
            "GET",
            "/cgi-bin/department/delete",
            params={"id": id},
            allow_retry=False,
            result_processor=response_parser(StatusResponse),
        )

    def get(self, *, id: int) -> GetResponse:
        """接口英文名：get

        该接口用于获取单个部门详情。

        :type id: int
        :returns: GetResponse 对象，保留微信返回的业务字段。
        :rtype: GetResponse

        https://developer.work.weixin.qq.com/document/path/95351
        """
        return self._request(
            "GET",
            "/cgi-bin/department/get",
            params={"id": id},
            result_processor=response_parser(GetResponse),
        )

    def list(self, *, id: Optional[int] = None) -> ListResponse:
        """接口英文名：list

        该接口用于获取部门列表。

        :type id: Optional[int]
        :returns: ListResponse 对象，保留微信返回的业务字段。
        :rtype: ListResponse

        https://developer.work.weixin.qq.com/document/path/90208
        """
        return self._request(
            "GET",
            "/cgi-bin/department/list",
            params={"id": id},
            result_processor=response_parser(ListResponse),
        )

    def simple_list(self, *, id: Optional[int] = None) -> SimplelistResponse:
        """接口英文名：simplelist

        该接口用于获取子部门ID列表。

        :type id: Optional[int]
        :returns: SimplelistResponse 对象，保留微信返回的业务字段。
        :rtype: SimplelistResponse

        https://developer.work.weixin.qq.com/document/path/95350
        """
        return self._request(
            "GET",
            "/cgi-bin/department/simplelist",
            params={"id": id},
            result_processor=response_parser(SimplelistResponse),
        )

    def update(self, *, id: int, **fields: Unpack[UpdateBody]) -> StatusResponse:
        """接口英文名：update

        该接口用于更新部门。

        :type id: int
        :param fields: 已声明的关键字参数使用蛇形命名，嵌套字典使用微信协议字段名。
        :type fields: Unpack[UpdateBody]
        :returns: StatusResponse 对象，保留微信返回的业务字段。
        :rtype: StatusResponse

        https://developer.work.weixin.qq.com/document/path/90206
        """
        return self._request(
            "POST",
            "/cgi-bin/department/update",
            json={"id": id, **wire_body(UpdateBody, fields)},
            result_processor=response_parser(StatusResponse),
        )

    simplelist = simple_list
