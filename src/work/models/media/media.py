"""企业微信素材的数据模型."""

from dataclasses import dataclass
from typing import Annotated, Optional

import httpx
from pydantic import Field
from typing_extensions import Required, TypedDict

from ....core.models import JSONObject, JSONValue
from ....core.models import StatusResponse as StatusResponse
from ..multipart import (
    MediaUploadResponse as MediaUploadResponse,
)


@dataclass(frozen=True)
class MediaDownload:
    """临时素材的文件内容、HTTP 状态码和响应头，含分块下载的 Content-Range.

    Attributes:
        content: 素材文件的原始字节。
        status_code: HTTP 状态码。
        headers: HTTP 响应头。
    """

    content: bytes
    status_code: int
    headers: httpx.Headers


class GetUploadByUrlResultBody(TypedDict, total=False):
    """查询异步任务结果的 JSON 业务字段.

    Attributes:
        job_id: 任务 ID。协议字段为 jobid。
    """

    job_id: Required[Annotated[str, Field(alias="jobid")]]


class GetUploadByUrlResultResponse(StatusResponse):
    """查询异步任务结果的返回字段.

    Attributes:
        status: 任务状态。
        detail: 结果明细。
    """

    status: JSONValue = Field(None, description="任务状态")
    detail: Optional[JSONObject] = Field(None, description="结果明细")


class UploadByUrlBody(TypedDict, total=False):
    """生成异步上传任务的 JSON 业务字段.

    Attributes:
        scene: 业务场景。
        type: 类型。
        file_name: 文件名。协议字段为 filename。
        url: 链接地址。
        md5: MD5 摘要。
    """

    scene: Required[int]
    type: Required[str]
    file_name: Required[Annotated[str, Field(alias="filename")]]
    url: Required[str]
    md5: Required[str]


class UploadByUrlResponse(StatusResponse):
    """生成异步上传任务的返回字段.

    Attributes:
        job_id: 任务id。协议字段为 jobid。
    """

    job_id: JSONValue = Field(None, alias="jobid", description="任务id")


class UploadImgResponse(StatusResponse):
    """上传图片的返回字段.

    Attributes:
        url: 上传后得到的图片URL。
    """

    url: JSONValue = Field(None, description="上传后得到的图片URL")


UploadimgResponse = UploadImgResponse
