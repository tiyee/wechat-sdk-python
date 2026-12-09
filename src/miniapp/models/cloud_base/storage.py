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
    fileid: Optional[str]
    max_age: Optional[JSONNumber]


class DeleteTcbCloudFileDeleteList(BaseResponse):
    file_id: Optional[str] = Field(None, alias="fileid", description="文件id")
    status: Optional[int] = Field(None, description="状态")
    err_msg: Optional[str] = Field(None, alias="errmsg", description="错误信息")


class DeleteTcbCloudFileResponse(BaseResponse):
    delete_list: Optional[list[DeleteTcbCloudFileDeleteList]] = Field(
        None, description="文件列表"
    )


class GetDownloadTcbFileLinkFileList(BaseResponse):
    file_id: Optional[str] = Field(None, alias="fileid", description="文件ID")
    download_url: Optional[str] = Field(None, description="下载链接")
    status: Optional[int] = Field(None, description="状态码")
    err_msg: Optional[str] = Field(None, alias="errmsg", description="该文件错误信息")


class GetDownloadTcbFileLinkResponse(BaseResponse):
    file_list: Optional[list[GetDownloadTcbFileLinkFileList]] = Field(
        None, description="文件列表"
    )


class GetUploadTcbFileLinkResponse(BaseResponse):
    url: Optional[str] = Field(None, description="上传url")
    token: Optional[str] = Field(None, description="临时访问令牌")
    authorization: Optional[str] = Field(None, description="上传授权凭据")
    file_id: Optional[str] = Field(None, description="文件ID")
    cos_file_id: Optional[str] = Field(None, description="cos文件ID")


class DeleteTcbCloudFileRequest(BaseRequest):
    env: str = Field(description="云环境ID。")
    file_id_list: List[JSONValue] = Field(
        alias="fileid_list", description="文件 ID 列表。"
    )


class GetDownloadTcbFileLinkRequest(BaseRequest):
    env: str = Field(description="环境id。")
    file_list: List[RequestObject[FileListFields]] = Field(description="文件列表。")


class GetUploadTcbFileLinkRequest(BaseRequest):
    env: str = Field(description="云环境ID。")
    path: str = Field(description="上传路径。")
