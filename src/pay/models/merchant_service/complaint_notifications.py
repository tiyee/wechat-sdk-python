from pydantic import Field

from wechat_sdk.core.models import BaseRequest, BaseResponse
from wechat_sdk.core.models import EmptyResponse as EmptyResponse


class CreateCallbackResponse(BaseResponse):
    mch_id: str = Field(alias="mchid", max_length=64, description="商户号")
    url: str = Field(max_length=255, description="通知地址")


class GetCallbackResponse(BaseResponse):
    mch_id: str = Field(alias="mchid", max_length=64, description="商户号")
    url: str = Field(max_length=255, description="通知地址")


class UpdateCallbackResponse(BaseResponse):
    mch_id: str = Field(alias="mchid", max_length=64, description="商户号")
    url: str = Field(max_length=255, description="通知地址")


class CreateCallbackRequest(BaseRequest):
    url: str = Field(description="通知地址。")


class UpdateCallbackRequest(BaseRequest):
    url: str = Field(description="通知地址。")
