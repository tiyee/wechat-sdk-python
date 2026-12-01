"""公众号结果处理：检查 errcode、返回完整结果、保存网页授权凭据。"""

from typing import Callable, TypeVar

from wechat_sdk.official_account.models.web_dev.access import (
    SnsAccessTokenResponse,
    SnsRefreshTokenResponse,
)

from ..core.result_processor import AccountResultProcessor

OAuthT = TypeVar("OAuthT", SnsAccessTokenResponse, SnsRefreshTokenResponse)


class ResultProcessor(AccountResultProcessor):
    def oauth_token(self, data):
        """缓存低层 request() 已解码的网页授权结果。"""
        openid = data.get("openid")
        token = data.get("access_token")
        expires_in = data.get("expires_in", 7200)
        if (
            isinstance(openid, str)
            and isinstance(token, str)
            and type(expires_in) is int
        ):
            self.client._store_oauth_token(openid, token, expires_in)
        return data

    def oauth_response_parser(
        self, model_class: type[OAuthT]
    ) -> Callable[[object], OAuthT]:
        """校验授权响应后缓存凭据，返回完整模型。"""

        def process(data: object) -> OAuthT:
            result = model_class.model_validate(data)
            self.client._store_oauth_token(
                result.open_id, result.access_token, result.expires_in
            )
            return result

        return process
