# Generated from src/work/api/oa/journal.py by tools/generate_aio_api.py.
from typing_extensions import Unpack

from wechat_sdk.core.responses import response_parser
from wechat_sdk.work.aio_api import WorkAPI
from wechat_sdk.work.models.oa.journal import (
    DownloadWeDriveFileBody,
    DownloadWeDriveFileResponse,
    GetRecordDetailBody,
    GetRecordDetailResponse,
    GetRecordListBody,
    GetRecordListResponse,
    GetStatListBody,
    GetStatListResponse,
)


class JournalAPI(WorkAPI):
    async def download_we_drive_file(
        self, **fields: Unpack[DownloadWeDriveFileBody]
    ) -> DownloadWeDriveFileResponse:
        """接口英文名：download_wedrive_file

        该接口用于下载微盘文件。

        代开发应用、第三方应用暂不支持此接口。

        :param fields: 已声明的关键字参数使用蛇形命名，嵌套字典使用微信协议字段名。
        :type fields: Unpack[DownloadWeDriveFileBody]
        :returns: DownloadWeDriveFileResponse 对象，保留微信返回的业务字段。
        :rtype: DownloadWeDriveFileResponse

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
        """接口英文名：get_record_detail

        该接口用于获取汇报记录详情。

        代开发应用、第三方应用暂不支持此接口。

        :param fields: 已声明的关键字参数使用蛇形命名，嵌套字典使用微信协议字段名。
        :type fields: Unpack[GetRecordDetailBody]
        :returns: GetRecordDetailResponse 对象，保留微信返回的业务字段。
        :rtype: GetRecordDetailResponse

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
        """接口英文名：get_record_list

        该接口用于批量获取汇报记录单号。

        代开发应用、第三方应用暂不支持此接口。

        :param fields: 已声明的关键字参数使用蛇形命名，嵌套字典使用微信协议字段名。
        :type fields: Unpack[GetRecordListBody]
        :returns: GetRecordListResponse 对象，保留微信返回的业务字段。
        :rtype: GetRecordListResponse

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
        """接口英文名：get_stat_list

        该接口用于获取汇报统计数据。

        代开发应用、第三方应用暂不支持此接口。

        :param fields: 已声明的关键字参数使用蛇形命名，嵌套字典使用微信协议字段名。
        :type fields: Unpack[GetStatListBody]
        :returns: GetStatListResponse 对象，保留微信返回的业务字段。
        :rtype: GetStatListResponse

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
