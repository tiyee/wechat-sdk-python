# Generated from src/work/api/meeting/layout.py by tools/generate_aio_api.py.
"""企业微信会议布局接口."""

from typing_extensions import Unpack

from ....core.models import StatusResponse
from ....core.responses import response_parser
from ...models.meeting.layout import (
    AddBackgroundBody,
    AddBackgroundResponse,
    AddBody,
    AddResponse,
    BatchDeleteBackgroundBody,
    DeleteBackgroundBody,
    ListBackgroundBody,
    ListBackgroundResponse,
    ListTemplateResponse,
    SetDefaultBackgroundBody,
    SetDefaultBody,
    UpdateBody,
)
from .. import WorkAPI


class LayoutAPI(WorkAPI):
    """企业微信会议布局接口."""

    async def add(self, **fields: Unpack[AddBody]) -> AddResponse:
        """接口英文名：add.

        该接口用于添加会议基础布局。

        Args:
            **fields (Unpack[AddBody]): 必填参数为 meeting_id、layout_list。按 AddBody 的 Python 字段名传参，嵌套字典使用微信协议字段名。

        Returns:
            AddResponse: 包含 selected_layout_id、layout_list。

        Notes:
            https://developer.work.weixin.qq.com/document/path/98845
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/meeting/layout/add",
            json=self._checked_body(AddBody, fields),
            result_processor=response_parser(AddResponse),
        )

    async def add_background(
        self, **fields: Unpack[AddBackgroundBody]
    ) -> AddBackgroundResponse:
        """接口英文名：add_background.

        该接口用于添加会议背景。

        Args:
            **fields (Unpack[AddBackgroundBody]): 必填参数为 meeting_id、image_list。按 AddBackgroundBody 的 Python 字段名传参，嵌套字典使用微信协议字段名。

        Returns:
            AddBackgroundResponse: 包含 selected_background_id、background_list。

        Notes:
            https://developer.work.weixin.qq.com/document/path/98851
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/meeting/layout/add_background",
            json=self._checked_body(AddBackgroundBody, fields),
            result_processor=response_parser(AddBackgroundResponse),
        )

    async def batch_delete_background(
        self, **fields: Unpack[BatchDeleteBackgroundBody]
    ) -> StatusResponse:
        """接口英文名：batch_delete_background.

        该接口用于批量删除会议背景。

        Args:
            **fields (Unpack[BatchDeleteBackgroundBody]): 必填参数为 meeting_id、background_id_list。按 BatchDeleteBackgroundBody 的 Python 字段名传参，嵌套字典使用微信协议字段名。

        Returns:
            StatusResponse: 微信返回的操作状态，包含错误码和状态说明。

        Notes:
            https://developer.work.weixin.qq.com/document/path/98854
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/meeting/layout/batch_delete_background",
            json=self._checked_body(BatchDeleteBackgroundBody, fields),
            result_processor=response_parser(StatusResponse),
        )

    async def delete_background(
        self, **fields: Unpack[DeleteBackgroundBody]
    ) -> StatusResponse:
        """接口英文名：delete_background.

        该接口用于删除会议背景。

        Args:
            **fields (Unpack[DeleteBackgroundBody]): 必填参数为 meeting_id、background_id。按 DeleteBackgroundBody 的 Python 字段名传参，嵌套字典使用微信协议字段名。

        Returns:
            StatusResponse: 微信返回的操作状态，包含错误码和状态说明。

        Notes:
            https://developer.work.weixin.qq.com/document/path/98853
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/meeting/layout/delete_background",
            json=self._checked_body(DeleteBackgroundBody, fields),
            result_processor=response_parser(StatusResponse),
        )

    async def list_background(
        self, **fields: Unpack[ListBackgroundBody]
    ) -> ListBackgroundResponse:
        """接口英文名：list_background.

        该接口用于获取会议背景列表。

        Args:
            **fields (Unpack[ListBackgroundBody]): 必填参数为 meeting_id。按 ListBackgroundBody 的 Python 字段名传参，嵌套字典使用微信协议字段名。

        Returns:
            ListBackgroundResponse: 包含 selected_background_id、background_list。

        Notes:
            https://developer.work.weixin.qq.com/document/path/98856
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/meeting/layout/list_background",
            json=self._checked_body(ListBackgroundBody, fields),
            result_processor=response_parser(ListBackgroundResponse),
        )

    async def list_template(self) -> ListTemplateResponse:
        """接口英文名：list_template.

        该接口用于获取布局模板列表。

        Returns:
            ListTemplateResponse: 包含 layout_template_list。

        Notes:
            https://developer.work.weixin.qq.com/document/path/98844
        """
        return await self._arequest(
            "GET",
            "/cgi-bin/meeting/layout/list_template",
            result_processor=response_parser(ListTemplateResponse),
        )

    async def set_default(self, **fields: Unpack[SetDefaultBody]) -> StatusResponse:
        """接口英文名：set_default.

        该接口用于设置会议默认布局。

        Args:
            **fields (Unpack[SetDefaultBody]): 必填参数为 meeting_id、selected_layout_id。按 SetDefaultBody 的 Python 字段名传参，嵌套字典使用微信协议字段名。

        Returns:
            StatusResponse: 微信返回的操作状态，包含错误码和状态说明。

        Notes:
            https://developer.work.weixin.qq.com/document/path/98847
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/meeting/layout/set_default",
            json=self._checked_body(SetDefaultBody, fields),
            result_processor=response_parser(StatusResponse),
        )

    async def set_default_background(
        self, **fields: Unpack[SetDefaultBackgroundBody]
    ) -> StatusResponse:
        """接口英文名：set_default_background.

        该接口用于设置会议默认背景。

        Args:
            **fields (Unpack[SetDefaultBackgroundBody]): 必填参数为 meeting_id、selected_background_id。按 SetDefaultBackgroundBody 的 Python 字段名传参，嵌套字典使用微信协议字段名。

        Returns:
            StatusResponse: 微信返回的操作状态，包含错误码和状态说明。

        Notes:
            https://developer.work.weixin.qq.com/document/path/98852
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/meeting/layout/set_default_background",
            json=self._checked_body(SetDefaultBackgroundBody, fields),
            result_processor=response_parser(StatusResponse),
        )

    async def update(self, **fields: Unpack[UpdateBody]) -> StatusResponse:
        """接口英文名：update.

        该接口用于修改会议基础布局。

        Args:
            **fields (Unpack[UpdateBody]): 必填参数为 meeting_id、layout_id、page_list。按 UpdateBody 的 Python 字段名传参，嵌套字典使用微信协议字段名。

        Returns:
            StatusResponse: 微信返回的操作状态，包含错误码和状态说明。

        Notes:
            https://developer.work.weixin.qq.com/document/path/98846
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/meeting/layout/update",
            json=self._checked_body(UpdateBody, fields),
            result_processor=response_parser(StatusResponse),
        )
