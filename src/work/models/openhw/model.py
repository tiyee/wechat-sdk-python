from pydantic import Field
from typing_extensions import Required, TypedDict

from wechat_sdk.core.models import JSONValue
from wechat_sdk.core.models import StatusResponse as StatusResponse


class RegisterSnBody(TypedDict, total=False):
    """录入设备的 JSON 业务字段。"""

    device_sn: Required[str]


class RegisterSnResponse(StatusResponse):
    """录入设备的返回字段。"""

    qr_code: JSONValue = Field(None, description="设备静态二维码")


class UnregisterSnBody(TypedDict, total=False):
    """删除设备的 JSON 业务字段。"""

    device_sn: Required[str]
