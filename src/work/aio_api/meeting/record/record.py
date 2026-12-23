# Generated from src/work/api/meeting/record/record.py by tools/generate_aio_api.py.
"""企业微信会议录制接口."""

from typing_extensions import Unpack

from .....core.models import StatusResponse
from .....core.responses import response_parser
from ....models.meeting.record.record import (
    DeleteBody,
    DeleteFileBody,
    GetFileBody,
    GetFileListBody,
    GetFileListResponse,
    GetFileResponse,
    GetStatisticsBody,
    GetStatisticsResponse,
    ListBody,
    ListResponse,
    UpdateSharingConfigBody,
)
from ... import WorkAPI


class RecordAPI(WorkAPI):
    """企业微信会议录制接口."""

    async def delete(self, **fields: Unpack[DeleteBody]) -> StatusResponse:
        """接口英文名：delete.

        该接口用于删除会议录制。

        仅已配置在会议可调用列表中的自建应用可调用。

        Args:
            **fields (Unpack[DeleteBody]): 必填参数为 meeting_record_id、meeting_id。按 DeleteBody 的 Python 字段名传参，嵌套字典使用微信协议字段名。

        Returns:
            StatusResponse: 微信返回的操作状态，包含错误码和状态说明。

        Notes:
            https://developer.work.weixin.qq.com/document/path/98206
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/meeting/record/delete",
            json=self._checked_body(DeleteBody, fields),
            unsupported=("customized", "third-party"),
            result_processor=response_parser(StatusResponse),
        )

    async def delete_file(self, **fields: Unpack[DeleteFileBody]) -> StatusResponse:
        """接口英文名：delete_file.

        该接口用于删除单个录制文件。

        仅已配置在会议可调用列表中的自建应用可调用。

        Args:
            **fields (Unpack[DeleteFileBody]): 必填参数为 record_file_id、meeting_id。按 DeleteFileBody 的 Python 字段名传参，嵌套字典使用微信协议字段名。

        Returns:
            StatusResponse: 微信返回的操作状态，包含错误码和状态说明。

        Notes:
            https://developer.work.weixin.qq.com/document/path/98207
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/meeting/record/delete_file",
            json=self._checked_body(DeleteFileBody, fields),
            unsupported=("customized", "third-party"),
            result_processor=response_parser(StatusResponse),
        )

    async def get_file(self, **fields: Unpack[GetFileBody]) -> GetFileResponse:
        """接口英文名：get_file.

        该接口用于获取单个录制文件详情。

        仅已配置在会议可调用列表中的自建应用可调用。

        Args:
            **fields (Unpack[GetFileBody]): 必填参数为 record_file_id、meeting_id。按 GetFileBody 的 Python 字段名传参，嵌套字典使用微信协议字段名。

        Returns:
            GetFileResponse: 包含 record_file_id、meeting_id、meeting_code、view_address 等业务字段。

        Notes:
            https://developer.work.weixin.qq.com/document/path/98205
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/meeting/record/get_file",
            json=self._checked_body(GetFileBody, fields),
            unsupported=("customized", "third-party"),
            result_processor=self._downloads(
                response_parser(GetFileResponse), "audio_address", "download_address"
            ),
        )

    async def get_file_list(
        self, **fields: Unpack[GetFileListBody]
    ) -> GetFileListResponse:
        """接口英文名：get_file_list.

        该接口用于获取会议录制地址。

        仅已配置在会议可调用列表中的自建应用可调用。

        Args:
            **fields (Unpack[GetFileListBody]): 必填参数为 meeting_record_id、meeting_id。按 GetFileListBody 的 Python 字段名传参，嵌套字典使用微信协议字段名。

        Returns:
            GetFileListResponse: 包含 meeting_record_id、meeting_id、meeting_code、title 等业务字段。

        Notes:
            https://developer.work.weixin.qq.com/document/path/98196
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/meeting/record/get_file_list",
            json=self._checked_body(GetFileListBody, fields),
            unsupported=("customized", "third-party"),
            result_processor=self._downloads(
                response_parser(GetFileListResponse),
                "audio_address",
                "download_address",
            ),
        )

    async def get_statistics(
        self, **fields: Unpack[GetStatisticsBody]
    ) -> GetStatisticsResponse:
        """接口英文名：get_statistics.

        该接口用于获取录制文件访问统计。

        仅已配置在会议可调用列表中的自建应用可调用。

        Args:
            **fields (Unpack[GetStatisticsBody]): 必填参数为 meeting_record_id。按 GetStatisticsBody 的 Python 字段名传参，嵌套字典使用微信协议字段名。

        Returns:
            GetStatisticsResponse: 包含 summaries。

        Notes:
            https://developer.work.weixin.qq.com/document/path/98209
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/meeting/record/get_statistics",
            json=self._checked_body(GetStatisticsBody, fields),
            unsupported=("customized", "third-party"),
            result_processor=response_parser(GetStatisticsResponse),
        )

    async def list(self, **fields: Unpack[ListBody]) -> ListResponse:
        """接口英文名：list.

        该接口用于获取会议录制列表。

        仅已配置在会议可调用列表中的自建应用可调用。

        Args:
            **fields (Unpack[ListBody]): 必填参数为 start_time、end_time。按 ListBody 的 Python 字段名传参，嵌套字典使用微信协议字段名。

        Returns:
            ListResponse: 包含 record_meetings。

        Notes:
            https://developer.work.weixin.qq.com/document/path/98192
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/meeting/record/list",
            json=self._checked_body(ListBody, fields),
            unsupported=("customized", "third-party"),
            result_processor=response_parser(ListResponse),
        )

    async def update_sharing_config(
        self, **fields: Unpack[UpdateSharingConfigBody]
    ) -> StatusResponse:
        """接口英文名：update_sharing_config.

        该接口用于修改会议录制共享设置。

        仅已配置在会议可调用列表中的自建应用可调用。

        Args:
            **fields (Unpack[UpdateSharingConfigBody]): 必填参数为 meeting_record_id、meeting_id。按 UpdateSharingConfigBody 的 Python 字段名传参，嵌套字典使用微信协议字段名。

        Returns:
            StatusResponse: 微信返回的操作状态，包含错误码和状态说明。

        Notes:
            https://developer.work.weixin.qq.com/document/path/98208
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/meeting/record/update_sharing_config",
            json=self._checked_body(UpdateSharingConfigBody, fields),
            unsupported=("customized", "third-party"),
            result_processor=response_parser(StatusResponse),
        )
