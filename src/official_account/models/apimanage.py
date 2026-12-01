from pydantic import Field

from wechat_sdk.core.models import BaseRequest
from wechat_sdk.core.models import StatusResponse as StatusResponse
from wechat_sdk.core.models.account import ApiQuotaResponse as ApiQuotaResponse
from wechat_sdk.core.models.account import RidInfoResponse as RidInfoResponse


class ClearApiQuotaRequest(BaseRequest):
    cgi_path: str = Field(
        description='api的请求地址，cgi_path 必须以"/channels/ec/"开头，不要前缀"。'
    )


class ClearQuotaRequest(BaseRequest):
    app_id: str = Field(alias="appid", description="调用账号的 AppID")


class ClearQuotaByAppSecretRequest(BaseRequest):
    app_id: str = Field(alias="appid", description="调用账号的 AppID")
    app_secret: str = Field(alias="appsecret", description="调用账号的 AppSecret")


class GetApiQuotaRequest(BaseRequest):
    cgi_path: str = Field(
        description='api的请求地址，例如"/cgi-bin/message/custom/send";不要前缀“。'
    )


class GetRidInfoRequest(BaseRequest):
    rid: str = Field(description="调用接口报错返回的rid。")
