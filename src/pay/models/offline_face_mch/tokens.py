"""微信支付刷脸商户令牌的数据模型."""

from typing import Optional

from pydantic import Field

from ....core.models import BaseRequest, BaseResponse, JSONObject


class CreateTokenResponse(BaseResponse):
    """获取校园刷脸授权凭证的响应数据.

    Attributes:
        token: 授权凭证。
    """

    token: str = Field(description="授权凭证")


class CreateTokenRequest(BaseRequest):
    """获取校园刷脸授权凭证的请求参数.

    Attributes:
        scene: 使用场景。
        web_init_data: 小程序/h5鉴权场景初始化数据。
    """

    scene: str = Field(description="使用场景。")
    web_init_data: Optional[JSONObject] = Field(
        None, description="小程序/h5鉴权场景初始化数据。"
    )
