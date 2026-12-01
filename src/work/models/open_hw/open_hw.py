from pydantic import Field
from typing_extensions import Required, TypedDict

from wechat_sdk.core.models import JSONValue, StatusResponse
from wechat_sdk.work.models.credentials import (
    DeviceTokenResponse as DeviceTokenResponse,
)
from wechat_sdk.work.models.credentials import ModelTokenResponse as ModelTokenResponse


class GetDeviceSecretBody(TypedDict, total=False):
    """获取设备授权密钥的 JSON 业务字段。"""

    auth_code: Required[JSONValue]


class GetDeviceSecretResponse(StatusResponse):
    """获取设备授权密钥的返回字段。"""

    device_secret: JSONValue = Field(None, description="设备授权密钥，最长为512字节")
    device_access_token: JSONValue = Field(
        None, description="设备access_token,最长为512字节"
    )
    expires_in: JSONValue = Field(None, description="设备access_token超时时间（秒）")
