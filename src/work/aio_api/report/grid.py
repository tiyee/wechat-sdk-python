# Generated from src/work/api/report/grid.py by tools/generate_aio_api.py.
"""企业微信事件上报网格接口."""

from typing_extensions import Unpack

from ....core.models import JSONValue, StatusResponse, validate_json_object
from ....core.responses import response_parser
from ..._field_names import wire_body
from ...models.report.grid import (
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
from .. import WorkAPI


class GridAPI(WorkAPI):
    """企业微信事件上报网格接口."""

    async def add(self, **fields: Unpack[AddBody]) -> AddResponse:
        """接口英文名：add.

        该接口用于添加网格。

        第三方应用暂不支持此接口。

        Args:
            **fields (Unpack[AddBody]): 必填参数为 grid_name、grid_parent_id、grid_admin。按 AddBody 的 Python 字段名传参，嵌套字典使用微信协议字段名。

        Returns:
            AddResponse: 包含 grid_id、invalid_user_ids。

        Notes:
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
        """接口英文名：add_cata.

        该接口用于添加事件类别。

        第三方应用暂不支持此接口。

        Args:
            **fields (Unpack[AddCataBody]): 必填参数为 category_name、level。按 AddCataBody 的 Python 字段名传参，嵌套字典使用微信协议字段名。

        Returns:
            AddCataResponse: 包含 category_id。

        Notes:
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
        """接口英文名：delete.

        该接口用于删除网格。

        第三方应用暂不支持此接口。

        Args:
            **fields (Unpack[DeleteBody]): 必填参数为 grid_id。按 DeleteBody 的 Python 字段名传参，嵌套字典使用微信协议字段名。

        Returns:
            StatusResponse: 微信返回的操作状态，包含错误码和状态说明。

        Notes:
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
        """接口英文名：delete_cata.

        该接口用于删除事件类别。

        第三方应用暂不支持此接口。

        Args:
            **fields (Unpack[DeleteCataBody]): 必填参数为 category_id。按 DeleteCataBody 的 Python 字段名传参，嵌套字典使用微信协议字段名。

        Returns:
            StatusResponse: 微信返回的操作状态，包含错误码和状态说明。

        Notes:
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
        """接口英文名：get_user_grid_info.

        该接口用于获取用户负责及参与的网格列表。

        第三方应用暂不支持此接口。

        Args:
            **fields (Unpack[GetUserGridInfoBody]): 必填参数为 user_id。按 GetUserGridInfoBody 的 Python 字段名传参，嵌套字典使用微信协议字段名。

        Returns:
            GetUserGridInfoResponse: 包含 manage_grids、joined_grids。

        Notes:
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
        """接口英文名：list.

        该接口用于获取网格列表。

        代开发应用、第三方应用暂不支持此接口。

        Args:
            **fields (Unpack[ListBody]): 按 ListBody 的 Python 字段名传参，嵌套字典使用微信协议字段名。

        Returns:
            ListResponse: 包含 grid_list。

        Notes:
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
        """接口英文名：list_cata.

        该接口用于获取事件类别列表。

        第三方应用暂不支持此接口。

        Args:
            **fields (JSONValue): 按微信字段名传入 JSON 请求体，嵌套对象使用字典。

        Returns:
            ListCataResponse: 包含 category_list。

        Notes:
            https://developer.work.weixin.qq.com/document/path/94540
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/report/grid/list_cata",
            json=validate_json_object(fields),
            unsupported=("third-party",),
            result_processor=response_parser(ListCataResponse),
        )

    async def update(self, **fields: Unpack[UpdateBody]) -> UpdateResponse:
        """接口英文名：update.

        该接口用于编辑网格。

        第三方应用暂不支持此接口。

        Args:
            **fields (Unpack[UpdateBody]): 必填参数为 grid_id、grid_name、grid_parent_id、grid_admin。按 UpdateBody 的 Python 字段名传参，嵌套字典使用微信协议字段名。

        Returns:
            UpdateResponse: 包含 invalid_user_ids。

        Notes:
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
        """接口英文名：update_cata.

        该接口用于修改事件类别。

        第三方应用暂不支持此接口。

        Args:
            **fields (Unpack[UpdateCataBody]): 必填参数为 category_id、category_name、level。按 UpdateCataBody 的 Python 字段名传参，嵌套字典使用微信协议字段名。

        Returns:
            StatusResponse: 微信返回的操作状态，包含错误码和状态说明。

        Notes:
            https://developer.work.weixin.qq.com/document/path/94537
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/report/grid/update_cata",
            json=self._checked_body(UpdateCataBody, fields),
            unsupported=("third-party",),
            result_processor=response_parser(StatusResponse),
        )
