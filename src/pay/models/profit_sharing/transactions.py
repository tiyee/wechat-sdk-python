from pydantic import Field

from wechat_sdk.core.models import BaseResponse


class GetAmountsResponse(BaseResponse):
    transaction_id: str = Field(max_length=32, description="微信订单号")
    unsplit_amount: int = Field(description="订单剩余待分金额")
