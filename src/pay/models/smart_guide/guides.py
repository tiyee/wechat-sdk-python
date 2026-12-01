from typing import Optional

from pydantic import Field

from wechat_sdk.core.models import BaseRequest, BaseResponse
from wechat_sdk.core.models import EmptyResponse as EmptyResponse


class GetGuidesParams(BaseRequest):
    store_id: int = Field(description="门店ID")
    user_id: Optional[str] = Field(
        None, alias="userid", max_length=64, description="企业微信的员工ID"
    )
    mobile: Optional[str] = Field(None, description="手机号码")
    work_id: Optional[str] = Field(None, description="工号")
    limit: Optional[int] = Field(None, ge=0, le=10, description="最大资源条数")
    offset: Optional[int] = Field(None, ge=0, description="请求资源起始位置")


class GetGuidesData(BaseResponse):
    guide_id: Optional[str] = Field(None, description="服务人员ID")
    store_id: Optional[int] = Field(None, description="门店ID")
    name: Optional[str] = Field(None, description="服务人员姓名")
    mobile: Optional[str] = Field(None, description="手机号码")
    user_id: Optional[str] = Field(None, alias="userid", description="企业微信的员工ID")
    work_id: Optional[str] = Field(None, description="工号")


class GetGuidesResponse(BaseResponse):
    data: Optional[list[GetGuidesData]] = Field(None, description="服务人员列表")
    total_count: Optional[int] = Field(None, description="服务人员数量")
    limit: Optional[int] = Field(None, description="最大资源条数")
    offset: Optional[int] = Field(None, description="请求资源起始位置")


class CreateGuideResponse(BaseResponse):
    guide_id: str = Field(max_length=64, description="服务人员ID")


class CreateGuideRequest(BaseRequest):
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
    name: Optional[str] = Field(None, description="服务人员姓名。")
    mobile: Optional[str] = Field(None, description="服务人员手机号码。")
    qr_code: Optional[str] = Field(None, description="服务人员二维码URL。")
    avatar: Optional[str] = Field(None, description="服务人员头像URL。")
    group_qr_code: Optional[str] = Field(
        None, alias="group_qrcode", description="群二维码URL。"
    )


class AssignRequest(BaseRequest):
    out_trade_no: str = Field(description="商户订单号。")
