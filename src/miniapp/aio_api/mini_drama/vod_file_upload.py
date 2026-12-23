# Generated from src/miniapp/api/mini_drama/vod_file_upload.py by tools/generate_aio_api.py.
"""小程序短剧点播文件上传接口."""

from typing import List, Optional, Union

from ....core.request import JSON, File, fields, validate_request
from ....core.responses import response_parser
from ...models.mini_drama.vod_file_upload import (
    ApplyUploadRequest,
    ApplyUploadResponse,
    CommitUploadRequest,
    CommitUploadResponse,
    GetTaskRequest,
    GetTaskResponse,
    PullUploadRequest,
    PullUploadResponse,
    SingleFileUploadResponse,
    UploadPartResponse,
)
from .._base import MiniAppAPI


class VodFileUploadAPI(MiniAppAPI):
    """小程序短剧点播文件上传接口."""

    @validate_request
    async def apply_upload(
        self,
        media_name: str,
        media_type: str,
        *,
        cover_type: Optional[str] = None,
        source_context: Optional[str] = None,
    ) -> ApplyUploadResponse:
        """接口英文名：applyUpload.

        该接口用于申请分片上传。

        Args:
            media_name (str): 文件名，需按照“剧目名 - 对应剧集数”格式命名文件。
            media_type (str): 视频格式，支持：MP4，TS，MOV，MXF，MPG，FLV，WMV，AVI，M4V，F4V，MPEG，3GP，ASF，MKV。
            cover_type (Optional[str]): 封面图图片格式，支持：JPG、JPEG、PNG、BMP、TIFF、AI、CDR、EPS、TIF。
            source_context (Optional[str]): 来源上下文，会在上传完成事件中透传给开发者。

        Returns:
            ApplyUploadResponse: upload_id 表示本次分片上传的唯一标识。

        Notes:
            适用账号：以微信实际开通的业务权限为准。
            调用凭据：access_token 或 authorizer_access_token。
            官方页面：https://developers.weixin.qq.com/miniprogram/dev/server/API/minidrama/vod_fileupload/api_applyupload.html
            Markdown：https://developers.weixin.qq.com/miniprogram/dev/server/API/minidrama/vod_fileupload/api_applyupload.md
        """
        return await self._arequest(
            "POST",
            "/wxa/sec/vod/applyupload",
            json=ApplyUploadRequest(
                media_name=media_name,
                media_type=media_type,
                cover_type=cover_type,
                source_context=source_context,
            ).to_payload(),
            result_processor=response_parser(ApplyUploadResponse),
        )

    @validate_request
    async def commit_upload(
        self,
        upload_id: str,
        media_part_infos: List[JSON],
        *,
        cover_part_infos: Optional[Union[JSON, List[JSON]]] = None,
    ) -> CommitUploadResponse:
        """接口英文名：commitUpload.

        该接口用于确认上传。

        Args:
            upload_id (str): 一次分片上传的唯一标识，由申请分片上传接口返回。
            media_part_infos (List[JSON]): 本次分片上传中媒体文件每个分片的信息。

                - part_number（数值，分片编号）
                - etag（str，使用上传分片接口上传成功后返回的 etag 的值）
            cover_part_infos (Optional[Union[JSON, List[JSON]]]): 本次分片上传中封面图片文件每个分片的信息。

                - part_number（数值，分片编号）
                - etag（str，使用上传分片接口上传成功后返回的 etag 的值）

        Returns:
            CommitUploadResponse: media_id 表示媒体文件id。

        Notes:
            适用账号：以微信实际开通的业务权限为准。
            调用凭据：access_token 或 authorizer_access_token。
            官方页面：https://developers.weixin.qq.com/miniprogram/dev/server/API/minidrama/vod_fileupload/api_commitupload.html
            Markdown：https://developers.weixin.qq.com/miniprogram/dev/server/API/minidrama/vod_fileupload/api_commitupload.md
        """
        return await self._arequest(
            "POST",
            "/wxa/sec/vod/commitupload",
            json=CommitUploadRequest(
                upload_id=upload_id,
                media_part_infos=media_part_infos,
                cover_part_infos=cover_part_infos,
            ).to_payload(),
            result_processor=response_parser(CommitUploadResponse),
        )

    @validate_request
    async def get_task(self, task_id: int) -> GetTaskResponse:
        """接口英文名：getTask.

        该接口用于查询任务。

        Args:
            task_id (int): 任务id。

        Returns:
            GetTaskResponse: task_info 表示任务信息。

        Notes:
            适用账号：以微信实际开通的业务权限为准。
            调用凭据：access_token 或 authorizer_access_token。
            官方页面：https://developers.weixin.qq.com/miniprogram/dev/server/API/minidrama/vod_fileupload/api_gettask.html
            Markdown：https://developers.weixin.qq.com/miniprogram/dev/server/API/minidrama/vod_fileupload/api_gettask.md
        """
        return await self._arequest(
            "POST",
            "/wxa/sec/vod/gettask",
            json=GetTaskRequest(task_id=task_id).to_payload(),
            result_processor=response_parser(GetTaskResponse),
        )

    @validate_request
    async def pull_upload(
        self,
        media_name: str,
        media_url: str,
        *,
        cover_url: Optional[str] = None,
        source_context: Optional[str] = None,
    ) -> PullUploadResponse:
        """接口英文名：pullUpload.

        该接口用于拉取上传。

        Args:
            media_name (str): 文件名，需按照“剧目名 - 对应剧集数”格式命名文件。
            media_url (str): 视频 URL。
            cover_url (Optional[str]): 封面图URL。
            source_context (Optional[str]): 来源上下文，会在上传完成事件中透传给开发者。

        Returns:
            PullUploadResponse: task_id 表示拉取上传任务id。

        Notes:
            适用账号：以微信实际开通的业务权限为准。
            调用凭据：access_token 或 authorizer_access_token。
            官方页面：https://developers.weixin.qq.com/miniprogram/dev/server/API/minidrama/vod_fileupload/api_pullupload.html
            Markdown：https://developers.weixin.qq.com/miniprogram/dev/server/API/minidrama/vod_fileupload/api_pullupload.md
        """
        return await self._arequest(
            "POST",
            "/wxa/sec/vod/pullupload",
            json=PullUploadRequest(
                media_name=media_name,
                media_url=media_url,
                cover_url=cover_url,
                source_context=source_context,
            ).to_payload(),
            result_processor=response_parser(PullUploadResponse),
        )

    @validate_request
    async def single_file_upload(
        self,
        media_name: str,
        media_type: str,
        media_data: File,
        *,
        cover_type: Optional[str] = None,
        cover_data: Optional[File] = None,
        source_context: Optional[str] = None,
    ) -> SingleFileUploadResponse:
        """接口英文名：singleFileUpload.

        该接口用于上传单个短剧视频文件及其可选封面。

        Args:
            media_name (str): 文件名，需按照“剧目名 - 对应剧集数”格式命名文件。
            media_type (str): 视频格式，支持：MP4，TS，MOV，MXF，MPG，FLV，WMV，AVI，M4V，F4V，MPEG，3GP，ASF，MKV。
            media_data (File): 视频文件内容，二进制。
            cover_type (Optional[str]): 视频封面图格式，支持：JPG、JPEG、PNG、BMP、TIFF、AI、CDR、EPS、TIF。
            cover_data (Optional[File]): 视频封面图文件内容，二进制。
            source_context (Optional[str]): 来源上下文，会在上传完成事件中透传给开发者。

        Returns:
            SingleFileUploadResponse: media_id 表示媒体文件id。

        Notes:
            适用账号：以微信实际开通的业务权限为准。
            调用凭据：access_token 或 authorizer_access_token。
            官方页面：https://developers.weixin.qq.com/miniprogram/dev/server/API/minidrama/vod_fileupload/api_singlefileupload.html
            Markdown：https://developers.weixin.qq.com/miniprogram/dev/server/API/minidrama/vod_fileupload/api_singlefileupload.md
        """
        return await self._multipart(
            "/wxa/sec/vod/singlefileupload",
            fields(media_data=media_data, cover_data=cover_data),
            fields(
                media_name=media_name,
                media_type=media_type,
                cover_type=cover_type,
                source_context=source_context,
            ),
            {},
            result_processor=response_parser(SingleFileUploadResponse),
        )

    @validate_request
    async def upload_part(
        self, upload_id: str, part_number: int, resource_type: int, data: File
    ) -> UploadPartResponse:
        """接口英文名：uploadPart.

        该接口用于上传指定短剧媒资文件的分片。

        Args:
            upload_id (str): 一次分片上传的唯一标识，由申请分片上传接口返回。
            part_number (int): 本次上传的分片的编号，范围在 1 - 100。
            resource_type (int): 指定该分片属于视频还是图片的枚举值：1. 视频，2. 图片。
            data (File): 文件内容分片，二进制。

        Returns:
            UploadPartResponse: etag 表示根据分片内容生成的标识。

        Notes:
            适用账号：以微信实际开通的业务权限为准。
            调用凭据：access_token 或 authorizer_access_token。
            官方页面：https://developers.weixin.qq.com/miniprogram/dev/server/API/minidrama/vod_fileupload/api_uploadpart.html
            Markdown：https://developers.weixin.qq.com/miniprogram/dev/server/API/minidrama/vod_fileupload/api_uploadpart.md
        """
        return await self._multipart(
            "/wxa/sec/vod/uploadpart",
            fields(data=data),
            fields(
                upload_id=upload_id,
                part_number=part_number,
                resource_type=resource_type,
            ),
            {},
            result_processor=response_parser(UploadPartResponse),
        )
