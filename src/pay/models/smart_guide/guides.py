"""微信支付智慧导购员的数据模型."""

from typing import Optional

from pydantic import Field

from ....core.models import BaseRequest, BaseResponse
from ....core.models import EmptyResponse as EmptyResponse


class GetGuidesParams(BaseRequest):
    """服务人员查询的查询参数.

    Attributes:
        store_id: 门店ID。
        user_id: 企业微信的员工ID。协议字段为 userid。
        mobile: 手机号码。
        work_id: 工号。
        limit: 最大资源条数。
        offset: 请求资源起始位置。
    """

    store_id: int = Field(description="门店ID")
    user_id: Optional[str] = Field(
        None, alias="userid", max_length=64, description="企业微信的员工ID"
    )
    mobile: Optional[str] = Field(None, description="手机号码")
    work_id: Optional[str] = Field(None, description="工号")
    limit: Optional[int] = Field(None, ge=0, le=10, description="最大资源条数")
    offset: Optional[int] = Field(None, ge=0, description="请求资源起始位置")


class GetGuidesData(BaseResponse):
    """服务人员条目.

    Attributes:
        guide_id: 服务人员ID。
        store_id: 门店ID。
        name: 服务人员姓名。
        mobile: 手机号码。
        user_id: 企业微信的员工ID。协议字段为 userid。
        work_id: 工号。
    """

    guide_id: Optional[str] = Field(None, description="服务人员ID")
    store_id: Optional[int] = Field(None, description="门店ID")
    name: Optional[str] = Field(None, description="服务人员姓名")
    mobile: Optional[str] = Field(None, description="手机号码")
    user_id: Optional[str] = Field(None, alias="userid", description="企业微信的员工ID")
    work_id: Optional[str] = Field(None, description="工号")


class GetGuidesResponse(BaseResponse):
    """服务人员查询的响应数据.

    Attributes:
        data: 服务人员列表。
        total_count: 服务人员数量。
        limit: 最大资源条数。
        offset: 请求资源起始位置。
    """

    data: Optional[list[GetGuidesData]] = Field(None, description="服务人员列表")
    total_count: Optional[int] = Field(None, description="服务人员数量")
    limit: Optional[int] = Field(None, description="最大资源条数")
    offset: Optional[int] = Field(None, description="请求资源起始位置")


class CreateGuideResponse(BaseResponse):
    """服务人员注册的响应数据.

    Attributes:
        guide_id: 服务人员ID。
    """

    guide_id: str = Field(max_length=64, description="服务人员ID")


class CreateGuideRequest(BaseRequest):
    """服务人员注册的请求参数.

    Attributes:
        corp_id: 企业ID。协议字段为 corpid。
        store_id: 门店ID。
        user_id: 企业微信的员工ID。协议字段为 userid。
        name: 企业微信的员工姓名。
        mobile: 手机号码。
        qr_code: 员工个人二维码URL。
        avatar: 头像URL。
        group_qr_code: 群二维码URL。协议字段为 group_qrcode。
    """

    corp_id: str = Field(alias="corpid", description="企业ID。")
    store_id: int = Field(description="门店ID。")
    user_id: str = Field(alias="userid", description="企业微信的员工ID。")
    name: str = Field(description="企业微信的员工姓名。")
    mobile: str = Field(description="手机号码。")
    qr_code: str = Field(description="员工个人二维码URL。")
    avatar: str = Field(description="头像URL。")
    group_qr_code: Optional[str] = Field(
        None, alias="group_qrcode", description="群二维码URL。"
    )


class UpdateGuideRequest(BaseRequest):
    """服务人员更新的请求参数.

    Attributes:
        name: 服务人员姓名。
        mobile: 服务人员手机号码。
        qr_code: 服务人员二维码URL。
        avatar: 服务人员头像URL。
        group_qr_code: 群二维码URL。协议字段为 group_qrcode。
    """

    name: Optional[str] = Field(None, description="服务人员姓名。")
    mobile: Optional[str] = Field(None, description="服务人员手机号码。")
    qr_code: Optional[str] = Field(None, description="服务人员二维码URL。")
    avatar: Optional[str] = Field(None, description="服务人员头像URL。")
    group_qr_code: Optional[str] = Field(
        None, alias="group_qrcode", description="群二维码URL。"
    )


class AssignRequest(BaseRequest):
    """为订单分配服务人员的请求参数.

    Attributes:
        out_trade_no: 商户订单号。
    """

    out_trade_no: str = Field(description="商户订单号。")
