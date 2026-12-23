# Generated from src/miniapp/api/cloud_base/storage.py by tools/generate_aio_api.py.
"""小程序云开发云存储接口."""

from typing import Any, List

from ....core.request import JSON, renamed_keywords, validate_request
from ....core.responses import response_parser
from ...models.cloud_base.storage import (
    DeleteTcbCloudFileRequest,
    DeleteTcbCloudFileResponse,
    GetDownloadTcbFileLinkRequest,
    GetDownloadTcbFileLinkResponse,
    GetUploadTcbFileLinkRequest,
    GetUploadTcbFileLinkResponse,
)
from .._base import MiniAppAPI


class StorageAPI(MiniAppAPI):
    """小程序云开发云存储接口.

    Attributes:
        DOWNLOAD_HOSTS: 允许下载的主机名。
        DOWNLOAD_SUBDOMAINS: 允许下载的子域后缀。
    """

    DOWNLOAD_HOSTS = ("tcb.qcloud.la",)
    DOWNLOAD_SUBDOMAINS = ("tcb.qcloud.la",)

    @renamed_keywords(fileid_list="file_id_list")
    @validate_request
    async def delete_tcb_cloud_file(
        self, env: str, file_id_list: List[Any]
    ) -> DeleteTcbCloudFileResponse:
        """接口英文名：deleteTcbCloudFile.

        该接口用于删除文件。

        Args:
            env (str): 云环境ID。
            file_id_list (List[Any]): 文件 ID 列表。

        Returns:
            DeleteTcbCloudFileResponse: delete_list 表示文件列表。

        Notes:
            适用账号：获得授权的第三方平台。
            调用凭据：access_token 或 authorizer_access_token。
            官方页面：https://developers.weixin.qq.com/miniprogram/dev/server/API/cloudbase/storage/api_deletetcbcloudfile.html
            Markdown：https://developers.weixin.qq.com/miniprogram/dev/server/API/cloudbase/storage/api_deletetcbcloudfile.md
        """
        return await self._arequest(
            "POST",
            "/tcb/batchdeletefile",
            json=DeleteTcbCloudFileRequest(
                env=env, fileid_list=file_id_list
            ).to_payload(),
            result_processor=response_parser(DeleteTcbCloudFileResponse),
        )

    @validate_request
    async def get_download_tcb_file_link(
        self, env: str, file_list: List[JSON]
    ) -> GetDownloadTcbFileLinkResponse:
        """接口英文名：getDownloadTcbFileLink.

        该接口用于获取文件下载链接。

        Args:
            env (str): 环境id。
            file_list (List[JSON]): 文件列表。
                每个元素使用以下字段。

                - fileid（str，文件id）
                - max_age（数值，下载链接有效期）

        Returns:
            GetDownloadTcbFileLinkResponse: file_list 表示文件列表。

        Notes:
            适用账号：获得授权的第三方平台。
            调用凭据：access_token 或 authorizer_access_token。
            官方页面：https://developers.weixin.qq.com/miniprogram/dev/server/API/cloudbase/storage/api_getdownloadtcbfilelink.html
            Markdown：https://developers.weixin.qq.com/miniprogram/dev/server/API/cloudbase/storage/api_getdownloadtcbfilelink.md
        """
        return await self._arequest(
            "POST",
            "/tcb/batchdownloadfile",
            json=GetDownloadTcbFileLinkRequest(
                env=env, file_list=file_list
            ).to_payload(),
            result_processor=self._with_download_urls(
                response_parser(GetDownloadTcbFileLinkResponse),
                "file_list.download_url",
            ),
        )

    @validate_request
    async def get_upload_tcb_file_link(
        self, env: str, path: str
    ) -> GetUploadTcbFileLinkResponse:
        """接口英文名：getUploadTcbFileLink.

        该接口用于获取文件上传链接。

        Args:
            env (str): 云环境ID。
            path (str): 上传路径。

        Returns:
            GetUploadTcbFileLinkResponse: 包含 url、token、authorization、file_id 等字段。

        Notes:
            适用账号：获得授权的第三方平台。
            调用凭据：access_token 或 authorizer_access_token。
            官方页面：https://developers.weixin.qq.com/miniprogram/dev/server/API/cloudbase/storage/api_getuploadtcbfilelink.html
            Markdown：https://developers.weixin.qq.com/miniprogram/dev/server/API/cloudbase/storage/api_getuploadtcbfilelink.md
        """
        return await self._arequest(
            "POST",
            "/tcb/uploadfile",
            json=GetUploadTcbFileLinkRequest(env=env, path=path).to_payload(),
            result_processor=response_parser(GetUploadTcbFileLinkResponse),
        )
