# Generated from src/work/api/we_doc/smart_doc.py by tools/generate_aio_api.py.
"""企业微信微文档智能文档接口."""

from typing_extensions import Unpack

from ....core.models import StatusResponse
from ....core.responses import response_parser
from ...models.we_doc.smart_doc import (
    AddBlocksBody,
    AddBlocksResponse,
    AddPageBody,
    AddPageResponse,
    AddSmartSheetBody,
    AddSmartSheetResponse,
    CancelPublishBody,
    DeleteBlocksBody,
    DeletePageBody,
    DeleteSmartSheetBody,
    ExportTaskBody,
    ExportTaskResponse,
    GetBlockListBody,
    GetBlockListResponse,
    GetExportResultBody,
    GetExportResultResponse,
    GetPageHierarchyBody,
    GetPageHierarchyResponse,
    GetSmartSheetInfoBody,
    GetSmartSheetInfoResponse,
    PublishBody,
    PublishResponse,
    PublishSettingBody,
    UpdateBlocksBody,
    UpdateBlocksResponse,
    UpdatePageBody,
    UpdatePageResponse,
    UpdateSmartSheetBody,
    UpdateSmartSheetResponse,
)
from .. import WorkAPI


class SmartDocAPI(WorkAPI):
    """企业微信微文档智能文档接口."""

    async def add_blocks(self, **fields: Unpack[AddBlocksBody]) -> AddBlocksResponse:
        """接口英文名：add_blocks.

        该接口用于添加内容块。

        Args:
            **fields (Unpack[AddBlocksBody]): 必填参数为 doc_id、page_id、blocks。按 AddBlocksBody 的 Python 字段名传参，嵌套字典使用微信协议字段名。

        Returns:
            AddBlocksResponse: 包含 blocks。

        Notes:
            https://developer.work.weixin.qq.com/document/path/101623
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/wedoc/smartdoc/add_blocks",
            json=self._checked_body(AddBlocksBody, fields),
            result_processor=response_parser(AddBlocksResponse),
        )

    async def add_page(self, **fields: Unpack[AddPageBody]) -> AddPageResponse:
        """接口英文名：add_page.

        该接口用于添加页面。

        Args:
            **fields (Unpack[AddPageBody]): 必填参数为 doc_id、info。按 AddPageBody 的 Python 字段名传参，嵌套字典使用微信协议字段名。

        Returns:
            AddPageResponse: 包含 info。

        Notes:
            https://developer.work.weixin.qq.com/document/path/101620
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/wedoc/smartdoc/add_page",
            json=self._checked_body(AddPageBody, fields),
            result_processor=response_parser(AddPageResponse),
        )

    async def add_smart_sheet(
        self, **fields: Unpack[AddSmartSheetBody]
    ) -> AddSmartSheetResponse:
        """接口英文名：add_smartsheet.

        该接口用于添加数据表。

        Args:
            **fields (Unpack[AddSmartSheetBody]): 必填参数为 doc_id、info。按 AddSmartSheetBody 的 Python 字段名传参，嵌套字典使用微信协议字段名。

        Returns:
            AddSmartSheetResponse: 包含 info。

        Notes:
            https://developer.work.weixin.qq.com/document/path/101629
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/wedoc/smartdoc/add_smartsheet",
            json=self._checked_body(AddSmartSheetBody, fields),
            result_processor=response_parser(AddSmartSheetResponse),
        )

    async def cancel_publish(
        self, **fields: Unpack[CancelPublishBody]
    ) -> StatusResponse:
        """接口英文名：cancel_publish.

        该接口用于取消发布智能文档。

        Args:
            **fields (Unpack[CancelPublishBody]): 必填参数为 doc_id。按 CancelPublishBody 的 Python 字段名传参，嵌套字典使用微信协议字段名。

        Returns:
            StatusResponse: 微信返回的操作状态，包含错误码和状态说明。

        Notes:
            https://developer.work.weixin.qq.com/document/path/101617
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/wedoc/smartdoc/cancel_publish",
            json=self._checked_body(CancelPublishBody, fields),
            result_processor=response_parser(StatusResponse),
        )

    async def delete_blocks(self, **fields: Unpack[DeleteBlocksBody]) -> StatusResponse:
        """接口英文名：delete_blocks.

        该接口用于删除内容块。

        Args:
            **fields (Unpack[DeleteBlocksBody]): 必填参数为 doc_id、page_id、ids。按 DeleteBlocksBody 的 Python 字段名传参，嵌套字典使用微信协议字段名。

        Returns:
            StatusResponse: 微信返回的操作状态，包含错误码和状态说明。

        Notes:
            https://developer.work.weixin.qq.com/document/path/101625
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/wedoc/smartdoc/delete_blocks",
            json=self._checked_body(DeleteBlocksBody, fields),
            result_processor=response_parser(StatusResponse),
        )

    async def delete_page(self, **fields: Unpack[DeletePageBody]) -> StatusResponse:
        """接口英文名：delete_page.

        该接口用于删除页面。

        Args:
            **fields (Unpack[DeletePageBody]): 必填参数为 doc_id、page_id。按 DeletePageBody 的 Python 字段名传参，嵌套字典使用微信协议字段名。

        Returns:
            StatusResponse: 微信返回的操作状态，包含错误码和状态说明。

        Notes:
            https://developer.work.weixin.qq.com/document/path/101622
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/wedoc/smartdoc/delete_page",
            json=self._checked_body(DeletePageBody, fields),
            result_processor=response_parser(StatusResponse),
        )

    async def delete_smart_sheet(
        self, **fields: Unpack[DeleteSmartSheetBody]
    ) -> StatusResponse:
        """接口英文名：delete_smartsheet.

        该接口用于删除数据表。

        Args:
            **fields (Unpack[DeleteSmartSheetBody]): 必填参数为 doc_id、block_id。按 DeleteSmartSheetBody 的 Python 字段名传参，嵌套字典使用微信协议字段名。

        Returns:
            StatusResponse: 微信返回的操作状态，包含错误码和状态说明。

        Notes:
            https://developer.work.weixin.qq.com/document/path/101630
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/wedoc/smartdoc/delete_smartsheet",
            json=self._checked_body(DeleteSmartSheetBody, fields),
            result_processor=response_parser(StatusResponse),
        )

    async def export_task(self, **fields: Unpack[ExportTaskBody]) -> ExportTaskResponse:
        """接口英文名：export_task.

        该接口用于提交导出任务。

        Args:
            **fields (Unpack[ExportTaskBody]): 必填参数为 doc_id、content_type。按 ExportTaskBody 的 Python 字段名传参，嵌套字典使用微信协议字段名。

        Returns:
            ExportTaskResponse: 包含 task_id。

        Notes:
            https://developer.work.weixin.qq.com/document/path/101627
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/wedoc/smartdoc/export_task",
            json=self._checked_body(ExportTaskBody, fields),
            result_processor=response_parser(ExportTaskResponse),
        )

    async def get_block_list(
        self, **fields: Unpack[GetBlockListBody]
    ) -> GetBlockListResponse:
        """接口英文名：get_block_list.

        该接口用于获取内容块列表。

        Args:
            **fields (Unpack[GetBlockListBody]): 必填参数为 doc_id、page_id。按 GetBlockListBody 的 Python 字段名传参，嵌套字典使用微信协议字段名。

        Returns:
            GetBlockListResponse: 包含 blocks、has_more、next_start。

        Notes:
            https://developer.work.weixin.qq.com/document/path/101626
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/wedoc/smartdoc/get_block_list",
            json=self._checked_body(GetBlockListBody, fields),
            result_processor=response_parser(GetBlockListResponse),
        )

    async def get_export_result(
        self, **fields: Unpack[GetExportResultBody]
    ) -> GetExportResultResponse:
        """接口英文名：get_export_result.

        该接口用于查询任务结果。

        Args:
            **fields (Unpack[GetExportResultBody]): 必填参数为 task_id。按 GetExportResultBody 的 Python 字段名传参，嵌套字典使用微信协议字段名。

        Returns:
            GetExportResultResponse: 包含 task_done、content。

        Notes:
            https://developer.work.weixin.qq.com/document/path/101627
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/wedoc/smartdoc/get_export_result",
            json=self._checked_body(GetExportResultBody, fields),
            result_processor=response_parser(GetExportResultResponse),
        )

    async def get_page_hierarchy(
        self, **fields: Unpack[GetPageHierarchyBody]
    ) -> GetPageHierarchyResponse:
        """接口英文名：get_page_hierarchy.

        该接口用于获取页面结构。

        Args:
            **fields (Unpack[GetPageHierarchyBody]): 必填参数为 doc_id。按 GetPageHierarchyBody 的 Python 字段名传参，嵌套字典使用微信协议字段名。

        Returns:
            GetPageHierarchyResponse: 包含 pages。

        Notes:
            https://developer.work.weixin.qq.com/document/path/101619
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/wedoc/smartdoc/get_page_hierarchy",
            json=self._checked_body(GetPageHierarchyBody, fields),
            result_processor=response_parser(GetPageHierarchyResponse),
        )

    async def get_smart_sheet_info(
        self, **fields: Unpack[GetSmartSheetInfoBody]
    ) -> GetSmartSheetInfoResponse:
        """接口英文名：get_smartsheet_info.

        该接口用于获取数据源。

        Args:
            **fields (Unpack[GetSmartSheetInfoBody]): 必填参数为 doc_id。按 GetSmartSheetInfoBody 的 Python 字段名传参，嵌套字典使用微信协议字段名。

        Returns:
            GetSmartSheetInfoResponse: 包含 ss_doc_id。

        Notes:
            https://developer.work.weixin.qq.com/document/path/101628
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/wedoc/smartdoc/get_smartsheet_info",
            json=self._checked_body(GetSmartSheetInfoBody, fields),
            result_processor=response_parser(GetSmartSheetInfoResponse),
        )

    async def publish(self, **fields: Unpack[PublishBody]) -> PublishResponse:
        """接口英文名：publish.

        该接口用于发布智能文档。

        Args:
            **fields (Unpack[PublishBody]): 必填参数为 doc_id。按 PublishBody 的 Python 字段名传参，嵌套字典使用微信协议字段名。

        Returns:
            PublishResponse: 包含 share_code、publish_url、version、publish_time 等业务字段。

        Notes:
            https://developer.work.weixin.qq.com/document/path/101616
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/wedoc/smartdoc/publish",
            json=self._checked_body(PublishBody, fields),
            result_processor=response_parser(PublishResponse),
        )

    async def publish_setting(
        self, **fields: Unpack[PublishSettingBody]
    ) -> StatusResponse:
        """接口英文名：publish_setting.

        该接口用于修改发布页可查看范围。

        Args:
            **fields (Unpack[PublishSettingBody]): 必填参数为 doc_id。按 PublishSettingBody 的 Python 字段名传参，嵌套字典使用微信协议字段名。

        Returns:
            StatusResponse: 微信返回的操作状态，包含错误码和状态说明。

        Notes:
            https://developer.work.weixin.qq.com/document/path/101618
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/wedoc/smartdoc/publish_setting",
            json=self._checked_body(PublishSettingBody, fields),
            result_processor=response_parser(StatusResponse),
        )

    async def update_blocks(
        self, **fields: Unpack[UpdateBlocksBody]
    ) -> UpdateBlocksResponse:
        """接口英文名：update_blocks.

        该接口用于更新内容块。

        Args:
            **fields (Unpack[UpdateBlocksBody]): 必填参数为 doc_id、page_id、blocks。按 UpdateBlocksBody 的 Python 字段名传参，嵌套字典使用微信协议字段名。

        Returns:
            UpdateBlocksResponse: 包含 blocks。

        Notes:
            https://developer.work.weixin.qq.com/document/path/101624
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/wedoc/smartdoc/update_blocks",
            json=self._checked_body(UpdateBlocksBody, fields),
            result_processor=response_parser(UpdateBlocksResponse),
        )

    async def update_page(self, **fields: Unpack[UpdatePageBody]) -> UpdatePageResponse:
        """接口英文名：update_page.

        该接口用于更新页面。

        Args:
            **fields (Unpack[UpdatePageBody]): 必填参数为 doc_id、info。按 UpdatePageBody 的 Python 字段名传参，嵌套字典使用微信协议字段名。

        Returns:
            UpdatePageResponse: 包含 info。

        Notes:
            https://developer.work.weixin.qq.com/document/path/101621
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/wedoc/smartdoc/update_page",
            json=self._checked_body(UpdatePageBody, fields),
            result_processor=response_parser(UpdatePageResponse),
        )

    async def update_smart_sheet(
        self, **fields: Unpack[UpdateSmartSheetBody]
    ) -> UpdateSmartSheetResponse:
        """接口英文名：update_smartsheet.

        该接口用于更新数据表。

        Args:
            **fields (Unpack[UpdateSmartSheetBody]): 必填参数为 doc_id、info。按 UpdateSmartSheetBody 的 Python 字段名传参，嵌套字典使用微信协议字段名。

        Returns:
            UpdateSmartSheetResponse: 包含 info。

        Notes:
            https://developer.work.weixin.qq.com/document/path/101631
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/wedoc/smartdoc/update_smartsheet",
            json=self._checked_body(UpdateSmartSheetBody, fields),
            result_processor=response_parser(UpdateSmartSheetResponse),
        )

    add_smartsheet = add_smart_sheet
    delete_smartsheet = delete_smart_sheet
    get_smartsheet_info = get_smart_sheet_info
    update_smartsheet = update_smart_sheet


SmartdocAPI = SmartDocAPI
