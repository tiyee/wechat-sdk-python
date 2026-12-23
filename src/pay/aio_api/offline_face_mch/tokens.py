# Generated from src/pay/api/offline_face_mch/tokens.py by tools/generate_aio_api.py.
"""微信支付刷脸商户令牌接口."""

from typing import Optional

from ....core.request import validate_request
from ....core.responses import response_parser
from ..._resource import JSON, PayResource
from ...models.offline_face_mch.tokens import (
    CreateTokenRequest,
    CreateTokenResponse,
)


class TokensAPI(PayResource):
    """微信支付刷脸商户令牌接口."""

    @validate_request
    async def create_token(
        self, *, scene: str, web_init_data: Optional[JSON] = None
    ) -> CreateTokenResponse:
        """接口英文名：POST /v3/offlinefacemch/tokens.

        该接口用于获取校园刷脸授权凭证。

        Args:
            scene (str): 使用场景。
            web_init_data (Optional[JSON]): 小程序/h5鉴权场景初始化数据。

        Returns:
            CreateTokenResponse: token 表示授权凭证。

        Notes:
            https://pay.weixin.qq.com/wiki/doc/wxfacepay/develop/k12-development-guidelines.html
        """
        return await self._arequest(
            "POST",
            "/v3/offlinefacemch/tokens",
            json=CreateTokenRequest(
                scene=scene, web_init_data=web_init_data
            ).to_payload(),
            result_processor=response_parser(CreateTokenResponse),
        )
