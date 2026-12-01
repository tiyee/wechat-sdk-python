from typing import Literal, Optional

from pydantic import Field

from wechat_sdk.core.models import BaseRequest, BaseResponse
from wechat_sdk.core.models import StatusResponse as StatusResponse
from wechat_sdk.core.models.account import (
    SessionSignatureParams as SessionSignatureParams,
)


class Code2SessionParams(BaseRequest):
    app_id: str = Field(alias="appid", min_length=1, description="小程序 appId")
    secret: str = Field(min_length=1, description="小程序 appSecret")
    js_code: str = Field(
        min_length=1, description="小程序调用 wx.login 取得的一次性登录凭证"
    )
    grant_type: Literal["authorization_code"] = Field(
        description="授权类型，此处只需填写 authorization_code"
    )


class Code2SessionResponse(BaseResponse):
    session_key: str = Field(min_length=1, description="会话密钥")
    union_id: Optional[str] = Field(
        None,
        alias="unionid",
        description="用户在开放平台的唯一标识符，若当前小程序已绑定到微信开放平台帐号下会返回，详见 UnionID 机制说明",
    )
    open_id: str = Field(alias="openid", min_length=1, description="用户唯一标识")


class ResetUserSessionKeyResponse(BaseResponse):
    open_id: Optional[str] = Field(None, alias="openid", description="用户唯一标识符")
    session_key: Optional[str] = Field(None, description="重置后的用户登录态")
