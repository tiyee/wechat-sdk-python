from pydantic import Field

from wechat_sdk.core.models import BaseRequest
from wechat_sdk.core.models import StatusResponse as StatusResponse
from wechat_sdk.core.models.account import ApiQuotaResponse as ApiQuotaResponse
from wechat_sdk.core.models.account import CallbackCheckRequest as CallbackCheckRequest
from wechat_sdk.core.models.account import (
    CallbackCheckResponse as CallbackCheckResponse,
)
from wechat_sdk.core.models.account import ClearApiQuotaRequest as ClearApiQuotaRequest
from wechat_sdk.core.models.account import ClearQuotaRequest as ClearQuotaRequest
from wechat_sdk.core.models.account import GetApiQuotaRequest as GetApiQuotaRequest
from wechat_sdk.core.models.account import GetRidInfoRequest as GetRidInfoRequest
from wechat_sdk.core.models.account import RidInfoResponse as RidInfoResponse
from wechat_sdk.core.models.account import ServerIPResponse as ServerIPResponse


class ClearQuotaByAppSecretParams(BaseRequest):
    app_id: str = Field(
        alias="appid", min_length=1, description="要被清空的账号的appid"
    )
    app_secret: str = Field(
        alias="appsecret", min_length=1, description="唯一凭证密钥，即 AppSecret"
    )
