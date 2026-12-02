# Generated from src/work/api/meeting/record/record.py by tools/generate_aio_api.py.
from typing_extensions import Unpack

from wechat_sdk.core.models import StatusResponse
from wechat_sdk.core.responses import response_parser
from wechat_sdk.work.aio_api import WorkAPI
from wechat_sdk.work.aio_api.meeting.record.transcript import TranscriptAPI
from wechat_sdk.work.models.meeting.record.record import (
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


class RecordAPI(WorkAPI):
    def __init__(self, client):
        super().__init__(client)
        self.transcript = TranscriptAPI(client)

    async def delete(self, **fields: Unpack[DeleteBody]) -> StatusResponse:
        """接口英文名：delete

        该接口用于删除会议录制。

        仅已配置在会议可调用列表中的自建应用可调用。

        :param fields: 已声明的关键字参数使用蛇形命名，嵌套字典使用微信协议字段名。
        :type fields: Unpack[DeleteBody]
        :returns: StatusResponse 对象，保留微信返回的业务字段。
        :rtype: StatusResponse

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
        """接口英文名：delete_file

        该接口用于删除单个录制文件。

        仅已配置在会议可调用列表中的自建应用可调用。

        :param fields: 已声明的关键字参数使用蛇形命名，嵌套字典使用微信协议字段名。
        :type fields: Unpack[DeleteFileBody]
        :returns: StatusResponse 对象，保留微信返回的业务字段。
        :rtype: StatusResponse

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
        """接口英文名：get_file

        该接口用于获取单个录制文件详情。

        仅已配置在会议可调用列表中的自建应用可调用。

        :param fields: 已声明的关键字参数使用蛇形命名，嵌套字典使用微信协议字段名。
        :type fields: Unpack[GetFileBody]
        :returns: GetFileResponse 对象，保留微信返回的业务字段。
        :rtype: GetFileResponse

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
        """接口英文名：get_file_list

        该接口用于获取会议录制地址。

        仅已配置在会议可调用列表中的自建应用可调用。

        :param fields: 已声明的关键字参数使用蛇形命名，嵌套字典使用微信协议字段名。
        :type fields: Unpack[GetFileListBody]
        :returns: GetFileListResponse 对象，保留微信返回的业务字段。
        :rtype: GetFileListResponse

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
        """接口英文名：get_statistics

        该接口用于获取录制文件访问统计。

        仅已配置在会议可调用列表中的自建应用可调用。

        :param fields: 已声明的关键字参数使用蛇形命名，嵌套字典使用微信协议字段名。
        :type fields: Unpack[GetStatisticsBody]
        :returns: GetStatisticsResponse 对象，保留微信返回的业务字段。
        :rtype: GetStatisticsResponse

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
        """接口英文名：list

        该接口用于获取会议录制列表。

        仅已配置在会议可调用列表中的自建应用可调用。

        :param fields: 已声明的关键字参数使用蛇形命名，嵌套字典使用微信协议字段名。
        :type fields: Unpack[ListBody]
        :returns: ListResponse 对象，保留微信返回的业务字段。
        :rtype: ListResponse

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
        """接口英文名：update_sharing_config

        该接口用于修改会议录制共享设置。

        仅已配置在会议可调用列表中的自建应用可调用。

        :param fields: 已声明的关键字参数使用蛇形命名，嵌套字典使用微信协议字段名。
        :type fields: Unpack[UpdateSharingConfigBody]
        :returns: StatusResponse 对象，保留微信返回的业务字段。
        :rtype: StatusResponse

        https://developer.work.weixin.qq.com/document/path/98208
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/meeting/record/update_sharing_config",
            json=self._checked_body(UpdateSharingConfigBody, fields),
            unsupported=("customized", "third-party"),
            result_processor=response_parser(StatusResponse),
        )
