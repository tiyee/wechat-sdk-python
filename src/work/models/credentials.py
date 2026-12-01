from pydantic import Field

from wechat_sdk.core.models import BaseResponse


class ExpiringCredential(BaseResponse):
    expires_in: int = Field(gt=0, description="凭据的有效期（秒）")


class SuiteTokenResponse(ExpiringCredential):
    suite_access_token: str = Field(
        min_length=1, description="第三方应用或代开发模板凭据"
    )


class ProviderTokenResponse(ExpiringCredential):
    provider_access_token: str = Field(min_length=1, description="服务商凭据")


class ModelTokenResponse(ExpiringCredential):
    model_access_token: str = Field(min_length=1, description="智能硬件型号凭据")


class DeviceTokenResponse(ExpiringCredential):
    device_access_token: str = Field(min_length=1, description="已授权设备凭据")


class BotTokenResponse(BaseResponse):
    access_token: str = Field(min_length=1, description="智能机器人接口调用凭据")
    expires_in: int = Field(86400, gt=0, description="凭据的有效期，默认一天（秒）")
