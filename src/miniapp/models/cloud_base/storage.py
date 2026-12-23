"""小程序云开发云存储的数据模型."""

from typing import List, Optional

from pydantic import Field

from ....core.models import (
    BaseRequest,
    BaseResponse,
    JSONNumber,
    JSONValue,
    RequestFields,
    RequestObject,
)
from ....core.models import StatusResponse as StatusResponse


class FileListFields(RequestFields, total=False):
    """文件条目.

    Attributes:
        fileid: 文件 ID。
        max_age: 下载链接有效期。
    """

    fileid: Optional[str]
    max_age: Optional[JSONNumber]


class DeleteTcbCloudFileDeleteList(BaseResponse):
    """文件条目.

    Attributes:
        file_id: 文件id。协议字段为 fileid。
        status: 状态。
        err_msg: 错误信息。协议字段为 errmsg。
    """

    file_id: Optional[str] = Field(None, alias="fileid", description="文件id")
    status: Optional[int] = Field(None, description="状态")
    err_msg: Optional[str] = Field(None, alias="errmsg", description="错误信息")


class DeleteTcbCloudFileResponse(BaseResponse):
    """删除文件的响应数据.

    Attributes:
        delete_list: 文件列表。
    """

    delete_list: Optional[list[DeleteTcbCloudFileDeleteList]] = Field(
        None, description="文件列表"
    )


class GetDownloadTcbFileLinkFileList(BaseResponse):
    """文件条目.

    Attributes:
        file_id: 文件ID。协议字段为 fileid。
        download_url: 下载链接。
        status: 状态码。
        err_msg: 该文件错误信息。协议字段为 errmsg。
    """

    file_id: Optional[str] = Field(None, alias="fileid", description="文件ID")
    download_url: Optional[str] = Field(None, description="下载链接")
    status: Optional[int] = Field(None, description="状态码")
    err_msg: Optional[str] = Field(None, alias="errmsg", description="该文件错误信息")


class GetDownloadTcbFileLinkResponse(BaseResponse):
    """获取文件下载链接的响应数据.

    Attributes:
        file_list: 文件列表。
    """

    file_list: Optional[list[GetDownloadTcbFileLinkFileList]] = Field(
        None, description="文件列表"
    )


class GetUploadTcbFileLinkResponse(BaseResponse):
    """获取文件上传链接的响应数据.

    Attributes:
        url: 上传url。
        token: 临时访问令牌。
        authorization: 上传授权凭据。
        file_id: 文件ID。
        cos_file_id: cos文件ID。
    """

    url: Optional[str] = Field(None, description="上传url")
    token: Optional[str] = Field(None, description="临时访问令牌")
    authorization: Optional[str] = Field(None, description="上传授权凭据")
    file_id: Optional[str] = Field(None, description="文件ID")
    cos_file_id: Optional[str] = Field(None, description="cos文件ID")


class DeleteTcbCloudFileRequest(BaseRequest):
    """删除文件的请求参数.

    Attributes:
        env: 云环境ID。
        file_id_list: 文件 ID 列表。协议字段为 fileid_list。
    """

    env: str = Field(description="云环境ID。")
    file_id_list: List[JSONValue] = Field(
        alias="fileid_list", description="文件 ID 列表。"
    )


class GetDownloadTcbFileLinkRequest(BaseRequest):
    """获取文件下载链接的请求参数.

    Attributes:
        env: 环境id。
        file_list: 文件列表。
    """

    env: str = Field(description="环境id。")
    file_list: List[RequestObject[FileListFields]] = Field(description="文件列表。")


class GetUploadTcbFileLinkRequest(BaseRequest):
    """获取文件上传链接的请求参数.

    Attributes:
        env: 云环境ID。
        path: 上传路径。
    """

    env: str = Field(description="云环境ID。")
    path: str = Field(description="上传路径。")
