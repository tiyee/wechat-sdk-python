from typing import List, Optional, Union

from wechat_sdk.core.request import JSON, File, fields, validate_request
from wechat_sdk.core.responses import (
    AccountResponse,
    account_response_parser,
)
from wechat_sdk.miniapp.base_api import MiniAppAPI
from wechat_sdk.miniapp.models.minidrama.vod_fileupload import (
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


class VodFileuploadAPI(MiniAppAPI):
    @validate_request
    def applyupload(
        self,
        media_name: str,
        media_type: str,
        *,
        cover_type: Optional[str] = None,
        source_context: Optional[str] = None,
    ) -> AccountResponse[ApplyUploadResponse]:
        """接口英文名：applyUpload

        该接口用于申请分片上传。

        :param media_name: 文件名，需按照“剧目名 - 对应剧集数”格式命名文件。
        :type media_name: str
        :param media_type: 视频格式，支持：MP4，TS，MOV，MXF，MPG，FLV，WMV，AVI，M4V，F4V，MPEG，3GP，ASF，MKV。
        :type media_type: str
        :param cover_type: 封面图图片格式，支持：JPG、JPEG、PNG、BMP、TIFF、AI、CDR、EPS、TIF。
        :type cover_type: Optional[str]
        :param source_context: 来源上下文，会在上传完成事件中透传给开发者。
        :type source_context: Optional[str]
        :returns: ApplyUploadResponse 对象中的 upload_id 表示本次分片上传的唯一标识。仅返回操作状态时为 StatusResponse。
        :rtype: AccountResponse[ApplyUploadResponse]

        适用账号：以微信实际开通的业务权限为准。
        调用凭据：access_token 或 authorizer_access_token。
        官方页面：https://developers.weixin.qq.com/miniprogram/dev/server/API/minidrama/vod_fileupload/api_applyupload.html
        Markdown：https://developers.weixin.qq.com/miniprogram/dev/server/API/minidrama/vod_fileupload/api_applyupload.md
        """
        return self._request(
            "POST",
            "/wxa/sec/vod/applyupload",
            json=ApplyUploadRequest(
                media_name=media_name,
                media_type=media_type,
                cover_type=cover_type,
                source_context=source_context,
            ).to_payload(),
            result_processor=account_response_parser(ApplyUploadResponse),
        )

    @validate_request
    def commitupload(
        self,
        upload_id: str,
        media_part_infos: List[JSON],
        *,
        cover_part_infos: Optional[Union[JSON, List[JSON]]] = None,
    ) -> AccountResponse[CommitUploadResponse]:
        """接口英文名：commitUpload

        该接口用于确认上传。

        :param upload_id: 一次分片上传的唯一标识，由申请分片上传接口返回。
        :type upload_id: str
        :param media_part_infos: 本次分片上传中媒体文件每个分片的信息。

            - part_number（数值，分片编号）
            - etag（str，使用上传分片接口上传成功后返回的 etag 的值）

        :type media_part_infos: List[JSON]
        :param cover_part_infos: 本次分片上传中封面图片文件每个分片的信息。

            - part_number（数值，分片编号）
            - etag（str，使用上传分片接口上传成功后返回的 etag 的值）

        :type cover_part_infos: Optional[Union[JSON, List[JSON]]]
        :returns: CommitUploadResponse 对象中的 media_id 表示媒体文件id。仅返回操作状态时为 StatusResponse。
        :rtype: AccountResponse[CommitUploadResponse]

        适用账号：以微信实际开通的业务权限为准。
        调用凭据：access_token 或 authorizer_access_token。
        官方页面：https://developers.weixin.qq.com/miniprogram/dev/server/API/minidrama/vod_fileupload/api_commitupload.html
        Markdown：https://developers.weixin.qq.com/miniprogram/dev/server/API/minidrama/vod_fileupload/api_commitupload.md
        """
        return self._request(
            "POST",
            "/wxa/sec/vod/commitupload",
            json=CommitUploadRequest(
                upload_id=upload_id,
                media_part_infos=media_part_infos,
                cover_part_infos=cover_part_infos,
            ).to_payload(),
            result_processor=account_response_parser(CommitUploadResponse),
        )

    @validate_request
    def gettask(self, task_id: int) -> AccountResponse[GetTaskResponse]:
        """接口英文名：getTask

        该接口用于查询任务。

        :param task_id: 任务id。
        :type task_id: int
        :returns: GetTaskResponse 对象中的 task_info 表示任务信息。仅返回操作状态时为 StatusResponse。
        :rtype: AccountResponse[GetTaskResponse]

        适用账号：以微信实际开通的业务权限为准。
        调用凭据：access_token 或 authorizer_access_token。
        官方页面：https://developers.weixin.qq.com/miniprogram/dev/server/API/minidrama/vod_fileupload/api_gettask.html
        Markdown：https://developers.weixin.qq.com/miniprogram/dev/server/API/minidrama/vod_fileupload/api_gettask.md
        """
        return self._request(
            "POST",
            "/wxa/sec/vod/gettask",
            json=GetTaskRequest(task_id=task_id).to_payload(),
            result_processor=account_response_parser(GetTaskResponse),
        )

    @validate_request
    def pullupload(
        self,
        media_name: str,
        media_url: str,
        *,
        cover_url: Optional[str] = None,
        source_context: Optional[str] = None,
    ) -> AccountResponse[PullUploadResponse]:
        """接口英文名：pullUpload

        该接口用于拉取上传。

        :param media_name: 文件名，需按照“剧目名 - 对应剧集数”格式命名文件。
        :type media_name: str
        :param media_url: 视频 URL。
        :type media_url: str
        :param cover_url: 封面图URL。
        :type cover_url: Optional[str]
        :param source_context: 来源上下文，会在上传完成事件中透传给开发者。
        :type source_context: Optional[str]
        :returns: PullUploadResponse 对象中的 task_id 表示拉取上传任务id。仅返回操作状态时为 StatusResponse。
        :rtype: AccountResponse[PullUploadResponse]

        适用账号：以微信实际开通的业务权限为准。
        调用凭据：access_token 或 authorizer_access_token。
        官方页面：https://developers.weixin.qq.com/miniprogram/dev/server/API/minidrama/vod_fileupload/api_pullupload.html
        Markdown：https://developers.weixin.qq.com/miniprogram/dev/server/API/minidrama/vod_fileupload/api_pullupload.md
        """
        return self._request(
            "POST",
            "/wxa/sec/vod/pullupload",
            json=PullUploadRequest(
                media_name=media_name,
                media_url=media_url,
                cover_url=cover_url,
                source_context=source_context,
            ).to_payload(),
            result_processor=account_response_parser(PullUploadResponse),
        )

    @validate_request
    def singlefileupload(
        self,
        media_name: str,
        media_type: str,
        media_data: File,
        *,
        cover_type: Optional[str] = None,
        cover_data: Optional[File] = None,
        source_context: Optional[str] = None,
    ) -> AccountResponse[SingleFileUploadResponse]:
        """接口英文名：singleFileUpload

        该接口用于上传单个短剧视频文件及其可选封面。

        :param media_name: 文件名，需按照“剧目名 - 对应剧集数”格式命名文件。
        :type media_name: str
        :param media_type: 视频格式，支持：MP4，TS，MOV，MXF，MPG，FLV，WMV，AVI，M4V，F4V，MPEG，3GP，ASF，MKV。
        :type media_type: str
        :param media_data: 视频文件内容，二进制。
        :type media_data: File
        :param cover_type: 视频封面图格式，支持：JPG、JPEG、PNG、BMP、TIFF、AI、CDR、EPS、TIF。
        :type cover_type: Optional[str]
        :param cover_data: 视频封面图文件内容，二进制。
        :type cover_data: Optional[File]
        :param source_context: 来源上下文，会在上传完成事件中透传给开发者。
        :type source_context: Optional[str]
        :returns: SingleFileUploadResponse 对象中的 media_id 表示媒体文件id。仅返回操作状态时为 StatusResponse。
        :rtype: AccountResponse[SingleFileUploadResponse]

        适用账号：以微信实际开通的业务权限为准。
        调用凭据：access_token 或 authorizer_access_token。
        官方页面：https://developers.weixin.qq.com/miniprogram/dev/server/API/minidrama/vod_fileupload/api_singlefileupload.html
        Markdown：https://developers.weixin.qq.com/miniprogram/dev/server/API/minidrama/vod_fileupload/api_singlefileupload.md
        """
        return self._multipart(
            "/wxa/sec/vod/singlefileupload",
            fields(media_data=media_data, cover_data=cover_data),
            fields(
                media_name=media_name,
                media_type=media_type,
                cover_type=cover_type,
                source_context=source_context,
            ),
            {},
            result_processor=account_response_parser(SingleFileUploadResponse),
        )

    @validate_request
    def uploadpart(
        self, upload_id: str, part_number: int, resource_type: int, data: File
    ) -> AccountResponse[UploadPartResponse]:
        """接口英文名：uploadPart

        该接口用于上传指定短剧媒资文件的分片。

        :param upload_id: 一次分片上传的唯一标识，由申请分片上传接口返回。
        :type upload_id: str
        :param part_number: 本次上传的分片的编号，范围在 1 - 100。
        :type part_number: int
        :param resource_type: 指定该分片属于视频还是图片的枚举值：1. 视频，2. 图片。
        :type resource_type: int
        :param data: 文件内容分片，二进制。
        :type data: File
        :returns: UploadPartResponse 对象中的 etag 表示根据分片内容生成的标识。仅返回操作状态时为 StatusResponse。
        :rtype: AccountResponse[UploadPartResponse]

        适用账号：以微信实际开通的业务权限为准。
        调用凭据：access_token 或 authorizer_access_token。
        官方页面：https://developers.weixin.qq.com/miniprogram/dev/server/API/minidrama/vod_fileupload/api_uploadpart.html
        Markdown：https://developers.weixin.qq.com/miniprogram/dev/server/API/minidrama/vod_fileupload/api_uploadpart.md
        """
        return self._multipart(
            "/wxa/sec/vod/uploadpart",
            fields(data=data),
            fields(
                upload_id=upload_id,
                part_number=part_number,
                resource_type=resource_type,
            ),
            {},
            result_processor=account_response_parser(UploadPartResponse),
        )
