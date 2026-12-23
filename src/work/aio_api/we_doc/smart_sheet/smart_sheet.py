# Generated from src/work/api/we_doc/smart_sheet/smart_sheet.py by tools/generate_aio_api.py.
"""企业微信微文档智能表格接口."""

from typing_extensions import Unpack

from .....core.models import StatusResponse
from .....core.responses import response_parser
from ....models.query import WebhookKeyParams
from ....models.we_doc.smart_sheet.smart_sheet import (
    AddFieldGroupBody,
    AddFieldGroupResponse,
    AddFieldsBody,
    AddFieldsResponse,
    AddRecordsBody,
    AddRecordsResponse,
    AddSheetBody,
    AddSheetResponse,
    AddViewBody,
    AddViewResponse,
    DeleteFieldGroupsBody,
    DeleteFieldsBody,
    DeleteRecordsBody,
    DeleteSheetBody,
    DeleteViewsBody,
    GetFieldGroupsBody,
    GetFieldGroupsResponse,
    GetFieldsBody,
    GetFieldsResponse,
    GetRecordsBody,
    GetRecordsResponse,
    GetSheetBody,
    GetSheetResponse,
    GetViewsBody,
    GetViewsResponse,
    UpdateFieldGroupBody,
    UpdateFieldGroupResponse,
    UpdateFieldsBody,
    UpdateFieldsResponse,
    UpdateRecordsBody,
    UpdateRecordsResponse,
    UpdateSheetBody,
    UpdateViewBody,
    UpdateViewResponse,
    WebhookBody,
    WebhookResponse,
)
from ... import WorkAPI


class SmartSheetAPI(WorkAPI):
    """企业微信微文档智能表格接口."""

    async def add_field_group(
        self, **fields: Unpack[AddFieldGroupBody]
    ) -> AddFieldGroupResponse:
        """接口英文名：add_field_group.

        该接口用于添加编组。

        Args:
            **fields (Unpack[AddFieldGroupBody]): 必填参数为 doc_id、sheet_id、name。按 AddFieldGroupBody 的 Python 字段名传参，嵌套字典使用微信协议字段名。

        Returns:
            AddFieldGroupResponse: 包含 field_group。

        Notes:
            https://developer.work.weixin.qq.com/document/path/101100
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/wedoc/smartsheet/add_field_group",
            json=self._checked_body(AddFieldGroupBody, fields),
            result_processor=response_parser(AddFieldGroupResponse),
        )

    async def add_fields(self, **fields: Unpack[AddFieldsBody]) -> AddFieldsResponse:
        """接口英文名：add_fields.

        该接口用于添加字段。

        Args:
            **fields (Unpack[AddFieldsBody]): 必填参数为 doc_id、sheet_id、fields。按 AddFieldsBody 的 Python 字段名传参，嵌套字典使用微信协议字段名。

        Returns:
            AddFieldsResponse: 包含 fields。

        Notes:
            https://developer.work.weixin.qq.com/document/path/99904
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/wedoc/smartsheet/add_fields",
            json=self._checked_body(AddFieldsBody, fields),
            result_processor=response_parser(AddFieldsResponse),
        )

    async def add_records(self, **fields: Unpack[AddRecordsBody]) -> AddRecordsResponse:
        """接口英文名：add_records.

        该接口用于添加记录。

        Args:
            **fields (Unpack[AddRecordsBody]): 必填参数为 doc_id、sheet_id、records。按 AddRecordsBody 的 Python 字段名传参，嵌套字典使用微信协议字段名。

        Returns:
            AddRecordsResponse: 包含 records。

        Notes:
            https://developer.work.weixin.qq.com/document/path/99907
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/wedoc/smartsheet/add_records",
            json=self._checked_body(AddRecordsBody, fields),
            result_processor=response_parser(AddRecordsResponse),
        )

    async def add_sheet(self, **fields: Unpack[AddSheetBody]) -> AddSheetResponse:
        """接口英文名：add_sheet.

        该接口用于添加子表。

        Args:
            **fields (Unpack[AddSheetBody]): 必填参数为 doc_id。按 AddSheetBody 的 Python 字段名传参，嵌套字典使用微信协议字段名。

        Returns:
            AddSheetResponse: 包含 properties。

        Notes:
            https://developer.work.weixin.qq.com/document/path/99896
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/wedoc/smartsheet/add_sheet",
            json=self._checked_body(AddSheetBody, fields),
            result_processor=response_parser(AddSheetResponse),
        )

    async def add_view(self, **fields: Unpack[AddViewBody]) -> AddViewResponse:
        """接口英文名：add_view.

        该接口用于添加视图。

        Args:
            **fields (Unpack[AddViewBody]): 必填参数为 doc_id、sheet_id、view_title、view_type。按 AddViewBody 的 Python 字段名传参，嵌套字典使用微信协议字段名。

        Returns:
            AddViewResponse: 包含 view。

        Notes:
            https://developer.work.weixin.qq.com/document/path/99900
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/wedoc/smartsheet/add_view",
            json=self._checked_body(AddViewBody, fields),
            result_processor=response_parser(AddViewResponse),
        )

    async def delete_field_groups(
        self, **fields: Unpack[DeleteFieldGroupsBody]
    ) -> StatusResponse:
        """接口英文名：delete_field_groups.

        该接口用于删除编组。

        Args:
            **fields (Unpack[DeleteFieldGroupsBody]): 必填参数为 doc_id、sheet_id、field_group_ids。按 DeleteFieldGroupsBody 的 Python 字段名传参，嵌套字典使用微信协议字段名。

        Returns:
            StatusResponse: 微信返回的操作状态，包含错误码和状态说明。

        Notes:
            https://developer.work.weixin.qq.com/document/path/101102
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/wedoc/smartsheet/delete_field_groups",
            json=self._checked_body(DeleteFieldGroupsBody, fields),
            result_processor=response_parser(StatusResponse),
        )

    async def delete_fields(self, **fields: Unpack[DeleteFieldsBody]) -> StatusResponse:
        """接口英文名：delete_fields.

        该接口用于删除字段。

        Args:
            **fields (Unpack[DeleteFieldsBody]): 必填参数为 doc_id、sheet_id、field_ids。按 DeleteFieldsBody 的 Python 字段名传参，嵌套字典使用微信协议字段名。

        Returns:
            StatusResponse: 微信返回的操作状态，包含错误码和状态说明。

        Notes:
            https://developer.work.weixin.qq.com/document/path/99905
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/wedoc/smartsheet/delete_fields",
            json=self._checked_body(DeleteFieldsBody, fields),
            result_processor=response_parser(StatusResponse),
        )

    async def delete_records(
        self, **fields: Unpack[DeleteRecordsBody]
    ) -> StatusResponse:
        """接口英文名：delete_records.

        该接口用于删除记录。

        Args:
            **fields (Unpack[DeleteRecordsBody]): 必填参数为 doc_id、sheet_id、record_ids。按 DeleteRecordsBody 的 Python 字段名传参，嵌套字典使用微信协议字段名。

        Returns:
            StatusResponse: 微信返回的操作状态，包含错误码和状态说明。

        Notes:
            https://developer.work.weixin.qq.com/document/path/99908
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/wedoc/smartsheet/delete_records",
            json=self._checked_body(DeleteRecordsBody, fields),
            result_processor=response_parser(StatusResponse),
        )

    async def delete_sheet(self, **fields: Unpack[DeleteSheetBody]) -> StatusResponse:
        """接口英文名：delete_sheet.

        该接口用于删除子表。

        Args:
            **fields (Unpack[DeleteSheetBody]): 必填参数为 doc_id、sheet_id。按 DeleteSheetBody 的 Python 字段名传参，嵌套字典使用微信协议字段名。

        Returns:
            StatusResponse: 微信返回的操作状态，包含错误码和状态说明。

        Notes:
            https://developer.work.weixin.qq.com/document/path/99899
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/wedoc/smartsheet/delete_sheet",
            json=self._checked_body(DeleteSheetBody, fields),
            result_processor=response_parser(StatusResponse),
        )

    async def delete_views(self, **fields: Unpack[DeleteViewsBody]) -> StatusResponse:
        """接口英文名：delete_views.

        该接口用于删除视图。

        Args:
            **fields (Unpack[DeleteViewsBody]): 必填参数为 doc_id、sheet_id、view_ids。按 DeleteViewsBody 的 Python 字段名传参，嵌套字典使用微信协议字段名。

        Returns:
            StatusResponse: 微信返回的操作状态，包含错误码和状态说明。

        Notes:
            https://developer.work.weixin.qq.com/document/path/99901
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/wedoc/smartsheet/delete_views",
            json=self._checked_body(DeleteViewsBody, fields),
            result_processor=response_parser(StatusResponse),
        )

    async def get_field_groups(
        self, **fields: Unpack[GetFieldGroupsBody]
    ) -> GetFieldGroupsResponse:
        """接口英文名：get_field_groups.

        该接口用于获取编组。

        Args:
            **fields (Unpack[GetFieldGroupsBody]): 必填参数为 doc_id、sheet_id。按 GetFieldGroupsBody 的 Python 字段名传参，嵌套字典使用微信协议字段名。

        Returns:
            GetFieldGroupsResponse: 包含 total、has_more、next、field_groups。

        Notes:
            https://developer.work.weixin.qq.com/document/path/101103
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/wedoc/smartsheet/get_field_groups",
            json=self._checked_body(GetFieldGroupsBody, fields),
            result_processor=response_parser(GetFieldGroupsResponse),
        )

    async def get_fields(self, **fields: Unpack[GetFieldsBody]) -> GetFieldsResponse:
        """接口英文名：get_fields.

        该接口用于查询字段。

        Args:
            **fields (Unpack[GetFieldsBody]): 必填参数为 doc_id、sheet_id。按 GetFieldsBody 的 Python 字段名传参，嵌套字典使用微信协议字段名。

        Returns:
            GetFieldsResponse: 包含 total、fields。

        Notes:
            https://developer.work.weixin.qq.com/document/path/101157
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/wedoc/smartsheet/get_fields",
            json=self._checked_body(GetFieldsBody, fields),
            result_processor=response_parser(GetFieldsResponse),
        )

    async def get_records(self, **fields: Unpack[GetRecordsBody]) -> GetRecordsResponse:
        """接口英文名：get_records.

        该接口用于查询记录。

        Args:
            **fields (Unpack[GetRecordsBody]): 必填参数为 doc_id、sheet_id。按 GetRecordsBody 的 Python 字段名传参，嵌套字典使用微信协议字段名。

        Returns:
            GetRecordsResponse: 包含 ver。

        Notes:
            https://developer.work.weixin.qq.com/document/path/101158
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/wedoc/smartsheet/get_records",
            json=self._checked_body(GetRecordsBody, fields),
            result_processor=response_parser(GetRecordsResponse),
        )

    async def get_sheet(self, **fields: Unpack[GetSheetBody]) -> GetSheetResponse:
        """接口英文名：get_sheet.

        该接口用于查询子表。

        Args:
            **fields (Unpack[GetSheetBody]): 必填参数为 doc_id。按 GetSheetBody 的 Python 字段名传参，嵌套字典使用微信协议字段名。

        Returns:
            GetSheetResponse: 包含 sheet_list。

        Notes:
            https://developer.work.weixin.qq.com/document/path/101154
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/wedoc/smartsheet/get_sheet",
            json=self._checked_body(GetSheetBody, fields),
            result_processor=response_parser(GetSheetResponse),
        )

    async def get_views(self, **fields: Unpack[GetViewsBody]) -> GetViewsResponse:
        """接口英文名：get_views.

        该接口用于查询视图。

        Args:
            **fields (Unpack[GetViewsBody]): 必填参数为 doc_id、sheet_id。按 GetViewsBody 的 Python 字段名传参，嵌套字典使用微信协议字段名。

        Returns:
            GetViewsResponse: 包含 total、has_more、next、views。

        Notes:
            https://developer.work.weixin.qq.com/document/path/101155
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/wedoc/smartsheet/get_views",
            json=self._checked_body(GetViewsBody, fields),
            result_processor=response_parser(GetViewsResponse),
        )

    async def update_field_group(
        self, **fields: Unpack[UpdateFieldGroupBody]
    ) -> UpdateFieldGroupResponse:
        """接口英文名：update_field_group.

        该接口用于更新编组。

        Args:
            **fields (Unpack[UpdateFieldGroupBody]): 必填参数为 doc_id、sheet_id、field_group_id。按 UpdateFieldGroupBody 的 Python 字段名传参，嵌套字典使用微信协议字段名。

        Returns:
            UpdateFieldGroupResponse: 包含 field_group。

        Notes:
            https://developer.work.weixin.qq.com/document/path/101101
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/wedoc/smartsheet/update_field_group",
            json=self._checked_body(UpdateFieldGroupBody, fields),
            result_processor=response_parser(UpdateFieldGroupResponse),
        )

    async def update_fields(
        self, **fields: Unpack[UpdateFieldsBody]
    ) -> UpdateFieldsResponse:
        """接口英文名：update_fields.

        该接口用于更新字段。

        Args:
            **fields (Unpack[UpdateFieldsBody]): 必填参数为 doc_id、sheet_id、fields。按 UpdateFieldsBody 的 Python 字段名传参，嵌套字典使用微信协议字段名。

        Returns:
            UpdateFieldsResponse: 包含 fields。

        Notes:
            https://developer.work.weixin.qq.com/document/path/99906
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/wedoc/smartsheet/update_fields",
            json=self._checked_body(UpdateFieldsBody, fields),
            result_processor=response_parser(UpdateFieldsResponse),
        )

    async def update_records(
        self, **fields: Unpack[UpdateRecordsBody]
    ) -> UpdateRecordsResponse:
        """接口英文名：update_records.

        该接口用于更新记录。

        Args:
            **fields (Unpack[UpdateRecordsBody]): 必填参数为 doc_id、sheet_id、records。按 UpdateRecordsBody 的 Python 字段名传参，嵌套字典使用微信协议字段名。

        Returns:
            UpdateRecordsResponse: 包含 records。

        Notes:
            https://developer.work.weixin.qq.com/document/path/99909
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/wedoc/smartsheet/update_records",
            json=self._checked_body(UpdateRecordsBody, fields),
            result_processor=response_parser(UpdateRecordsResponse),
        )

    async def update_sheet(self, **fields: Unpack[UpdateSheetBody]) -> StatusResponse:
        """接口英文名：update_sheet.

        该接口用于更新子表。

        Args:
            **fields (Unpack[UpdateSheetBody]): 必填参数为 doc_id。按 UpdateSheetBody 的 Python 字段名传参，嵌套字典使用微信协议字段名。

        Returns:
            StatusResponse: 微信返回的操作状态，包含错误码和状态说明。

        Notes:
            https://developer.work.weixin.qq.com/document/path/99898
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/wedoc/smartsheet/update_sheet",
            json=self._checked_body(UpdateSheetBody, fields),
            result_processor=response_parser(StatusResponse),
        )

    async def update_view(self, **fields: Unpack[UpdateViewBody]) -> UpdateViewResponse:
        """接口英文名：update_view.

        该接口用于更新视图。

        Args:
            **fields (Unpack[UpdateViewBody]): 必填参数为 doc_id、sheet_id、view_id。按 UpdateViewBody 的 Python 字段名传参，嵌套字典使用微信协议字段名。

        Returns:
            UpdateViewResponse: 包含 view。

        Notes:
            https://developer.work.weixin.qq.com/document/path/99902
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/wedoc/smartsheet/update_view",
            json=self._checked_body(UpdateViewBody, fields),
            result_processor=response_parser(UpdateViewResponse),
        )

    async def webhook(
        self, *, key: str, **fields: Unpack[WebhookBody]
    ) -> WebhookResponse:
        """接口英文名：webhook.

        该接口用于通过 Webhook 添加或更新智能表格记录。

        Args:
            key (str): 目标智能表格 Webhook 地址中的 key。
            **fields (Unpack[WebhookBody]): 按微信字段名传入 JSON 请求体，嵌套对象使用字典。

        Returns:
            WebhookResponse: 包含 add_records、update_records。

        Notes:
            https://developer.work.weixin.qq.com/document/path/101240
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/wedoc/smartsheet/webhook",
            params=WebhookKeyParams(key=key).to_payload(),
            json=self._checked_body(
                WebhookBody, fields, any_of=("add_records", "update_records")
            ),
            credential=None,
            result_processor=response_parser(WebhookResponse),
        )


SmartsheetAPI = SmartSheetAPI
