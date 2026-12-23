"""小程序即时配送服务商的数据模型."""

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
    """骑手接单后返回的配送员信息.

    Attributes:
        name: 骑手姓名。
        phone: 骑手电话。
        is_phone_encrypted: 电话是否加密。
    """

    name: Optional[str]
    phone: Optional[str]
    is_phone_encrypted: Optional[JSONNumber]


class UpdateOrderResponse(BaseResponse):
    """更新配送单状态的响应数据.

    Attributes:
        result_code: 错误码。协议字段为 resultcode。
        result_msg: 错误描述。协议字段为 resultmsg。
    """

    result_code: Optional[JSONNumber] = Field(
        None, alias="resultcode", description="错误码"
    )
    result_msg: Optional[str] = Field(None, alias="resultmsg", description="错误描述")


class UpdateOrderRequest(BaseRequest):
    """更新配送单状态的请求参数.

    Attributes:
        wx_token: 下单事件中推送的token字段。
        order_status: 订单状态。
        waybill_id: 配送单id。
        action_msg: 附加信息。
        action_time: 状态变更时间点，Unix秒级时间戳。
        agent: 骑手信息, 骑手接单时需返回。
        shop_id: 商家id， 由配送公司分配，可以是dev_id或者appkey。协议字段为 shopid。
        shop_order_id: 唯一标识订单的 ID，由商户生成。
        shop_no: 商家门店编号， 在配送公司侧登记。
        wxa_path: 配送公司小程序跳转路径，用于用户收到消息会间接跳转到这个页面。
        expected_delivery_time: 预计送达时间戳， 骑手接单时需返回。
    """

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
