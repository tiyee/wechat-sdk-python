"""小程序用户登录的数据模型."""

from typing import Literal, Optional

from pydantic import Field

from ...core.models import BaseRequest, BaseResponse
from ...core.models import StatusResponse as StatusResponse
from ...core.models.account import (
    SessionSignatureParams as SessionSignatureParams,
)


class Code2SessionParams(BaseRequest):
    """校验小程序用户的临时登录凭证，获取用户 OpenID 和会话密钥的查询参数.

    Attributes:
        app_id: 小程序 appId。协议字段为 appid。
        secret: 小程序 appSecret。
        js_code: 小程序调用 wx.login 取得的一次性登录凭证。
        grant_type: 授权类型，此处只需填写 authorization_code。
    """

    app_id: str = Field(alias="appid", min_length=1, description="小程序 appId")
    secret: str = Field(min_length=1, description="小程序 appSecret")
    js_code: str = Field(
        min_length=1, description="小程序调用 wx.login 取得的一次性登录凭证"
    )
    grant_type: Literal["authorization_code"] = Field(
        description="授权类型，此处只需填写 authorization_code"
    )


class Code2SessionResponse(BaseResponse):
    """校验小程序用户的临时登录凭证，获取用户 OpenID 和会话密钥的响应数据.

    Attributes:
        session_key: 会话密钥。
        union_id: 用户在开放平台的唯一标识符，若当前小程序已绑定到微信开放平台帐号下会返回，详见 UnionID 机制说明。协议字段为 unionid。
        open_id: 用户唯一标识。协议字段为 openid。
    """

    session_key: str = Field(min_length=1, description="会话密钥")
    union_id: Optional[str] = Field(
        None,
        alias="unionid",
        description="用户在开放平台的唯一标识符，若当前小程序已绑定到微信开放平台帐号下会返回，详见 UnionID 机制说明",
    )
    open_id: str = Field(alias="openid", min_length=1, description="用户唯一标识")


class ResetUserSessionKeyResponse(BaseResponse):
    """重置登录态的响应数据.

    Attributes:
        open_id: 用户唯一标识符。协议字段为 openid。
        session_key: 重置后的用户登录态。
    """

    open_id: Optional[str] = Field(None, alias="openid", description="用户唯一标识符")
    session_key: Optional[str] = Field(None, description="重置后的用户登录态")
