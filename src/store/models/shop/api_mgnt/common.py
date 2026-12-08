from pydantic import Field

from .....core.models import AccessTokenResponse as AccessTokenResponse
from .....core.models import BaseRequest
from .....core.models import StatusResponse as StatusResponse
from .....core.models.account import ApiQuotaResponse as ApiQuotaResponse
from .....core.models.account import (
    CallbackCheckResponse as CallbackCheckResponse,
)
from .....core.models.account import RidInfoResponse as RidInfoResponse
from .....core.models.account import ServerIPResponse as ServerIPResponse


class GetRidInfoRequest(BaseRequest):
    rid: str = Field(description="调用接口报错返回的rid。")
