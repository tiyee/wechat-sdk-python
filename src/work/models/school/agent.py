from pydantic import Field

from wechat_sdk.core.models import JSONValue, StatusResponse


class GetAllowScopeResponse(StatusResponse):
    """获取可使用的家长范围的返回字段。"""

    allow_scope: JSONValue = Field(
        None, description="可在微信「学校通知-学校应用」使用该应用的家长范围"
    )
