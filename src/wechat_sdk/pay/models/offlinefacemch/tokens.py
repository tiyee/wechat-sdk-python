from typing import Optional

from pydantic import Field

from wechat_sdk.core.models import BaseRequest, BaseResponse, JSONObject


class CreateTokenResponse(BaseResponse):
    token: str = Field(description="授权凭证")


class CreateTokenRequest(BaseRequest):
    scene: str = Field(description="使用场景。")
    web_init_data: Optional[JSONObject] = Field(
        None, description="小程序/h5鉴权场景初始化数据。"
    )
