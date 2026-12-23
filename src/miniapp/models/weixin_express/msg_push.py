"""小程序微信物流运单推送的数据模型."""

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
    """寄件人的字段.

    Attributes:
        name: 名称。
        phone: 联系电话。
        province: 省份。
        city: 城市。
        area: 地区。
        street: 街道。
        address: 地址。
        id: 标识符。
    """

    name: Optional[str]
    phone: Optional[str]
    province: Optional[str]
    city: Optional[str]
    area: Optional[str]
    street: Optional[str]
    address: Optional[str]
    id: Optional[str]


class ReceiverFields(RequestFields, total=False):
    """收件人的字段.

    Attributes:
        name: 名称。
        phone: 联系电话。
        province: 省份。
        city: 城市。
        area: 地区。
        street: 街道。
        address: 地址。
        id: 地址 id。
    """

    name: Optional[str]
    phone: Optional[str]
    province: Optional[str]
    city: Optional[str]
    area: Optional[str]
    street: Optional[str]
    address: Optional[str]
    id: Optional[str]


class PathFields(RequestFields, total=False):
    """跳转路径配置.

    Attributes:
        action_time: 轨迹变化 Unix 时间戳。
        action_type: 操作类型。
        action_msg: 操作消息。
        pickup_courier_name: 取件员姓名。
        pickup_courier_phone: 取件员电话。
        delivery_courier_name: 配送员姓名。
        delivery_courier_phone: 配送员电话。
    """

    action_time: Optional[JSONNumber]
    action_type: Optional[JSONNumber]
    action_msg: Optional[str]
    pickup_courier_name: Optional[str]
    pickup_courier_phone: Optional[str]
    delivery_courier_name: Optional[str]
    delivery_courier_phone: Optional[str]


class DeliveryPathNotifyResponse(BaseResponse):
    """推送已绑定物流轨迹信息的响应数据.

    Attributes:
        exist: 用户是否绑定 0-未绑定 1-已绑定。
    """

    exist: Optional[JSONNumber] = Field(
        None, description="用户是否绑定 0-未绑定 1-已绑定"
    )


class DeliveryUserQueryResponse(BaseResponse):
    """查询用户手机号状态的响应数据.

    Attributes:
        exist: 用户是否绑定 0-未绑定 1-已绑定。
    """

    exist: Optional[JSONNumber] = Field(
        None, description="用户是否绑定 0-未绑定 1-已绑定"
    )


class DeliveryPathNotifyRequest(BaseRequest):
    """推送已绑定物流轨迹信息的请求参数.

    Attributes:
        sender: 寄件人。
        receiver: 收件人。
        waybill_id: 运单号。
        path: 当前需要推送消息的轨迹。
        create_time: 运单创建时间，unix时间戳（秒）。
    """

    sender: RequestObject[SenderFields] = Field(description="寄件人。")
    receiver: RequestObject[ReceiverFields] = Field(description="收件人。")
    waybill_id: str = Field(description="运单号。")
    path: RequestObject[PathFields] = Field(description="当前需要推送消息的轨迹。")
    create_time: int = Field(description="运单创建时间，unix时间戳（秒）。")


class DeliveryUserQueryRequest(BaseRequest):
    """查询用户手机号状态的请求参数.

    Attributes:
        phone: 手机号。
    """

    phone: str = Field(description="手机号。")
