# Generated from src/work/api/meeting/advanced_layout.py by tools/generate_aio_api.py.
"""企业微信会议高级布局接口."""

from typing_extensions import Unpack

from ....core.models import StatusResponse
from ....core.responses import response_parser
from ...models.meeting.advanced_layout import (
    AddBody,
    AddResponse,
    ApplyBody,
    BatchDeleteBody,
    GetUserLayoutBody,
    GetUserLayoutResponse,
    ListBody,
    ListResponse,
    UpdateBody,
)
from .. import WorkAPI


class AdvancedLayoutAPI(WorkAPI):
    """企业微信会议高级布局接口."""

    async def add(self, **fields: Unpack[AddBody]) -> AddResponse:
        """接口英文名：add.

        该接口用于添加会议高级布局。

        Args:
            **fields (Unpack[AddBody]): 必填参数为 meeting_id、layout_list。按 AddBody 的 Python 字段名传参，嵌套字典使用微信协议字段名。

        Returns:
            AddResponse: 包含 layout_list。

        Notes:
            https://developer.work.weixin.qq.com/document/path/98861
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/meeting/advanced_layout/add",
            json=self._checked_body(AddBody, fields),
            result_processor=response_parser(AddResponse),
        )

    async def apply(self, **fields: Unpack[ApplyBody]) -> StatusResponse:
        """接口英文名：apply.

        该接口用于设置高级布局。

        Args:
            **fields (Unpack[ApplyBody]): 必填参数为 meeting_id、layout_id。按 ApplyBody 的 Python 字段名传参，嵌套字典使用微信协议字段名。

        Returns:
            StatusResponse: 微信返回的操作状态，包含错误码和状态说明。

        Notes:
            https://developer.work.weixin.qq.com/document/path/98869
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/meeting/advanced_layout/apply",
            json=self._checked_body(ApplyBody, fields),
            result_processor=response_parser(StatusResponse),
        )

    async def batch_delete(self, **fields: Unpack[BatchDeleteBody]) -> StatusResponse:
        """接口英文名：batch_delete.

        该接口用于批量删除布局。

        Args:
            **fields (Unpack[BatchDeleteBody]): 必填参数为 meeting_id、layout_id_list。按 BatchDeleteBody 的 Python 字段名传参，嵌套字典使用微信协议字段名。

        Returns:
            StatusResponse: 微信返回的操作状态，包含错误码和状态说明。

        Notes:
            https://developer.work.weixin.qq.com/document/path/98866
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/meeting/advanced_layout/batch_delete",
            json=self._checked_body(BatchDeleteBody, fields),
            result_processor=response_parser(StatusResponse),
        )

    async def get_user_layout(
        self, **fields: Unpack[GetUserLayoutBody]
    ) -> GetUserLayoutResponse:
        """接口英文名：get_user_layout.

        该接口用于获取用户布局。

        Args:
            **fields (Unpack[GetUserLayoutBody]): 必填参数为 meeting_id、tmp_open_id、instance_id。按 GetUserLayoutBody 的 Python 字段名传参，嵌套字典使用微信协议字段名。

        Returns:
            GetUserLayoutResponse: 包含 selected_layout_id、layout_name、layout_type、page_list。

        Notes:
            https://developer.work.weixin.qq.com/document/path/98865
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/meeting/advanced_layout/get_user_layout",
            json=self._checked_body(GetUserLayoutBody, fields),
            result_processor=response_parser(GetUserLayoutResponse),
        )

    async def list(self, **fields: Unpack[ListBody]) -> ListResponse:
        """接口英文名：list.

        该接口用于获取会议布局列表。

        Args:
            **fields (Unpack[ListBody]): 必填参数为 meeting_id。按 ListBody 的 Python 字段名传参，嵌套字典使用微信协议字段名。

        Returns:
            ListResponse: 包含 selected_layout_id、layout_list。

        Notes:
            https://developer.work.weixin.qq.com/document/path/98862
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/meeting/advanced_layout/list",
            json=self._checked_body(ListBody, fields),
            result_processor=response_parser(ListResponse),
        )

    async def update(self, **fields: Unpack[UpdateBody]) -> StatusResponse:
        """接口英文名：update.

        该接口用于修改会议高级布局。

        Args:
            **fields (Unpack[UpdateBody]): 必填参数为 meeting_id、layout_id、page_list。按 UpdateBody 的 Python 字段名传参，嵌套字典使用微信协议字段名。

        Returns:
            StatusResponse: 微信返回的操作状态，包含错误码和状态说明。

        Notes:
            https://developer.work.weixin.qq.com/document/path/98868
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/meeting/advanced_layout/update",
            json=self._checked_body(UpdateBody, fields),
            result_processor=response_parser(StatusResponse),
        )
