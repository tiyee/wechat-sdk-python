from typing import Annotated

from pydantic import Field
from typing_extensions import Required, TypedDict

from wechat_sdk.core.models import AccessTokenResponse as AccessTokenResponse
from wechat_sdk.core.models import JSONObject, JSONValue, StatusResponse


class GetApiDomainIpResponse(StatusResponse):
    """获取企业微信接口IP段的返回字段。"""

    ip_list: JSONValue = Field(None, description="企业微信服务器IP段")


class GetJsApiTicketResponse(StatusResponse):
    """获取企业的 JS-SDK 签名票据的返回字段。"""

    ticket: JSONValue = Field(
        None, description="生成签名所需的 jsapi_ticket，最长为512字节"
    )
    expires_in: JSONValue = Field(None, description="凭证的有效时间（秒）")


class GetLaunchCodeBody(TypedDict, total=False):
    """打开个人聊天窗口schema的 JSON 业务字段。"""

    operator_user_id: Required[Annotated[JSONValue, Field(alias="operator_userid")]]
    single_chat: Required[JSONObject]


class GetLaunchCodeResponse(StatusResponse):
    """打开个人聊天窗口schema的返回字段。"""

    launch_code: JSONValue = Field(
        None, description="唤起页面的code，5分钟内有效，只能消费一次"
    )


class GetCallbackIpResponse(StatusResponse):
    """获取企业微信回调服务器的 IP 段的返回字段。"""

    ip_list: JSONValue = Field(None, description="企业微信服务器IP段")


GetJsapiTicketResponse = GetJsApiTicketResponse
GetcallbackipResponse = GetCallbackIpResponse
