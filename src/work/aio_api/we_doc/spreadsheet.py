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
            **fields (Unpack[BatchUpdateBody]): BatchUpdateBody 定义的关键字参数。
                doc_id: 必填。文档的docid，协议字段 docid。
                requests: 必填。更新操作列表。
                    每项可传 add_sheet_request、delete_sheet_request、update_range_request 等。

        Returns:
            BatchUpdateResponse: 包含 data。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。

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
            **fields (Unpack[GetSheetPropertiesBody]): GetSheetPropertiesBody 定义的关键字参数。
                doc_id: 必填。在线表格的docid，协议字段 docid。

        Returns:
            GetSheetPropertiesResponse: 包含 properties。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。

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
            **fields (Unpack[GetSheetRangeDataBody]): GetSheetRangeDataBody 定义的关键字参数。
                doc_id: 必填。在线表格唯一标识，协议字段 docid。
                sheet_id: 必填。工作表ID，工作表的唯一标识。
                range: 必填。查询的范围，格式遵循。

        Returns:
            GetSheetRangeDataResponse: 包含 data。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。

        Notes:
            https://developer.work.weixin.qq.com/document/path/97661
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/wedoc/spreadsheet/get_sheet_range_data",
            json=self._checked_body(GetSheetRangeDataBody, fields),
            result_processor=response_parser(GetSheetRangeDataResponse),
        )
