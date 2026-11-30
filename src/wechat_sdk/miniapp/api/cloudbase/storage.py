from typing import Any, List

from wechat_sdk.core.request import JSON, validate_request
from wechat_sdk.core.responses import (
    AccountResponse,
    account_response_parser,
)
from wechat_sdk.miniapp.base_api import MiniAppAPI
from wechat_sdk.miniapp.models.cloudbase.storage import (
    DeleteTcbCloudFileRequest,
    DeleteTcbCloudFileResponse,
    GetDownloadTcbFileLinkRequest,
    GetDownLoadTcbFileLinkResponse,
    GetUploadTcbFileLinkRequest,
    GetUploadTcbFileLinkResponse,
)


class StorageAPI(MiniAppAPI):
    DOWNLOAD_HOSTS = ("tcb.qcloud.la",)
    DOWNLOAD_SUBDOMAINS = ("tcb.qcloud.la",)

    @validate_request
    def deletetcbcloudfile(
        self, env: str, fileid_list: List[Any]
    ) -> AccountResponse[DeleteTcbCloudFileResponse]:
        """接口英文名：deleteTcbCloudFile

        该接口用于删除文件。

        :param env: 云环境ID。
        :type env: str
        :param fileid_list: 文件 ID 列表。
        :type fileid_list: List[Any]
        :returns: DeleteTcbCloudFileResponse 对象中的 delete_list 表示文件列表。仅返回操作状态时为 StatusResponse。
        :rtype: AccountResponse[DeleteTcbCloudFileResponse]

        适用账号：获得授权的第三方平台。
        调用凭据：access_token 或 authorizer_access_token。
        官方页面：https://developers.weixin.qq.com/miniprogram/dev/server/API/cloudbase/storage/api_deletetcbcloudfile.html
        Markdown：https://developers.weixin.qq.com/miniprogram/dev/server/API/cloudbase/storage/api_deletetcbcloudfile.md
        """
        return self._request(
            "POST",
            "/tcb/batchdeletefile",
            json=DeleteTcbCloudFileRequest(
                env=env, fileid_list=fileid_list
            ).to_payload(),
            result_processor=account_response_parser(DeleteTcbCloudFileResponse),
        )

    @validate_request
    def getdownloadtcbfilelink(
        self, env: str, file_list: List[JSON]
    ) -> AccountResponse[GetDownLoadTcbFileLinkResponse]:
        """接口英文名：getDownloadTcbFileLink

        该接口用于获取文件下载链接。

        :param env: 环境id。
        :type env: str
        :param file_list: 文件列表。
            每个元素使用以下字段。

            - fileid（str，文件id）
            - max_age（数值，下载链接有效期）

        :type file_list: List[JSON]
        :returns: GetDownLoadTcbFileLinkResponse 对象中的 file_list 表示文件列表。仅返回操作状态时为 StatusResponse。
        :rtype: AccountResponse[GetDownLoadTcbFileLinkResponse]

        适用账号：获得授权的第三方平台。
        调用凭据：access_token 或 authorizer_access_token。
        官方页面：https://developers.weixin.qq.com/miniprogram/dev/server/API/cloudbase/storage/api_getdownloadtcbfilelink.html
        Markdown：https://developers.weixin.qq.com/miniprogram/dev/server/API/cloudbase/storage/api_getdownloadtcbfilelink.md
        """
        return self._request(
            "POST",
            "/tcb/batchdownloadfile",
            json=GetDownloadTcbFileLinkRequest(
                env=env, file_list=file_list
            ).to_payload(),
            result_processor=self._with_download_urls(
                account_response_parser(GetDownLoadTcbFileLinkResponse),
                "file_list.download_url",
            ),
        )

    @validate_request
    def getuploadtcbfilelink(
        self, env: str, path: str
    ) -> AccountResponse[GetUploadTcbFileLinkResponse]:
        """接口英文名：getUploadTcbFileLink

        该接口用于获取文件上传链接。

        :param env: 云环境ID。
        :type env: str
        :param path: 上传路径。
        :type path: str
        :returns: GetUploadTcbFileLinkResponse 对象，包含 url、token、authorization、file_id 等字段。仅返回操作状态时为 StatusResponse。
        :rtype: AccountResponse[GetUploadTcbFileLinkResponse]

        适用账号：获得授权的第三方平台。
        调用凭据：access_token 或 authorizer_access_token。
        官方页面：https://developers.weixin.qq.com/miniprogram/dev/server/API/cloudbase/storage/api_getuploadtcbfilelink.html
        Markdown：https://developers.weixin.qq.com/miniprogram/dev/server/API/cloudbase/storage/api_getuploadtcbfilelink.md
        """
        return self._request(
            "POST",
            "/tcb/uploadfile",
            json=GetUploadTcbFileLinkRequest(env=env, path=path).to_payload(),
            result_processor=account_response_parser(GetUploadTcbFileLinkResponse),
        )
