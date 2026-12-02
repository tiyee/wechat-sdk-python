# Generated from src/work/api/we_doc/spreadsheet.py by tools/generate_aio_api.py.
from typing_extensions import Unpack

from wechat_sdk.core.responses import response_parser
from wechat_sdk.work.aio_api import WorkAPI
from wechat_sdk.work.models.we_doc.spreadsheet import (
    BatchUpdateBody,
    BatchUpdateResponse,
    GetSheetPropertiesBody,
    GetSheetPropertiesResponse,
    GetSheetRangeDataBody,
    GetSheetRangeDataResponse,
)


class SpreadsheetAPI(WorkAPI):
    async def batch_update(
        self, **fields: Unpack[BatchUpdateBody]
    ) -> BatchUpdateResponse:
        """接口英文名：batch_update

        该接口用于编辑表格内容。

        :param fields: 已声明的关键字参数使用蛇形命名，嵌套字典使用微信协议字段名。
        :type fields: Unpack[BatchUpdateBody]
        :returns: BatchUpdateResponse 对象，保留微信返回的业务字段。
        :rtype: BatchUpdateResponse

        https://developer.work.weixin.qq.com/document/path/101168
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/wedoc/spreadsheet/batch_update",
            json=self._checked_body(BatchUpdateBody, fields),
            result_processor=response_parser(BatchUpdateResponse),
        )

    async def get_sheet_properties(
        self, **fields: Unpack[GetSheetPropertiesBody]
    ) -> GetSheetPropertiesResponse:
        """接口英文名：get_sheet_properties

        该接口用于获取表格行列信息。

        :param fields: 已声明的关键字参数使用蛇形命名，嵌套字典使用微信协议字段名。
        :type fields: Unpack[GetSheetPropertiesBody]
        :returns: GetSheetPropertiesResponse 对象，保留微信返回的业务字段。
        :rtype: GetSheetPropertiesResponse

        https://developer.work.weixin.qq.com/document/path/97711
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/wedoc/spreadsheet/get_sheet_properties",
            json=self._checked_body(GetSheetPropertiesBody, fields),
            result_processor=response_parser(GetSheetPropertiesResponse),
        )

    async def get_sheet_range_data(
        self, **fields: Unpack[GetSheetRangeDataBody]
    ) -> GetSheetRangeDataResponse:
        """接口英文名：get_sheet_range_data

        该接口用于获取表格数据。

        :param fields: 已声明的关键字参数使用蛇形命名，嵌套字典使用微信协议字段名。
        :type fields: Unpack[GetSheetRangeDataBody]
        :returns: GetSheetRangeDataResponse 对象，保留微信返回的业务字段。
        :rtype: GetSheetRangeDataResponse

        https://developer.work.weixin.qq.com/document/path/97661
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/wedoc/spreadsheet/get_sheet_range_data",
            json=self._checked_body(GetSheetRangeDataBody, fields),
            result_processor=response_parser(GetSheetRangeDataResponse),
        )
