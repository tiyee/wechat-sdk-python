"""微信支付商家转账用户确认授权的数据模型."""

from typing import Optional

from pydantic import Field

from .....core.models import (
    BaseRequest,
    BaseResponse,
    RequestFields,
    RequestObject,
)


class SceneInfoFields(RequestFields, total=False):
    """场景信息.

    Attributes:
        client_ip: 客户端 IP 地址。
        device_id: 用户设备 ID。
        device_type: 用户设备类型。
    """

    client_ip: Optional[str]
    device_id: Optional[str]
    device_type: Optional[str]


class GetAuthorizationParams(BaseRequest):
    """商户单号查询授权结果的查询参数.

    Attributes:
        is_display_authorization: 是否展示用户授权信息。
    """

    is_display_authorization: Optional[bool] = Field(
        None, description="是否展示用户授权信息"
    )


class CreateAuthorizationResponse(BaseResponse):
    """发起免确认收款授权的响应数据.

    Attributes:
        out_authorization_no: 商户侧授权单号。
        state: 授权状态。
        create_time: 单据创建时间。
        package_info: 跳转授权页面的package信息。
    """

    out_authorization_no: str = Field(max_length=32, description="商户侧授权单号")
    state: str = Field(description="授权状态")
    create_time: str = Field(description="单据创建时间")
    package_info: str = Field(description="跳转授权页面的package信息")


class GetAuthorizationCloseInfo(BaseResponse):
    """免确认收款授权的关闭信息.

    Attributes:
        close_time: 关闭时间。
        close_reason: 免确认收款授权的原因。
    """

    close_time: str = Field(max_length=32, description="关闭时间")
    close_reason: str = Field(description="免确认收款授权的原因")


class GetAuthorizationResponse(BaseResponse):
    """商户单号查询授权结果的响应数据.

    Attributes:
        out_authorization_no: 商户侧授权单号。
        app_id: 商户AppID。协议字段为 appid。
        open_id: 收款用户OpenID。协议字段为 openid。
        user_display_name: 用户展示昵称。
        authorization_id: 微信免确认收款授权单号。
        state: 授权状态。
        authorize_time: 用户确认授权的时间。
        close_info: 免确认收款授权的关闭信息。
        transfer_scene_id: 转账场景ID。
        user_recv_perception: 用户收款感知。
        create_time: 单据创建时间。
        package_info: 跳转授权信息页的package信息。
    """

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
    """解除免确认收款授权的响应数据.

    Attributes:
        out_authorization_no: 商户侧授权单号。
        app_id: 商户AppID。协议字段为 appid。
        open_id: 收款用户OpenID。协议字段为 openid。
        user_display_name: 用户展示昵称。
        authorization_id: 微信免确认收款授权单号。
        state: 授权状态。
        authorize_time: 用户确认授权的时间。
        close_info: 免确认收款授权的关闭信息。
        transfer_scene_id: 转账场景ID。
        user_recv_perception: 用户收款感知。
        create_time: 单据创建时间。
    """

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
    """发起免确认收款授权的请求参数.

    Attributes:
        out_authorization_no: 商户侧授权单号。
        app_id: 调用账号的 AppID。协议字段为 appid。
        open_id: 收款用户OpenID。协议字段为 openid。
        transfer_scene_id: 转账场景ID。
        user_display_name: 用户展示名称。
        user_recv_perception: 用户收款感知。
        authorization_notify_url: 授权结果通知地址。
        scene_info: 场景信息。
    """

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
