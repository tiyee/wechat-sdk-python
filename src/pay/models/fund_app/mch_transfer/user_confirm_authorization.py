from typing import Optional

from pydantic import Field

from .....core.models import (
    BaseRequest,
    BaseResponse,
    RequestFields,
    RequestObject,
)


class SceneInfoFields(RequestFields, total=False):
    client_ip: Optional[str]
    device_id: Optional[str]
    device_type: Optional[str]


class GetAuthorizationParams(BaseRequest):
    is_display_authorization: Optional[bool] = Field(
        None, description="是否展示用户授权信息"
    )


class CreateAuthorizationResponse(BaseResponse):
    out_authorization_no: str = Field(max_length=32, description="商户侧授权单号")
    state: str = Field(description="授权状态")
    create_time: str = Field(description="单据创建时间")
    package_info: str = Field(description="跳转授权页面的package信息")


class GetAuthorizationCloseInfo(BaseResponse):
    close_time: str = Field(max_length=32, description="关闭时间")
    close_reason: str = Field(description="免确认收款授权的原因")


class GetAuthorizationResponse(BaseResponse):
    out_authorization_no: str = Field(max_length=32, description="商户侧授权单号")
    app_id: str = Field(alias="appid", max_length=32, description="商户AppID")
    open_id: str = Field(alias="openid", max_length=64, description="收款用户OpenID")
    user_display_name: str = Field(max_length=32, description="用户展示昵称")
    authorization_id: Optional[str] = Field(
        None, max_length=32, description="微信免确认收款授权单号"
    )
    state: str = Field(description="授权状态")
    authorize_time: Optional[str] = Field(
        None, max_length=32, description="用户确认授权的时间"
    )
    close_info: Optional[GetAuthorizationCloseInfo] = Field(
        None, description="免确认收款授权的关闭信息"
    )
    transfer_scene_id: Optional[str] = Field(
        None, max_length=36, description="转账场景ID"
    )
    user_recv_perception: Optional[str] = Field(
        None, max_length=256, description="用户收款感知"
    )
    create_time: Optional[str] = Field(None, description="单据创建时间")
    package_info: Optional[str] = Field(
        None, max_length=512, description="跳转授权信息页的package信息"
    )


class CloseResponse(BaseResponse):
    out_authorization_no: str = Field(max_length=32, description="商户侧授权单号")
    app_id: str = Field(alias="appid", max_length=32, description="商户AppID")
    open_id: str = Field(alias="openid", max_length=64, description="收款用户OpenID")
    user_display_name: str = Field(max_length=32, description="用户展示昵称")
    authorization_id: Optional[str] = Field(
        None, max_length=32, description="微信免确认收款授权单号"
    )
    state: str = Field(description="授权状态")
    authorize_time: Optional[str] = Field(
        None, max_length=32, description="用户确认授权的时间"
    )
    close_info: Optional[GetAuthorizationCloseInfo] = Field(
        None, description="免确认收款授权的关闭信息"
    )
    transfer_scene_id: Optional[str] = Field(
        None, max_length=36, description="转账场景ID"
    )
    user_recv_perception: Optional[str] = Field(
        None, max_length=256, description="用户收款感知"
    )
    create_time: Optional[str] = Field(None, description="单据创建时间")


class CreateAuthorizationRequest(BaseRequest):
    out_authorization_no: str = Field(description="商户侧授权单号。")
    app_id: str = Field(alias="appid", description="调用账号的 AppID")
    open_id: str = Field(alias="openid", description="收款用户OpenID。")
    transfer_scene_id: str = Field(description="转账场景ID。")
    user_display_name: str = Field(description="用户展示名称。")
    user_recv_perception: Optional[str] = Field(None, description="用户收款感知。")
    authorization_notify_url: str = Field(description="授权结果通知地址。")
    scene_info: Optional[RequestObject[SceneInfoFields]] = Field(
        None, description="场景信息。"
    )
