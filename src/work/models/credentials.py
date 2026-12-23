"""企业微信凭据的数据模型."""

from typing import Annotated

from pydantic import Field

from ...core.models import BaseRequest, BaseResponse


class SuiteTokenRequest(BaseRequest):
    """获取第三方应用凭据的参数.

    Attributes:
        suite_id: 第三方应用的套件 ID。
        suite_secret: 第三方应用的套件密钥。
        suite_ticket: 当前套件的推送票据。
    """

    suite_id: str = Field(min_length=1, description="第三方应用的套件 ID")
    suite_secret: str = Field(min_length=1, description="第三方应用的套件密钥")
    suite_ticket: str = Field(min_length=1, description="当前套件的推送票据")


class CorpAuthorizationRequest(BaseRequest):
    """获取授权企业凭据的参数.

    Attributes:
        auth_corp_id: 已授权的企业 ID。协议字段为 auth_corpid。
        permanent_code: 企业安装应用后的永久授权码。
    """

    auth_corp_id: Annotated[
        str, Field(alias="auth_corpid", min_length=1, description="已授权的企业 ID")
    ]
    permanent_code: str = Field(min_length=1, description="企业安装应用后的永久授权码")


class DeviceTokenRequest(BaseRequest):
    """获取设备凭据的参数.

    Attributes:
        device_sn: 设备序列号。
        device_secret: 设备密钥。
    """

    device_sn: str = Field(min_length=1, description="设备序列号")
    device_secret: str = Field(min_length=1, description="设备密钥")


class ModelTokenRequest(BaseRequest):
    """获取型号凭据的参数.

    Attributes:
        model_id: 硬件型号 ID。
        model_secret: 型号密钥。
        model_ticket: 当前型号的推送票据。
    """

    model_id: str = Field(min_length=1, description="硬件型号 ID")
    model_secret: str = Field(min_length=1, description="型号密钥")
    model_ticket: str = Field(min_length=1, description="当前型号的推送票据")


class BotTokenRequest(BaseRequest):
    """获取机器人凭据的参数.

    Attributes:
        bot_id: 智能机器人 ID。
        time: 签名的秒级时间戳。
        nonce: 签名随机串。
        signature: 当前机器人的请求签名。
    """

    bot_id: str = Field(min_length=1, description="智能机器人 ID")
    time: int = Field(description="签名的秒级时间戳")
    nonce: str = Field(min_length=1, description="签名随机串")
    signature: str = Field(min_length=1, description="当前机器人的请求签名")


class ProviderTokenRequest(BaseRequest):
    """获取服务商凭据的参数.

    Attributes:
        corp_id: 服务商的企业 ID。协议字段为 corpid。
        provider_secret: 服务商的密钥。
    """

    corp_id: Annotated[
        str, Field(alias="corpid", min_length=1, description="服务商的企业 ID")
    ]
    provider_secret: str = Field(min_length=1, description="服务商的密钥")


class ExpiringCredential(BaseResponse):
    """带有效期的访问凭据.

    Attributes:
        expires_in: 凭据的有效期（秒）。
    """

    expires_in: int = Field(gt=0, description="凭据的有效期（秒）")


class SuiteTokenResponse(ExpiringCredential):
    """第三方应用访问凭据.

    Attributes:
        suite_access_token: 第三方应用或代开发模板凭据。
    """

    suite_access_token: str = Field(
        min_length=1, description="第三方应用或代开发模板凭据"
    )


class ProviderTokenResponse(ExpiringCredential):
    """服务商访问凭据.

    Attributes:
        provider_access_token: 服务商凭据。
    """

    provider_access_token: str = Field(min_length=1, description="服务商凭据")


class ModelTokenResponse(ExpiringCredential):
    """设备型号凭据.

    Attributes:
        model_access_token: 智能硬件型号凭据。
    """

    model_access_token: str = Field(min_length=1, description="智能硬件型号凭据")


class DeviceTokenResponse(ExpiringCredential):
    """设备凭据.

    Attributes:
        device_access_token: 已授权设备凭据。
    """

    device_access_token: str = Field(min_length=1, description="已授权设备凭据")


class BotTokenResponse(BaseResponse):
    """机器人访问凭据.

    Attributes:
        access_token: 智能机器人接口调用凭据。
        expires_in: 凭据的有效期，默认一天（秒）。
    """

    access_token: str = Field(min_length=1, description="智能机器人接口调用凭据")
    expires_in: int = Field(86400, gt=0, description="凭据的有效期，默认一天（秒）")
