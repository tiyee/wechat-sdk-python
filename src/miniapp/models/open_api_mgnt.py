"""小程序开放接口管理的数据模型."""

from pydantic import Field

from ...core.models import BaseRequest
from ...core.models import StatusResponse as StatusResponse
from ...core.models.account import ApiQuotaResponse as ApiQuotaResponse
from ...core.models.account import (
    CallbackCheckRequest as CallbackCheckRequest,
)
from ...core.models.account import (
    CallbackCheckResponse as CallbackCheckResponse,
)
from ...core.models.account import (
    ClearApiQuotaRequest as ClearApiQuotaRequest,
)
from ...core.models.account import ClearQuotaRequest as ClearQuotaRequest
from ...core.models.account import (
    GetApiQuotaRequest as GetApiQuotaRequest,
)
from ...core.models.account import GetRidInfoRequest as GetRidInfoRequest
from ...core.models.account import RidInfoResponse as RidInfoResponse
from ...core.models.account import ServerIPResponse as ServerIPResponse


class ClearQuotaByAppSecretParams(BaseRequest):
    """使用AppSecret重置API调用次数的查询参数.

    Attributes:
        app_id: 要被清空的账号的appid。
        app_secret: 唯一凭证密钥，即 AppSecret。协议字段为 appsecret。
    """

    app_id: str = Field(
        alias="appid", min_length=1, description="要被清空的账号的appid"
    )
    app_secret: str = Field(
        alias="appsecret", min_length=1, description="唯一凭证密钥，即 AppSecret"
    )
