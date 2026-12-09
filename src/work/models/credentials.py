from pydantic import Field

from ...core.models import BaseRequest, BaseResponse


class SuiteTokenRequest(BaseRequest):
    suite_id: str = Field(min_length=1, description="第三方应用的套件 ID")
    suite_secret: str = Field(min_length=1, description="第三方应用的套件密钥")
    suite_ticket: str = Field(min_length=1, description="当前套件的推送票据")


class CorpAuthorizationRequest(BaseRequest):
    auth_corp_id: str = Field(
        alias="auth_corpid", min_length=1, description="已授权的企业 ID"
    )
    permanent_code: str = Field(min_length=1, description="企业安装应用后的永久授权码")


class DeviceTokenRequest(BaseRequest):
    device_sn: str = Field(min_length=1, description="设备序列号")
    device_secret: str = Field(min_length=1, description="设备密钥")


class ModelTokenRequest(BaseRequest):
    model_id: str = Field(min_length=1, description="硬件型号 ID")
    model_secret: str = Field(min_length=1, description="型号密钥")
    model_ticket: str = Field(min_length=1, description="当前型号的推送票据")


class BotTokenRequest(BaseRequest):
    bot_id: str = Field(min_length=1, description="智能机器人 ID")
    time: int = Field(description="签名的秒级时间戳")
    nonce: str = Field(min_length=1, description="签名随机串")
    signature: str = Field(min_length=1, description="当前机器人的请求签名")


class ProviderTokenRequest(BaseRequest):
    corp_id: str = Field(alias="corpid", min_length=1, description="服务商的企业 ID")
    provider_secret: str = Field(min_length=1, description="服务商的密钥")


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
