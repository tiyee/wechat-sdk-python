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
            **fields (Unpack[AddBody]): AddBody 定义的关键字参数。
                meeting_id: 必填。会议 ID，协议字段 meetingid。
                layout_list: 必填。布局对象列表。每项可传 layout_name、page_list。

        Returns:
            AddResponse: 包含 layout_list。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。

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
            **fields (Unpack[ApplyBody]): ApplyBody 定义的关键字参数。除必填项和注明条件的字段外均可省略。
                meeting_id: 必填。会议 ID，协议字段 meetingid。
                layout_id: 必填。会议画面布局标识。
                user_list: 用户列表对象数组。如果该字段为空，为会议设置高级自定义布局；如果该字段携带用户，则只为指定用户设置个性布局。
                    单次最多支持20个用户。每项须含 tmp_openid。

        Returns:
            StatusResponse: 微信返回的操作状态，包含错误码和状态说明。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。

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
            **fields (Unpack[BatchDeleteBody]): BatchDeleteBody 定义的关键字参数。
                meeting_id: 必填。会议 ID，协议字段 meetingid。
                layout_id_list: 必填。布局 ID 列表，要删除的一个或多个布局 ID（最多支持20个）。当前正在应用的布局不能被删除。

        Returns:
            StatusResponse: 微信返回的操作状态，包含错误码和状态说明。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。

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
            **fields (Unpack[GetUserLayoutBody]): GetUserLayoutBody 定义的关键字参数。
                meeting_id: 必填。会议 ID，协议字段 meetingid。
                tmp_open_id: 必填。被操作用户临时身份 ID，协议字段 tmp_openid。
                instance_id: 必填。参会设备实例标识。

        Returns:
            GetUserLayoutResponse: 包含 selected_layout_id、layout_name、layout_type、page_list。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。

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
            **fields (Unpack[ListBody]): ListBody 定义的关键字参数。
                meeting_id: 必填。会议 ID，协议字段 meetingid。

        Returns:
            ListResponse: 包含 selected_layout_id、layout_list。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。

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
            **fields (Unpack[UpdateBody]): UpdateBody 定义的关键字参数。除必填项和注明条件的字段外均可省略。
                meeting_id: 必填。会议 ID，协议字段 meetingid。
                layout_id: 必填。布局 ID。
                page_list: 必填。布局单页对象列表。
                    每项可传 layout_template_id、user_seat_list、enable_polling 等。
                layout_name: 布局名称。

        Returns:
            StatusResponse: 微信返回的操作状态，包含错误码和状态说明。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。

        Notes:
            https://developer.work.weixin.qq.com/document/path/98868
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/meeting/advanced_layout/update",
            json=self._checked_body(UpdateBody, fields),
            result_processor=response_parser(StatusResponse),
        )
