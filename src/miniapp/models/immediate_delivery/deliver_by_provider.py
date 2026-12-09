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


class AgentFields(RequestFields, total=False):
    name: Optional[str]
    phone: Optional[str]
    is_phone_encrypted: Optional[JSONNumber]


class UpdateOrderResponse(BaseResponse):
    result_code: Optional[JSONNumber] = Field(
        None, alias="resultcode", description="错误码"
    )
    result_msg: Optional[str] = Field(None, alias="resultmsg", description="错误描述")


class UpdateOrderRequest(BaseRequest):
    wx_token: str = Field(description="下单事件中推送的token字段。")
    order_status: int = Field(description="订单状态。")
    waybill_id: str = Field(description="配送单id。")
    action_msg: Optional[str] = Field(None, description="附加信息。")
    action_time: int = Field(description="状态变更时间点，Unix秒级时间戳。")
    agent: Optional[RequestObject[AgentFields]] = Field(
        None, description="骑手信息, 骑手接单时需返回。"
    )
    shop_id: str = Field(
        alias="shopid", description="商家id， 由配送公司分配，可以是dev_id或者appkey。"
    )
    shop_order_id: str = Field(description="唯一标识订单的 ID，由商户生成。")
    shop_no: Optional[str] = Field(
        None, description="商家门店编号， 在配送公司侧登记。"
    )
    wxa_path: str = Field(
        description="配送公司小程序跳转路径，用于用户收到消息会间接跳转到这个页面。"
    )
    expected_delivery_time: Optional[int] = Field(
        None, description="预计送达时间戳， 骑手接单时需返回。"
    )
