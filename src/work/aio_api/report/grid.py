# Generated from src/work/api/report/grid.py by tools/generate_aio_api.py.
from typing_extensions import Unpack

from wechat_sdk.core.models import JSONValue, StatusResponse
from wechat_sdk.core.responses import response_parser
from wechat_sdk.work._field_names import wire_body
from wechat_sdk.work.aio_api import WorkAPI
from wechat_sdk.work.models.report.grid import (
    AddBody,
    AddCataBody,
    AddCataResponse,
    AddResponse,
    DeleteBody,
    DeleteCataBody,
    GetUserGridInfoBody,
    GetUserGridInfoResponse,
    ListBody,
    ListCataResponse,
    ListResponse,
    UpdateBody,
    UpdateCataBody,
    UpdateResponse,
)


class GridAPI(WorkAPI):
    async def add(self, **fields: Unpack[AddBody]) -> AddResponse:
        """接口英文名：add

        该接口用于添加网格。

        第三方应用暂不支持此接口。

        :param fields: 已声明的关键字参数使用蛇形命名，嵌套字典使用微信协议字段名。
        :type fields: Unpack[AddBody]
        :returns: AddResponse 对象，保留微信返回的业务字段。
        :rtype: AddResponse

        https://developer.work.weixin.qq.com/document/path/94478
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/report/grid/add",
            json=self._checked_body(AddBody, fields),
            unsupported=("third-party",),
            result_processor=response_parser(AddResponse),
        )

    async def add_cata(self, **fields: Unpack[AddCataBody]) -> AddCataResponse:
        """接口英文名：add_cata

        该接口用于添加事件类别。

        第三方应用暂不支持此接口。

        :param fields: 已声明的关键字参数使用蛇形命名，嵌套字典使用微信协议字段名。
        :type fields: Unpack[AddCataBody]
        :returns: AddCataResponse 对象，保留微信返回的业务字段。
        :rtype: AddCataResponse

        https://developer.work.weixin.qq.com/document/path/94536
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/report/grid/add_cata",
            json=self._checked_body(AddCataBody, fields),
            unsupported=("third-party",),
            result_processor=response_parser(AddCataResponse),
        )

    async def delete(self, **fields: Unpack[DeleteBody]) -> StatusResponse:
        """接口英文名：delete

        该接口用于删除网格。

        第三方应用暂不支持此接口。

        :param fields: 已声明的关键字参数使用蛇形命名，嵌套字典使用微信协议字段名。
        :type fields: Unpack[DeleteBody]
        :returns: StatusResponse 对象，保留微信返回的业务字段。
        :rtype: StatusResponse

        https://developer.work.weixin.qq.com/document/path/94480
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/report/grid/delete",
            json=self._checked_body(DeleteBody, fields),
            unsupported=("third-party",),
            result_processor=response_parser(StatusResponse),
        )

    async def delete_cata(self, **fields: Unpack[DeleteCataBody]) -> StatusResponse:
        """接口英文名：delete_cata

        该接口用于删除事件类别。

        第三方应用暂不支持此接口。

        :param fields: 已声明的关键字参数使用蛇形命名，嵌套字典使用微信协议字段名。
        :type fields: Unpack[DeleteCataBody]
        :returns: StatusResponse 对象，保留微信返回的业务字段。
        :rtype: StatusResponse

        https://developer.work.weixin.qq.com/document/path/94538
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/report/grid/delete_cata",
            json=self._checked_body(DeleteCataBody, fields),
            unsupported=("third-party",),
            result_processor=response_parser(StatusResponse),
        )

    async def get_user_grid_info(
        self, **fields: Unpack[GetUserGridInfoBody]
    ) -> GetUserGridInfoResponse:
        """接口英文名：get_user_grid_info

        该接口用于获取用户负责及参与的网格列表。

        第三方应用暂不支持此接口。

        :param fields: 已声明的关键字参数使用蛇形命名，嵌套字典使用微信协议字段名。
        :type fields: Unpack[GetUserGridInfoBody]
        :returns: GetUserGridInfoResponse 对象，保留微信返回的业务字段。
        :rtype: GetUserGridInfoResponse

        https://developer.work.weixin.qq.com/document/path/94482
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/report/grid/get_user_grid_info",
            json=self._checked_body(GetUserGridInfoBody, fields),
            unsupported=("third-party",),
            result_processor=response_parser(GetUserGridInfoResponse),
        )

    async def list(self, **fields: Unpack[ListBody]) -> ListResponse:
        """接口英文名：list

        该接口用于获取网格列表。

        代开发应用、第三方应用暂不支持此接口。

        :param fields: 已声明的关键字参数使用蛇形命名，嵌套字典使用微信协议字段名。
        :type fields: Unpack[ListBody]
        :returns: ListResponse 对象，保留微信返回的业务字段。
        :rtype: ListResponse

        https://developer.work.weixin.qq.com/document/path/94481
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/report/grid/list",
            json=wire_body(ListBody, fields),
            unsupported=("customized", "third-party"),
            result_processor=response_parser(ListResponse),
        )

    async def list_cata(self, **fields: JSONValue) -> ListCataResponse:
        """接口英文名：list_cata

        该接口用于获取事件类别列表。

        第三方应用暂不支持此接口。

        :param fields: 按微信字段名传入 JSON 请求体，嵌套对象使用字典。
        :type fields: JSONValue
        :returns: ListCataResponse 对象，保留微信返回的业务字段。
        :rtype: ListCataResponse

        https://developer.work.weixin.qq.com/document/path/94540
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/report/grid/list_cata",
            json=fields,
            unsupported=("third-party",),
            result_processor=response_parser(ListCataResponse),
        )

    async def update(self, **fields: Unpack[UpdateBody]) -> UpdateResponse:
        """接口英文名：update

        该接口用于编辑网格。

        第三方应用暂不支持此接口。

        :param fields: 已声明的关键字参数使用蛇形命名，嵌套字典使用微信协议字段名。
        :type fields: Unpack[UpdateBody]
        :returns: UpdateResponse 对象，保留微信返回的业务字段。
        :rtype: UpdateResponse

        https://developer.work.weixin.qq.com/document/path/94479
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/report/grid/update",
            json=self._checked_body(UpdateBody, fields),
            unsupported=("third-party",),
            result_processor=response_parser(UpdateResponse),
        )

    async def update_cata(self, **fields: Unpack[UpdateCataBody]) -> StatusResponse:
        """接口英文名：update_cata

        该接口用于修改事件类别。

        第三方应用暂不支持此接口。

        :param fields: 已声明的关键字参数使用蛇形命名，嵌套字典使用微信协议字段名。
        :type fields: Unpack[UpdateCataBody]
        :returns: StatusResponse 对象，保留微信返回的业务字段。
        :rtype: StatusResponse

        https://developer.work.weixin.qq.com/document/path/94537
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/report/grid/update_cata",
            json=self._checked_body(UpdateCataBody, fields),
            unsupported=("third-party",),
            result_processor=response_parser(StatusResponse),
        )
