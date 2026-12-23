"""微信支付商家转账单的数据模型."""

from typing import Optional

from pydantic import Field

from .....core.models import (
    BaseRequest,
    BaseResponse,
    JSONObject,
    RequestFields,
    RequestObject,
)


class TransferSceneReportInfosFields(RequestFields, total=False):
    """转账场景报备信息条目.

    Attributes:
        info_type: 信息类型。
        info_content: 信息内容。
    """

    info_type: Optional[str]
    info_content: Optional[str]


class UserRecvStyleFields(RequestFields, total=False):
    """用户收款样式的字段.

    Attributes:
        type: 用户收款样式类型。
    """

    type: Optional[str]


class AuthorizationInfoFields(RequestFields, total=False):
    """免确认收款授权信息.

    Attributes:
        user_display_name: 用户显示名称。
        out_authorization_no: 商户授权单号。
        authorization_notify_url: 免确认收款授权结果通知地址。
    """

    user_display_name: Optional[str]
    out_authorization_no: Optional[str]
    authorization_notify_url: Optional[str]


class CreateTransferResponse(BaseResponse):
    """发起转账的响应数据.

    Attributes:
        out_bill_no: 商户单号。
        transfer_bill_no: 微信转账单号。
        create_time: 单据创建时间。
        state: 单据状态。
        package_info: 跳转领取页面的package信息。
    """

    out_bill_no: str = Field(max_length=32, description="商户单号")
    transfer_bill_no: str = Field(max_length=64, description="微信转账单号")
    create_time: str = Field(description="单据创建时间")
    state: str = Field(description="单据状态")
    package_info: Optional[str] = Field(None, description="跳转领取页面的package信息")


class GetTransferResponse(BaseResponse):
    """按商户或微信转账单号查询转账单的响应数据.

    Attributes:
        mch_id: 商户号。
        out_bill_no: 商户单号。
        transfer_bill_no: 微信转账单号。
        app_id: 商户AppID。协议字段为 appid。
        state: 单据状态。
        transfer_amount: 转账金额。
        transfer_remark: 转账备注。
        fail_reason: 失败原因。
        open_id: 收款用户OpenID。协议字段为 openid。
        user_name: 收款用户姓名。
        create_time: 单据创建时间。
        update_time: 最后一次状态变更时间。
    """

    mch_id: str = Field(description="商户号")
    out_bill_no: str = Field(max_length=32, description="商户单号")
    transfer_bill_no: str = Field(description="微信转账单号")
    app_id: str = Field(alias="appid", description="商户AppID")
    state: str = Field(description="单据状态")
    transfer_amount: int = Field(description="转账金额")
    transfer_remark: str = Field(max_length=32, description="转账备注")
    fail_reason: Optional[str] = Field(None, description="失败原因")
    open_id: Optional[str] = Field(
        None, alias="openid", max_length=64, description="收款用户OpenID"
    )
    user_name: Optional[str] = Field(None, description="收款用户姓名")
    create_time: str = Field(description="单据创建时间")
    update_time: str = Field(description="最后一次状态变更时间")


class CancelResponse(BaseResponse):
    """撤销转账的响应数据.

    Attributes:
        out_bill_no: 商户单号。
        transfer_bill_no: 微信转账单号。
        state: 单据状态。
        update_time: 最后一次单据状态变更时间。
    """

    out_bill_no: str = Field(max_length=32, description="商户单号")
    transfer_bill_no: str = Field(max_length=64, description="微信转账单号")
    state: str = Field(description="单据状态")
    update_time: str = Field(description="最后一次单据状态变更时间")


class PreTransferWithAuthorizationResponse(BaseResponse):
    """发起转账并完成免确认收款授权的响应数据.

    Attributes:
        out_bill_no: 商户单号。
        transfer_bill_no: 微信转账单号。
        create_time: 单据创建时间。
        state: 单据状态。
        package_info: 跳转领取页面的package信息。
        user_display_name: 用户展示昵称。
        out_authorization_no: 商户侧授权单号。
    """

    out_bill_no: str = Field(max_length=32, description="商户单号")
    transfer_bill_no: str = Field(max_length=64, description="微信转账单号")
    create_time: str = Field(description="单据创建时间")
    state: str = Field(description="单据状态")
    package_info: Optional[str] = Field(None, description="跳转领取页面的package信息")
    user_display_name: Optional[str] = Field(None, description="用户展示昵称")
    out_authorization_no: Optional[str] = Field(None, description="商户侧授权单号")


class TransferResponse(BaseResponse):
    """用户授权后转账的响应数据.

    Attributes:
        mch_id: 商户号。
        out_bill_no: 商户单号。
        transfer_bill_no: 微信转账单号。
        app_id: 商户AppID。协议字段为 appid。
        state: 单据状态。
        transfer_amount: 转账金额。
        transfer_remark: 转账备注。
        fail_reason: 失败原因。
        user_name: 收款用户姓名。
        create_time: 单据创建时间。
        update_time: 最后一次状态变更时间。
    """

    mch_id: str = Field(description="商户号")
    out_bill_no: str = Field(max_length=32, description="商户单号")
    transfer_bill_no: str = Field(description="微信转账单号")
    app_id: str = Field(alias="appid", description="商户AppID")
    state: str = Field(description="单据状态")
    transfer_amount: int = Field(description="转账金额")
    transfer_remark: str = Field(max_length=32, description="转账备注")
    fail_reason: Optional[str] = Field(None, description="失败原因")
    user_name: Optional[str] = Field(None, description="收款用户姓名")
    create_time: str = Field(description="单据创建时间")
    update_time: str = Field(description="最后一次状态变更时间")


class CreateTransferRequest(BaseRequest):
    """发起转账的请求参数.

    Attributes:
        app_id: 调用账号的 AppID。协议字段为 appid。
        out_bill_no: 商户单号。
        transfer_scene_id: 转账场景ID。
        open_id: 收款用户OpenID。协议字段为 openid。
        user_name: 收款用户姓名。
        transfer_amount: 转账金额。
        transfer_remark: 转账备注。
        notify_url: 通知地址。
        user_recv_perception: 用户收款感知。
        transfer_scene_report_infos: 转账场景报备信息。
        user_recv_style: 用户收款样式。
    """

    app_id: str = Field(alias="appid", description="调用账号的 AppID")
    out_bill_no: str = Field(description="商户单号。")
    transfer_scene_id: str = Field(description="转账场景ID。")
    open_id: str = Field(alias="openid", description="收款用户OpenID。")
    user_name: Optional[str] = Field(None, description="收款用户姓名。")
    transfer_amount: int = Field(description="转账金额。")
    transfer_remark: str = Field(description="转账备注。")
    notify_url: Optional[str] = Field(None, description="通知地址。")
    user_recv_perception: Optional[str] = Field(None, description="用户收款感知。")
    transfer_scene_report_infos: list[RequestObject[TransferSceneReportInfosFields]] = (
        Field(description="转账场景报备信息。")
    )
    user_recv_style: Optional[RequestObject[UserRecvStyleFields]] = Field(
        None, description="用户收款样式。"
    )


class PreTransferWithAuthorizationRequest(BaseRequest):
    """发起转账并完成免确认收款授权的请求参数.

    Attributes:
        app_id: 调用账号的 AppID。协议字段为 appid。
        out_bill_no: 商户单号。
        transfer_scene_id: 转账场景ID。
        open_id: 收款用户OpenID。协议字段为 openid。
        user_name: 收款用户姓名。
        transfer_amount: 转账金额。
        transfer_remark: 转账备注。
        notify_url: 通知地址。
        user_recv_perception: 用户收款感知。
        transfer_scene_report_infos: 转账场景报备信息。
        authorization_info: 免确认收款授权信息。
    """

    app_id: str = Field(alias="appid", description="调用账号的 AppID")
    out_bill_no: str = Field(description="商户单号。")
    transfer_scene_id: str = Field(description="转账场景ID。")
    open_id: str = Field(alias="openid", description="收款用户OpenID。")
    user_name: Optional[str] = Field(None, description="收款用户姓名。")
    transfer_amount: int = Field(description="转账金额。")
    transfer_remark: str = Field(description="转账备注。")
    notify_url: Optional[str] = Field(None, description="通知地址。")
    user_recv_perception: Optional[str] = Field(None, description="用户收款感知。")
    transfer_scene_report_infos: Optional[
        list[RequestObject[TransferSceneReportInfosFields]]
    ] = Field(None, description="转账场景报备信息。")
    authorization_info: Optional[RequestObject[AuthorizationInfoFields]] = Field(
        None, description="免确认收款授权信息。"
    )


class TransferRequest(BaseRequest):
    """用户授权后转账的请求参数.

    Attributes:
        app_id: 调用账号的 AppID。协议字段为 appid。
        out_bill_no: 商户单号。
        transfer_scene_id: 转账场景ID。
        user_name: 收款用户姓名。
        transfer_amount: 转账金额。
        transfer_remark: 转账备注。
        user_recv_perception: 用户收款感知。
        transfer_scene_report_infos: 每项包含 info_type（信息类型）和 info_content（该类型的报备内容），均为必填字符串，按 transfer_scene_id 对应的场景填写。
        authorization_id: 微信免确认收款授权单号，与 out_authorization_no 二选一。
        out_authorization_no: 商户生成的授权单号，与 authorization_id 二选一。
    """

    app_id: str = Field(alias="appid", description="调用账号的 AppID")
    out_bill_no: str = Field(description="商户单号。")
    transfer_scene_id: str = Field(description="转账场景ID。")
    user_name: Optional[str] = Field(None, description="收款用户姓名。")
    transfer_amount: int = Field(description="转账金额。")
    transfer_remark: str = Field(description="转账备注。")
    user_recv_perception: Optional[str] = Field(None, description="用户收款感知。")
    transfer_scene_report_infos: list[JSONObject] = Field(
        description="每项包含 info_type（信息类型）和 info_content（该类型的报备内容），均为必填字符串，按 transfer_scene_id 对应的场景填写。"
    )
    authorization_id: Optional[str] = Field(
        None, description="微信免确认收款授权单号，与 out_authorization_no 二选一。"
    )
    out_authorization_no: Optional[str] = Field(
        None, description="商户生成的授权单号，与 authorization_id 二选一。"
    )
