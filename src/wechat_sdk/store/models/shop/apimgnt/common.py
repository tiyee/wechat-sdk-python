from pydantic import Field

from wechat_sdk.core.models import AccessTokenResponse as AccessTokenResponse
from wechat_sdk.core.models import BaseRequest
from wechat_sdk.core.models import StatusResponse as StatusResponse
from wechat_sdk.core.models.account import ApiQuotaResponse as ApiQuotaResponse
from wechat_sdk.core.models.account import (
    CallbackCheckResponse as CallbackCheckResponse,
)
from wechat_sdk.core.models.account import RidInfoResponse as RidInfoResponse
from wechat_sdk.core.models.account import ServerIPResponse as ServerIPResponse


class GetRidInfoRequest(BaseRequest):
    rid: str = Field(description="调用接口报错返回的rid。")
