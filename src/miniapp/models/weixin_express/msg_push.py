from typing import Optional

from pydantic import Field

from ....core.models import (
    BaseRequest,
    BaseResponse,
    JSONNumber,
    RequestFields,
    RequestObject,
)
from ....core.models import StatusResponse as StatusResponse


class SenderFields(RequestFields, total=False):
    name: Optional[str]
    phone: Optional[str]
    province: Optional[str]
    city: Optional[str]
    area: Optional[str]
    street: Optional[str]
    address: Optional[str]
    id: Optional[str]


class ReceiverFields(RequestFields, total=False):
    name: Optional[str]
    phone: Optional[str]
    province: Optional[str]
    city: Optional[str]
    area: Optional[str]
    street: Optional[str]
    address: Optional[str]
    id: Optional[str]


class PathFields(RequestFields, total=False):
    action_time: Optional[JSONNumber]
    action_type: Optional[JSONNumber]
    action_msg: Optional[str]
    pickup_courier_name: Optional[str]
    pickup_courier_phone: Optional[str]
    delivery_courier_name: Optional[str]
    delivery_courier_phone: Optional[str]


class DeliveryPathNotifyResponse(BaseResponse):
    exist: Optional[JSONNumber] = Field(
        None, description="用户是否绑定 0-未绑定 1-已绑定"
    )


class DeliveryUserQueryResponse(BaseResponse):
    exist: Optional[JSONNumber] = Field(
        None, description="用户是否绑定 0-未绑定 1-已绑定"
    )


class DeliveryPathNotifyRequest(BaseRequest):
    sender: RequestObject[SenderFields] = Field(description="寄件人。")
    receiver: RequestObject[ReceiverFields] = Field(description="收件人。")
    waybill_id: str = Field(description="运单号。")
    path: RequestObject[PathFields] = Field(description="当前需要推送消息的轨迹。")
    create_time: int = Field(description="运单创建时间，unix时间戳（秒）。")


class DeliveryUserQueryRequest(BaseRequest):
    phone: str = Field(description="手机号。")
