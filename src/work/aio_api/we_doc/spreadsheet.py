# Generated from src/work/api/we_doc/spreadsheet.py by tools/generate_aio_api.py.
"""企业微信微文档电子表格接口."""

from typing_extensions import Unpack

from ....core.responses import response_parser
from ...models.we_doc.spreadsheet import (
    BatchUpdateBody,
    BatchUpdateResponse,
    GetSheetPropertiesBody,
    GetSheetPropertiesResponse,
    GetSheetRangeDataBody,
    GetSheetRangeDataResponse,
)
from .. import WorkAPI


class SpreadsheetAPI(WorkAPI):
    """企业微信微文档电子表格接口."""

    async def batch_update(
        self, **fields: Unpack[BatchUpdateBody]
    ) -> BatchUpdateResponse:
        """接口英文名：batch_update.

        该接口用于编辑表格内容。

        Args:
            **fields (Unpack[BatchUpdateBody]): 必填参数为 doc_id、requests。按 BatchUpdateBody 的 Python 字段名传参，嵌套字典使用微信协议字段名。

        Returns:
            BatchUpdateResponse: 包含 data。

        Notes:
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
        """接口英文名：get_sheet_properties.

        该接口用于获取表格行列信息。

        Args:
            **fields (Unpack[GetSheetPropertiesBody]): 必填参数为 doc_id。按 GetSheetPropertiesBody 的 Python 字段名传参，嵌套字典使用微信协议字段名。

        Returns:
            GetSheetPropertiesResponse: 包含 properties。

        Notes:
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
        """接口英文名：get_sheet_range_data.

        该接口用于获取表格数据。

        Args:
            **fields (Unpack[GetSheetRangeDataBody]): 必填参数为 doc_id、sheet_id、range。按 GetSheetRangeDataBody 的 Python 字段名传参，嵌套字典使用微信协议字段名。

        Returns:
            GetSheetRangeDataResponse: 包含 data。

        Notes:
            https://developer.work.weixin.qq.com/document/path/97661
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/wedoc/spreadsheet/get_sheet_range_data",
            json=self._checked_body(GetSheetRangeDataBody, fields),
            result_processor=response_parser(GetSheetRangeDataResponse),
        )
