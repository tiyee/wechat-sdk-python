from pydantic import Field

from wechat_sdk.core.models import JSONValue, StatusResponse


class GetResponse(StatusResponse):
    """按类型获取应用 JS-SDK 或微信卡券签名票据的返回字段。"""

    ticket: JSONValue = Field(
        None, description="生成签名所需的 jsapi_ticket，最长为512字节"
    )
    expires_in: JSONValue = Field(None, description="凭证的有效时间（秒）")
