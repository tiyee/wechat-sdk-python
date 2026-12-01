from typing import Optional

from pydantic import Field

from wechat_sdk.core.models import BaseRequest, BaseResponse
from wechat_sdk.core.models import StatusResponse as StatusResponse


class QuerySubscribeContractResponse(BaseResponse):
    authorization_state: Optional[str] = Field(None, description="SIGNED: 签约生效中")


class CancelSubscribeContractRequest(BaseRequest):
    open_id: str = Field(alias="openid", description="用户的openid。")
    termination_reason: str = Field(description="解约原因。")
    product_id: str = Field(description="道具 id，需为订阅制道具。")
    out_contract_code: str = Field(description="签约时传入的协议号。")


class QuerySubscribeContractRequest(BaseRequest):
    open_id: str = Field(alias="openid", description="用户的openid。")
    product_id: str = Field(description="道具 id，需为订阅制道具。")
    out_contract_code: str = Field(description="签约时传入的协议号。")


class SendSubscribePrePaymentRequest(BaseRequest):
    open_id: str = Field(alias="openid", description="用户的openid。")
    deduct_price: int = Field(description="金额/分，属于 [100，道具价格]。")
    product_id: str = Field(description="道具 id，需为订阅制道具。")
    out_contract_code: str = Field(description="签约时传入的协议号。")


class SubmitSubscribePayOrderRequest(BaseRequest):
    open_id: str = Field(alias="openid", description="用户的openid。")
    offer_id: str = Field(
        description="在米大师侧申请的应用 id, mp-支付基础配置中的offerid。"
    )
    buy_quantity: int = Field(description="购买数量，填：1。")
    env: Optional[int] = Field(
        None, description="环境配置, 0 正式环境, 仅支持正式环境。"
    )
    currency_type: str = Field(description="币种，填：CNY。")
    product_id: str = Field(description="订阅道具ID。")
    deduct_price: int = Field(description="扣款金额(分), 属于 [1，道具价格]。")
    order_id: str = Field(description="业务订单号。")
    attach: str = Field(description="透传数据, 发货通知时会透传给开发者。")
