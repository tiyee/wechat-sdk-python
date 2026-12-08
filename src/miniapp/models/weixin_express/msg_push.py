from typing import Optional

from pydantic import Field

from ....core.models import (
    BaseRequest,
    BaseResponse,
    JSONNumber,
    JSONObject,
)
from ....core.models import StatusResponse as StatusResponse


class DeliveryPathNotifyResponse(BaseResponse):
    exist: Optional[JSONNumber] = Field(
        None, description="用户是否绑定 0-未绑定 1-已绑定"
    )


class DeliveryUserQueryResponse(BaseResponse):
    exist: Optional[JSONNumber] = Field(
        None, description="用户是否绑定 0-未绑定 1-已绑定"
    )


class DeliveryPathNotifyRequest(BaseRequest):
    sender: JSONObject = Field(description="寄件人。")
    receiver: JSONObject = Field(description="收件人。")
    waybill_id: str = Field(description="运单号。")
    path: JSONObject = Field(description="当前需要推送消息的轨迹。")
    create_time: int = Field(description="运单创建时间，unix时间戳（秒）。")


class DeliveryUserQueryRequest(BaseRequest):
    phone: str = Field(description="手机号。")
