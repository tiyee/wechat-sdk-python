"""微信支付分账支付交易的数据模型."""

from pydantic import Field

from ....core.models import BaseResponse


class GetAmountsResponse(BaseResponse):
    """查询剩余待分金额的响应数据.

    Attributes:
        transaction_id: 微信订单号。
        unsplit_amount: 订单剩余待分金额。
    """

    transaction_id: str = Field(max_length=32, description="微信订单号")
    unsplit_amount: int = Field(description="订单剩余待分金额")
