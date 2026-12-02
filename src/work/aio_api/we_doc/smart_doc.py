# Generated from src/work/api/we_doc/smart_doc.py by tools/generate_aio_api.py.
from typing_extensions import Unpack

from wechat_sdk.core.models import StatusResponse
from wechat_sdk.core.responses import response_parser
from wechat_sdk.work.aio_api import WorkAPI
from wechat_sdk.work.models.we_doc.smart_doc import (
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


class SmartDocAPI(WorkAPI):
    async def add_blocks(self, **fields: Unpack[AddBlocksBody]) -> AddBlocksResponse:
        """接口英文名：add_blocks

        该接口用于添加内容块。

        :param fields: 已声明的关键字参数使用蛇形命名，嵌套字典使用微信协议字段名。
        :type fields: Unpack[AddBlocksBody]
        :returns: AddBlocksResponse 对象，保留微信返回的业务字段。
        :rtype: AddBlocksResponse

        https://developer.work.weixin.qq.com/document/path/101623
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/wedoc/smartdoc/add_blocks",
            json=self._checked_body(AddBlocksBody, fields),
            result_processor=response_parser(AddBlocksResponse),
        )

    async def add_page(self, **fields: Unpack[AddPageBody]) -> AddPageResponse:
        """接口英文名：add_page

        该接口用于添加页面。

        :param fields: 已声明的关键字参数使用蛇形命名，嵌套字典使用微信协议字段名。
        :type fields: Unpack[AddPageBody]
        :returns: AddPageResponse 对象，保留微信返回的业务字段。
        :rtype: AddPageResponse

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
        """接口英文名：add_smartsheet

        该接口用于添加数据表。

        :param fields: 已声明的关键字参数使用蛇形命名，嵌套字典使用微信协议字段名。
        :type fields: Unpack[AddSmartSheetBody]
        :returns: AddSmartSheetResponse 对象，保留微信返回的业务字段。
        :rtype: AddSmartSheetResponse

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
        """接口英文名：cancel_publish

        该接口用于取消发布智能文档。

        :param fields: 已声明的关键字参数使用蛇形命名，嵌套字典使用微信协议字段名。
        :type fields: Unpack[CancelPublishBody]
        :returns: StatusResponse 对象，保留微信返回的业务字段。
        :rtype: StatusResponse

        https://developer.work.weixin.qq.com/document/path/101617
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/wedoc/smartdoc/cancel_publish",
            json=self._checked_body(CancelPublishBody, fields),
            result_processor=response_parser(StatusResponse),
        )

    async def delete_blocks(self, **fields: Unpack[DeleteBlocksBody]) -> StatusResponse:
        """接口英文名：delete_blocks

        该接口用于删除内容块。

        :param fields: 已声明的关键字参数使用蛇形命名，嵌套字典使用微信协议字段名。
        :type fields: Unpack[DeleteBlocksBody]
        :returns: StatusResponse 对象，保留微信返回的业务字段。
        :rtype: StatusResponse

        https://developer.work.weixin.qq.com/document/path/101625
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/wedoc/smartdoc/delete_blocks",
            json=self._checked_body(DeleteBlocksBody, fields),
            result_processor=response_parser(StatusResponse),
        )

    async def delete_page(self, **fields: Unpack[DeletePageBody]) -> StatusResponse:
        """接口英文名：delete_page

        该接口用于删除页面。

        :param fields: 已声明的关键字参数使用蛇形命名，嵌套字典使用微信协议字段名。
        :type fields: Unpack[DeletePageBody]
        :returns: StatusResponse 对象，保留微信返回的业务字段。
        :rtype: StatusResponse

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
        """接口英文名：delete_smartsheet

        该接口用于删除数据表。

        :param fields: 已声明的关键字参数使用蛇形命名，嵌套字典使用微信协议字段名。
        :type fields: Unpack[DeleteSmartSheetBody]
        :returns: StatusResponse 对象，保留微信返回的业务字段。
        :rtype: StatusResponse

        https://developer.work.weixin.qq.com/document/path/101630
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/wedoc/smartdoc/delete_smartsheet",
            json=self._checked_body(DeleteSmartSheetBody, fields),
            result_processor=response_parser(StatusResponse),
        )

    async def export_task(self, **fields: Unpack[ExportTaskBody]) -> ExportTaskResponse:
        """接口英文名：export_task

        该接口用于提交导出任务。

        :param fields: 已声明的关键字参数使用蛇形命名，嵌套字典使用微信协议字段名。
        :type fields: Unpack[ExportTaskBody]
        :returns: ExportTaskResponse 对象，保留微信返回的业务字段。
        :rtype: ExportTaskResponse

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
        """接口英文名：get_block_list

        该接口用于获取内容块列表。

        :param fields: 已声明的关键字参数使用蛇形命名，嵌套字典使用微信协议字段名。
        :type fields: Unpack[GetBlockListBody]
        :returns: GetBlockListResponse 对象，保留微信返回的业务字段。
        :rtype: GetBlockListResponse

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
        """接口英文名：get_export_result

        该接口用于查询任务结果。

        :param fields: 已声明的关键字参数使用蛇形命名，嵌套字典使用微信协议字段名。
        :type fields: Unpack[GetExportResultBody]
        :returns: GetExportResultResponse 对象，保留微信返回的业务字段。
        :rtype: GetExportResultResponse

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
        """接口英文名：get_page_hierarchy

        该接口用于获取页面结构。

        :param fields: 已声明的关键字参数使用蛇形命名，嵌套字典使用微信协议字段名。
        :type fields: Unpack[GetPageHierarchyBody]
        :returns: GetPageHierarchyResponse 对象，保留微信返回的业务字段。
        :rtype: GetPageHierarchyResponse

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
        """接口英文名：get_smartsheet_info

        该接口用于获取数据源。

        :param fields: 已声明的关键字参数使用蛇形命名，嵌套字典使用微信协议字段名。
        :type fields: Unpack[GetSmartSheetInfoBody]
        :returns: GetSmartSheetInfoResponse 对象，保留微信返回的业务字段。
        :rtype: GetSmartSheetInfoResponse

        https://developer.work.weixin.qq.com/document/path/101628
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/wedoc/smartdoc/get_smartsheet_info",
            json=self._checked_body(GetSmartSheetInfoBody, fields),
            result_processor=response_parser(GetSmartSheetInfoResponse),
        )

    async def publish(self, **fields: Unpack[PublishBody]) -> PublishResponse:
        """接口英文名：publish

        该接口用于发布智能文档。

        :param fields: 已声明的关键字参数使用蛇形命名，嵌套字典使用微信协议字段名。
        :type fields: Unpack[PublishBody]
        :returns: PublishResponse 对象，保留微信返回的业务字段。
        :rtype: PublishResponse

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
        """接口英文名：publish_setting

        该接口用于修改发布页可查看范围。

        :param fields: 已声明的关键字参数使用蛇形命名，嵌套字典使用微信协议字段名。
        :type fields: Unpack[PublishSettingBody]
        :returns: StatusResponse 对象，保留微信返回的业务字段。
        :rtype: StatusResponse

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
        """接口英文名：update_blocks

        该接口用于更新内容块。

        :param fields: 已声明的关键字参数使用蛇形命名，嵌套字典使用微信协议字段名。
        :type fields: Unpack[UpdateBlocksBody]
        :returns: UpdateBlocksResponse 对象，保留微信返回的业务字段。
        :rtype: UpdateBlocksResponse

        https://developer.work.weixin.qq.com/document/path/101624
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/wedoc/smartdoc/update_blocks",
            json=self._checked_body(UpdateBlocksBody, fields),
            result_processor=response_parser(UpdateBlocksResponse),
        )

    async def update_page(self, **fields: Unpack[UpdatePageBody]) -> UpdatePageResponse:
        """接口英文名：update_page

        该接口用于更新页面。

        :param fields: 已声明的关键字参数使用蛇形命名，嵌套字典使用微信协议字段名。
        :type fields: Unpack[UpdatePageBody]
        :returns: UpdatePageResponse 对象，保留微信返回的业务字段。
        :rtype: UpdatePageResponse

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
        """接口英文名：update_smartsheet

        该接口用于更新数据表。

        :param fields: 已声明的关键字参数使用蛇形命名，嵌套字典使用微信协议字段名。
        :type fields: Unpack[UpdateSmartSheetBody]
        :returns: UpdateSmartSheetResponse 对象，保留微信返回的业务字段。
        :rtype: UpdateSmartSheetResponse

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
