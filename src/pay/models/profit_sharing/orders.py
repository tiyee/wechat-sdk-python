"""微信支付分账订单的数据模型."""

from typing import Annotated, Literal, Optional

from pydantic import Field
from typing_extensions import Required

from ....core.models import (
    BaseRequest,
    BaseResponse,
    RequestFields,
    RequestObject,
)


class ReceiversFields(RequestFields, total=False):
    """分账接收方条目.

    Attributes:
        type: 分账接收方类型。
        account: 账号，最小长度为 1，最大长度为 64。
        name: 分账个人接收方姓名。
        amount: 分账金额。
        description: 描述，最大长度为 80。
    """

    type: Required[Literal["MERCHANT_ID", "PERSONAL_OPENID"]]
    account: Required[Annotated[str, Field(min_length=1, max_length=64)]]
    name: Optional[str]
    amount: Required[int]
    description: Required[Annotated[str, Field(max_length=80)]]


class GetOrderParams(BaseRequest):
    """查询分账结果的查询参数.

    Attributes:
        transaction_id: 微信订单号。
    """

    transaction_id: str = Field(max_length=32, min_length=1, description="微信订单号")


class CreateOrderReceivers(BaseResponse):
    """分账接收方条目.

    Attributes:
        amount: 分账金额，单位为分。
        description: 解冻剩余资金描述。
        type: 接收方类型。
        account: 接收方账号。
        result: 分账结果。
        fail_reason: 分账失败原因。
        create_time: 分账创建时间。
        finish_time: 分账完成时间。
        detail_id: 分账明细单号。
    """

    amount: int = Field(description="分账金额，单位为分")
    description: str = Field(max_length=80, description="解冻剩余资金描述")
    type: str = Field(description="接收方类型")
    account: str = Field(max_length=64, description="接收方账号")
    result: str = Field(description="分账结果")
    fail_reason: Optional[str] = Field(None, description="分账失败原因")
    create_time: str = Field(description="分账创建时间")
    finish_time: str = Field(description="分账完成时间")
    detail_id: str = Field(max_length=64, description="分账明细单号")


class CreateOrderResponse(BaseResponse):
    """请求分账的响应数据.

    Attributes:
        transaction_id: 微信订单号。
        out_order_no: 商户分账单号。
        order_id: 微信分账单号。
        state: 分账单状态。
        receivers: 分账接收方列表。
    """

    transaction_id: str = Field(max_length=32, description="微信订单号")
    out_order_no: str = Field(max_length=64, description="商户分账单号")
    order_id: str = Field(max_length=64, description="微信分账单号")
    state: str = Field(description="分账单状态")
    receivers: list[CreateOrderReceivers] = Field(description="分账接收方列表")


class GetOrderResponse(BaseResponse):
    """查询分账结果的响应数据.

    Attributes:
        transaction_id: 微信订单号。
        out_order_no: 商户分账单号。
        order_id: 微信分账单号。
        state: 分账单状态。
        receivers: 分账接收方列表。
    """

    transaction_id: str = Field(max_length=32, description="微信订单号")
    out_order_no: str = Field(max_length=64, description="商户分账单号")
    order_id: str = Field(max_length=64, description="微信分账单号")
    state: str = Field(description="分账单状态")
    receivers: list[CreateOrderReceivers] = Field(description="分账接收方列表")


class UnfreezeResponse(BaseResponse):
    """解冻剩余资金的响应数据.

    Attributes:
        transaction_id: 微信订单号。
        out_order_no: 商户分账单号。
        order_id: 微信分账单号。
        state: 分账单状态。
        receivers: 分账接收方列表。
    """

    transaction_id: str = Field(max_length=32, description="微信订单号")
    out_order_no: str = Field(max_length=64, description="商户分账单号")
    order_id: str = Field(max_length=64, description="微信分账单号")
    state: str = Field(description="分账单状态")
    receivers: list[CreateOrderReceivers] = Field(description="分账接收方列表")


class CreateOrderRequest(BaseRequest):
    """请求分账的请求参数.

    Attributes:
        app_id: 调用账号的 AppID。协议字段为 appid。
        transaction_id: 微信订单号。
        out_order_no: 商户分账单号。
        receivers: 分账接收方列表。
        unfreeze_unsplit: 是否解冻剩余未分资金。
    """

    app_id: Optional[str] = Field(None, alias="appid", description="调用账号的 AppID")
    transaction_id: str = Field(description="微信订单号。")
    out_order_no: str = Field(description="商户分账单号。")
    receivers: list[RequestObject[ReceiversFields]] = Field(
        description="分账接收方列表。"
    )
    unfreeze_unsplit: bool = Field(description="是否解冻剩余未分资金。")


class UnfreezeRequest(BaseRequest):
    """解冻剩余资金的请求参数.

    Attributes:
        transaction_id: 微信订单号。
        out_order_no: 商户分账单号。
        description: 解冻剩余资金描述。
    """

    transaction_id: str = Field(description="微信订单号。")
    out_order_no: str = Field(description="商户分账单号。")
    description: str = Field(description="解冻剩余资金描述。")
