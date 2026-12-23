"""微信小店客服的数据模型."""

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
    """微信小店客服的文本消息.

    Attributes:
        content: 正文内容。
    """

    content: Optional[str]


class ImageFields(RequestFields, total=False):
    """微信小店客服的图片消息.

    Attributes:
        cos_url: 对象存储地址。
    """

    cos_url: Optional[str]


class VideoFields(RequestFields, total=False):
    """微信小店客服的视频消息.

    Attributes:
        cos_url: 对象存储地址。
    """

    cos_url: Optional[str]


class ProductShareFields(RequestFields, total=False):
    """商品分享信息.

    Attributes:
        product_id: 商品 ID。
    """

    product_id: Optional[str]


class OrderShareFields(RequestFields, total=False):
    """微信小店客服的订单分享消息.

    Attributes:
        order_id: 订单 ID。
    """

    order_id: Optional[str]


class FileFields(RequestFields, total=False):
    """微信小店客服的文件消息.

    Attributes:
        cos_url: 对象存储地址。
    """

    cos_url: Optional[str]


class CosUploadForm(BaseRequest):
    """对象存储上传表单.

    Attributes:
        msg_type: 上传的客服消息文件类型。
        open_id: 客服消息用户的 OpenID。
    """

    msg_type: Literal["video", "file", "image"] = Field(
        description="上传的客服消息文件类型"
    )
    open_id: str = Field(min_length=1, description="客服消息用户的 OpenID")


class CosUploadResponse(BaseResponse):
    """上传客服消息使用的多媒体文件的响应数据.

    Attributes:
        cos_url: 多媒体cos_url。
    """

    cos_url: Optional[str] = Field(None, description="多媒体cos_url")


class SendMsgResponse(BaseResponse):
    """向用户发送微信小店客服消息的响应数据.

    Attributes:
        msg_id: 消息的单调自增msg_id。
    """

    msg_id: Optional[str] = Field(None, description="消息的单调自增msg_id")


class SendMsgRequest(BaseRequest):
    """向用户发送微信小店客服消息的请求参数.

    Attributes:
        request_id: 唯一任务ID，如果填写则以该任务ID进行去重。
        open_id: 用户的 open_id，用于标识上传资源的用户。
        msg_type: 文件类型。
        text: msg_type 为 text 时必填，包含消息内容。
        image: msg_type 为 image 时必填，包含消息内容。
        video: msg_type 为 video 时必填，包含消息内容。
        product_share: msg_type 为 product_share 时必填，包含消息内容。
        order_share: msg_type 为 order_share 时必填，包含消息内容。
        file: msg_type 为 file 时必填，包含消息内容。
    """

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
