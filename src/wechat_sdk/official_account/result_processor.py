"""公众号结果处理：检查 errcode、返回完整结果、保存网页授权凭据。"""

from typing import Callable, TypeVar

from wechat_sdk.official_account.models.webdev.access import (
    SnsAccessTokenResponse,
    SnsRefreshTokenResponse,
)

from ..core.responses import AccountResponse, with_status_response
from ..core.result_processor import AccountResultProcessor

OAuthT = TypeVar("OAuthT", SnsAccessTokenResponse, SnsRefreshTokenResponse)


class ResultProcessor(AccountResultProcessor):
    def oauth_token(self, data):
        """缓存低层 request() 已解码的网页授权结果。"""
        openid = data.get("openid")
        token = data.get("access_token")
        if isinstance(openid, str) and isinstance(token, str):
            self.client._store_oauth_token(openid, token)
        return data

    def oauth_response_parser(
        self, model_class: type[OAuthT]
    ) -> Callable[[object], AccountResponse[OAuthT]]:
        """校验授权响应后缓存凭据，返回完整模型。"""

        def process(data: object) -> OAuthT:
            result = model_class.model_validate(data)
            self.client._store_oauth_token(result.openid, result.access_token)
            return result

        return with_status_response(process)
