from typing import Optional

from pydantic import Field

from wechat_sdk.core.models import BaseRequest, BaseResponse, JSONObject
from wechat_sdk.core.models import StatusResponse as StatusResponse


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
    text: Optional[JSONObject] = Field(
        None, description="msg_type 为 text 时必填，包含消息内容。"
    )
    image: Optional[JSONObject] = Field(
        None, description="msg_type 为 image 时必填，包含消息内容。"
    )
    video: Optional[JSONObject] = Field(
        None, description="msg_type 为 video 时必填，包含消息内容。"
    )
    product_share: Optional[JSONObject] = Field(
        None, description="msg_type 为 product_share 时必填，包含消息内容。"
    )
    order_share: Optional[JSONObject] = Field(
        None, description="msg_type 为 order_share 时必填，包含消息内容。"
    )
    file: Optional[JSONObject] = Field(
        None, description="msg_type 为 file 时必填，包含消息内容。"
    )
