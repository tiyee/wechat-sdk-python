"""微信支付智慧商圈用户授权的数据模型."""

from typing import Optional

from pydantic import Field

from ....core.models import BaseRequest, BaseResponse


class GetAuthorizationParams(BaseRequest):
    """商圈会员积分服务授权查询的查询参数.

    Attributes:
        app_id: 小程序AppID。协议字段为 appid。
    """

    app_id: str = Field(
        alias="appid", max_length=128, min_length=1, description="小程序AppID"
    )


class GetAuthorizationResponse(BaseResponse):
    """商圈会员积分服务授权查询的响应数据.

    Attributes:
        open_id: 顾客OpenID。协议字段为 openid。
        authorize_state: 授权状态。
        authorize_time: 授权时间。
        deauthorize_time: 取消授权时间。
    """

    open_id: str = Field(alias="openid", max_length=64, description="顾客OpenID")
    authorize_state: str = Field(description="授权状态")
    authorize_time: Optional[str] = Field(None, max_length=32, description="授权时间")
    deauthorize_time: Optional[str] = Field(
        None, max_length=32, description="取消授权时间"
    )
