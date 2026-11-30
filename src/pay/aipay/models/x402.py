from pydantic import Field

from wechat_sdk.core.models import BaseRequest, BaseResponse, JSONObject


class X402PrepayResponse(BaseResponse):
    payment_code: str = Field(max_length=64, description="一次性支付凭证")


class X402PrepayRequest(BaseRequest):
    payment_required: JSONObject = Field(description="预下单信息。")
