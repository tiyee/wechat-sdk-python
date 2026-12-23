# Generated from src/work/api/oa/journal.py by tools/generate_aio_api.py.
"""企业微信办公汇报接口."""

from typing_extensions import Unpack

from ....core.responses import response_parser
from ...models.oa.journal import (
    DownloadWeDriveFileBody,
    DownloadWeDriveFileResponse,
    GetRecordDetailBody,
    GetRecordDetailResponse,
    GetRecordListBody,
    GetRecordListResponse,
    GetStatListBody,
    GetStatListResponse,
)
from .. import WorkAPI


class JournalAPI(WorkAPI):
    """企业微信办公汇报接口."""

    async def download_we_drive_file(
        self, **fields: Unpack[DownloadWeDriveFileBody]
    ) -> DownloadWeDriveFileResponse:
        """接口英文名：download_wedrive_file.

        该接口用于下载微盘文件。

        代开发应用、第三方应用暂不支持此接口。

        Args:
            **fields (Unpack[DownloadWeDriveFileBody]): 必填参数为 journal_uuid、file_id。按 DownloadWeDriveFileBody 的 Python 字段名传参，嵌套字典使用微信协议字段名。

        Returns:
            DownloadWeDriveFileResponse: 包含 download_url、cookie_name、cookie_value。

        Notes:
            https://developer.work.weixin.qq.com/document/path/98021
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/oa/journal/download_wedrive_file",
            json=self._checked_body(DownloadWeDriveFileBody, fields),
            unsupported=("customized", "third-party"),
            result_processor=self._downloads(
                response_parser(DownloadWeDriveFileResponse), "download_url"
            ),
        )

    async def get_record_detail(
        self, **fields: Unpack[GetRecordDetailBody]
    ) -> GetRecordDetailResponse:
        """接口英文名：get_record_detail.

        该接口用于获取汇报记录详情。

        代开发应用、第三方应用暂不支持此接口。

        Args:
            **fields (Unpack[GetRecordDetailBody]): 必填参数为 journal_uuid。按 GetRecordDetailBody 的 Python 字段名传参，嵌套字典使用微信协议字段名。

        Returns:
            GetRecordDetailResponse: 包含 info。

        Notes:
            https://developer.work.weixin.qq.com/document/path/93394
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/oa/journal/get_record_detail",
            json=self._checked_body(GetRecordDetailBody, fields),
            unsupported=("customized", "third-party"),
            result_processor=response_parser(GetRecordDetailResponse),
        )

    async def get_record_list(
        self, **fields: Unpack[GetRecordListBody]
    ) -> GetRecordListResponse:
        """接口英文名：get_record_list.

        该接口用于批量获取汇报记录单号。

        代开发应用、第三方应用暂不支持此接口。

        Args:
            **fields (Unpack[GetRecordListBody]): 必填参数为 start_time、end_time、cursor、limit。按 GetRecordListBody 的 Python 字段名传参，嵌套字典使用微信协议字段名。

        Returns:
            GetRecordListResponse: 包含 journal_uuid_list、next_cursor、end_flag。

        Notes:
            https://developer.work.weixin.qq.com/document/path/93393
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/oa/journal/get_record_list",
            json=self._checked_body(GetRecordListBody, fields),
            unsupported=("customized", "third-party"),
            result_processor=response_parser(GetRecordListResponse),
        )

    async def get_stat_list(
        self, **fields: Unpack[GetStatListBody]
    ) -> GetStatListResponse:
        """接口英文名：get_stat_list.

        该接口用于获取汇报统计数据。

        代开发应用、第三方应用暂不支持此接口。

        Args:
            **fields (Unpack[GetStatListBody]): 必填参数为 template_id、start_time、end_time。按 GetStatListBody 的 Python 字段名传参，嵌套字典使用微信协议字段名。

        Returns:
            GetStatListResponse: 包含 stat_list。

        Notes:
            https://developer.work.weixin.qq.com/document/path/93395
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/oa/journal/get_stat_list",
            json=self._checked_body(GetStatListBody, fields),
            unsupported=("customized", "third-party"),
            result_processor=response_parser(GetStatListResponse),
        )

    download_wedrive_file = download_we_drive_file
