from typing import List, Optional

from pydantic import Field

from wechat_sdk.core.models import BaseRequest, BaseResponse, JSONObject, JSONValue
from wechat_sdk.core.models import StatusResponse as StatusResponse


class DeleteTcbCloudFileDeleteList(BaseResponse):
    fileid: Optional[str] = Field(None, description="文件id")
    status: Optional[int] = Field(None, description="状态")
    errmsg: Optional[str] = Field(None, description="错误信息")


class DeleteTcbCloudFileResponse(BaseResponse):
    delete_list: Optional[list[DeleteTcbCloudFileDeleteList]] = Field(
        None, description="文件列表"
    )


class GetDownloadTcbFileLinkFileList(BaseResponse):
    fileid: Optional[str] = Field(None, description="文件ID")
    download_url: Optional[str] = Field(None, description="下载链接")
    status: Optional[int] = Field(None, description="状态码")
    errmsg: Optional[str] = Field(None, description="该文件错误信息")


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
    fileid_list: List[JSONValue] = Field(description="文件 ID 列表。")


class GetDownloadTcbFileLinkRequest(BaseRequest):
    env: str = Field(description="环境id。")
    file_list: List[JSONObject] = Field(description="文件列表。")


class GetUploadTcbFileLinkRequest(BaseRequest):
    env: str = Field(description="云环境ID。")
    path: str = Field(description="上传路径。")
