from typing import Literal, Optional

from pydantic import Field

from ....core.models import (
    BaseRequest,
    BaseResponse,
    RequestFields,
    RequestObject,
)
from ....core.models import StatusResponse as StatusResponse


class TextFields(RequestFields, total=False):
    content: Optional[str]


class ImageFields(RequestFields, total=False):
    cos_url: Optional[str]


class VideoFields(RequestFields, total=False):
    cos_url: Optional[str]


class ProductShareFields(RequestFields, total=False):
    product_id: Optional[str]


class OrderShareFields(RequestFields, total=False):
    order_id: Optional[str]


class FileFields(RequestFields, total=False):
    cos_url: Optional[str]


class CosUploadForm(BaseRequest):
    msg_type: Literal["video", "file", "image"] = Field(
        description="上传的客服消息文件类型"
    )
    open_id: str = Field(min_length=1, description="客服消息用户的 OpenID")


class CosUploadResponse(BaseResponse):
    cos_url: Optional[str] = Field(None, description="多媒体cos_url")


class SendMsgResponse(BaseResponse):
    msg_id: Optional[str] = Field(None, description="消息的单调自增msg_id")


class SendMsgRequest(BaseRequest):
    request_id: Optional[str] = Field(
        None, description="唯一任务ID，如果填写则以该任务ID进行去重。"
    )
    open_id: str = Field(description="用户的 open_id，用于标识上传资源的用户。")
    msg_type: str = Field(description="文件类型。")
    text: Optional[RequestObject[TextFields]] = Field(
        None, description="msg_type 为 text 时必填，包含消息内容。"
    )
    image: Optional[RequestObject[ImageFields]] = Field(
        None, description="msg_type 为 image 时必填，包含消息内容。"
    )
    video: Optional[RequestObject[VideoFields]] = Field(
        None, description="msg_type 为 video 时必填，包含消息内容。"
    )
    product_share: Optional[RequestObject[ProductShareFields]] = Field(
        None, description="msg_type 为 product_share 时必填，包含消息内容。"
    )
    order_share: Optional[RequestObject[OrderShareFields]] = Field(
        None, description="msg_type 为 order_share 时必填，包含消息内容。"
    )
    file: Optional[RequestObject[FileFields]] = Field(
        None, description="msg_type 为 file 时必填，包含消息内容。"
    )
