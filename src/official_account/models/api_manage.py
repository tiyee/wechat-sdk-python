"""公众号接口管理的数据模型."""

from pydantic import Field

from ...core.models import BaseRequest
from ...core.models import StatusResponse as StatusResponse
from ...core.models.account import ApiQuotaResponse as ApiQuotaResponse
from ...core.models.account import RidInfoResponse as RidInfoResponse


class ClearApiQuotaRequest(BaseRequest):
    """使用 access_token 重置指定接口的每日调用次数的请求参数.

    Attributes:
        cgi_path: api的请求地址，cgi_path 必须以"/channels/ec/"开头，不要前缀"。
    """

    cgi_path: str = Field(
        description='api的请求地址，cgi_path 必须以"/channels/ec/"开头，不要前缀"。'
    )


class ClearQuotaRequest(BaseRequest):
    """使用 access_token 重置账号的每日接口调用次数的请求参数.

    Attributes:
        app_id: 调用账号的 AppID。协议字段为 appid。
    """

    app_id: str = Field(alias="appid", description="调用账号的 AppID")


class ClearQuotaByAppSecretRequest(BaseRequest):
    """使用 AppSecret 重置账号的每日接口调用次数的请求参数.

    Attributes:
        app_id: 调用账号的 AppID。协议字段为 appid。
        app_secret: 调用账号的 AppSecret。协议字段为 appsecret。
    """

    app_id: str = Field(alias="appid", description="调用账号的 AppID")
    app_secret: str = Field(alias="appsecret", description="调用账号的 AppSecret")


class GetApiQuotaRequest(BaseRequest):
    """查询指定接口的调用额度、已用次数和频率限制的请求参数.

    Attributes:
        cgi_path: api的请求地址，例如"/cgi-bin/message/custom/send";不要前缀“。
    """

    cgi_path: str = Field(
        description='api的请求地址，例如"/cgi-bin/message/custom/send";不要前缀“。'
    )


class GetRidInfoRequest(BaseRequest):
    """根据错误响应中的 rid 查询请求详情，辅助排查调用失败的原因的请求参数.

    Attributes:
        rid: 调用接口报错返回的rid。
    """

    rid: str = Field(description="调用接口报错返回的rid。")
