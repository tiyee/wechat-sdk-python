# Generated from src/pay/api/offline_face_mch/tokens.py by tools/generate_aio_api.py.
from typing import Optional

from wechat_sdk.core.request import validate_request
from wechat_sdk.core.responses import response_parser
from wechat_sdk.pay._resource import JSON, PayResource
from wechat_sdk.pay.models.offline_face_mch.tokens import (
    CreateTokenRequest,
    CreateTokenResponse,
)


class TokensAPI(PayResource):
    @validate_request
    async def create_token(
        self, *, scene: str, web_init_data: Optional[JSON] = None
    ) -> CreateTokenResponse:
        """接口英文名：POST /v3/offlinefacemch/tokens

        该接口用于获取校园刷脸授权凭证。

        :param scene: 使用场景。
        :type scene: str
        :param web_init_data: 小程序/h5鉴权场景初始化数据。
        :type web_init_data: Optional[JSON]
        :returns: CreateTokenResponse 对象中的 token 表示授权凭证。
        :rtype: CreateTokenResponse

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
