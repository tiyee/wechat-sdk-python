from typing import Optional

from pydantic import Field

from wechat_sdk.core.models import BaseRequest, BaseResponse


class GetAuthorizationParams(BaseRequest):
    app_id: str = Field(
        alias="appid", max_length=128, min_length=1, description="小程序AppID"
    )


class GetAuthorizationResponse(BaseResponse):
    open_id: str = Field(alias="openid", max_length=64, description="顾客OpenID")
    authorize_state: str = Field(description="授权状态")
    authorize_time: Optional[str] = Field(None, max_length=32, description="授权时间")
    deauthorize_time: Optional[str] = Field(
        None, max_length=32, description="取消授权时间"
    )
