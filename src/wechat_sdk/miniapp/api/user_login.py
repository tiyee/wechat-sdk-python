from typing import Annotated, Optional

from pydantic import Field

from wechat_sdk.core.request import parse_query, validate_request
from wechat_sdk.core.responses import (
    AccountResponse,
    account_response_parser,
    response_parser,
)
from wechat_sdk.miniapp.base_api import MiniAppAPI
from wechat_sdk.miniapp.models.user_login import (
    Code2SessionParams,
    Code2SessionResponse,
    ResetUserSessionKeyResponse,
    SessionSignatureParams,
    StatusResponse,
)


class UserLoginAPI(MiniAppAPI):
    @validate_request
    def checksessionkey(
        self,
        openid: str,
        signature: Optional[str] = None,
        *,
        session_key: Optional[str] = None,
        sig_method: str = "hmac_sha256",
    ) -> StatusResponse:
        """接口英文名：checkSessionKey

        该接口用于校验指定用户的登录会话密钥。

        :param openid: 用户唯一标识符。
        :type openid: str
        :param signature: 用户登录态签名，用session_key对空字符串签名得到的结果。
        :type signature: Optional[str]
        :param session_key: 当前用户的会话密钥，用于由 Client 计算签名。
        :type session_key: Optional[str]
        :param sig_method: 用户登录态签名的哈希方法，目前只支持 hmac_sha256。
        :type sig_method: str
        :returns: StatusResponse 对象，记录微信返回的操作状态。errcode 为非零值时，客户端抛出接口异常。
        :rtype: StatusResponse

        适用账号：小程序、小游戏。
        调用凭据：access_token 或 authorizer_access_token。
        官方页面：https://developers.weixin.qq.com/miniprogram/dev/server/API/user-login/api_checksessionkey.html
        Markdown：https://developers.weixin.qq.com/miniprogram/dev/server/API/user-login/api_checksessionkey.md
        """
        return self._request(
            "GET",
            "/wxa/checksession",
            params=parse_query(
                SessionSignatureParams,
                {
                    "openid": openid,
                    "signature": self.client._session_signature(session_key, signature),
                    "sig_method": sig_method,
                },
            ),
            result_processor=response_parser(StatusResponse),
        )

    @validate_request
    def code2session(
        self, js_code: Annotated[str, Field(min_length=1)]
    ) -> AccountResponse[Code2SessionResponse]:
        """接口英文名：code2Session

        该接口用于校验小程序用户的临时登录凭证，获取用户 OpenID 和会话密钥。

        :param js_code: 小程序调用 wx.login 取得的一次性登录凭证。
        :type js_code: Annotated[str, Field(min_length=1)]
        :returns: Code2SessionResponse 对象，包含用户 openid 和会话密钥 session_key，满足开放平台下发条件时还包含 unionid。仅返回操作状态时为 StatusResponse。
        :rtype: AccountResponse[Code2SessionResponse]

        适用账号：小程序、小游戏。
        官方页面：https://developers.weixin.qq.com/miniprogram/dev/server/API/user-login/api_code2session.html
        Markdown：https://developers.weixin.qq.com/miniprogram/dev/server/API/user-login/api_code2session.md
        """
        return self._request(
            "GET",
            "/sns/jscode2session",
            params=parse_query(
                Code2SessionParams,
                {
                    "appid": self.client._require_credential("app_id"),
                    "secret": self.client._require_credential("secret_id"),
                    "js_code": js_code,
                    "grant_type": "authorization_code",
                },
            ),
            inject_access_token=False,
            allow_retry=False,
            result_processor=account_response_parser(Code2SessionResponse),
        )

    @validate_request
    def resetusersessionkey(
        self,
        openid: str,
        signature: Optional[str] = None,
        *,
        session_key: Optional[str] = None,
        sig_method: str = "hmac_sha256",
    ) -> AccountResponse[ResetUserSessionKeyResponse]:
        """接口英文名：ResetUserSessionKey

        该接口用于重置登录态。

        :param openid: 用户唯一标识符。
        :type openid: str
        :param signature: 用户登录态签名，用session_key对空字符串签名得到的结果。
        :type signature: Optional[str]
        :param session_key: 当前用户的会话密钥，用于由 Client 计算签名。
        :type session_key: Optional[str]
        :param sig_method: 用户登录态签名的哈希方法，目前只支持 hmac_sha256。
        :type sig_method: str
        :returns: ResetUserSessionKeyResponse 对象，包含 openid、session_key。仅返回操作状态时为 StatusResponse。
        :rtype: AccountResponse[ResetUserSessionKeyResponse]

        适用账号：小程序、小游戏。
        调用凭据：access_token 或 authorizer_access_token。
        官方页面：https://developers.weixin.qq.com/miniprogram/dev/server/API/user-login/api_resetusersessionkey.html
        Markdown：https://developers.weixin.qq.com/miniprogram/dev/server/API/user-login/api_resetusersessionkey.md
        """
        return self._request(
            "GET",
            "/wxa/resetusersessionkey",
            params=parse_query(
                SessionSignatureParams,
                {
                    "openid": openid,
                    "signature": self.client._session_signature(session_key, signature),
                    "sig_method": sig_method,
                },
            ),
            allow_retry=False,
            result_processor=account_response_parser(ResetUserSessionKeyResponse),
        )
