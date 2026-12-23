"""微信支付线下刷脸授权信息的数据模型."""

from typing import Optional

from pydantic import Field

from ....core.models import BaseRequest, BaseResponse


class GetAuthInfoResponse(BaseResponse):
    """获取校园终端刷脸凭证的响应数据.

    Attributes:
        auth_info: 授权信息。协议字段为 authinfo。
    """

    auth_info: str = Field(alias="authinfo", description="授权信息")


class GetAuthInfoRequest(BaseRequest):
    """获取校园终端刷脸凭证的请求参数.

    Attributes:
        sp_app_id: 服务商应用标识。协议字段为 sp_appid。
        sub_mch_id: 子商户号。协议字段为 sub_mchid。
        device_id: 设备id。
        raw_data: 微信人脸 SDK 返回的终端初始化数据，按原字符串传入。
        organization_id: 机构id。
        sub_app_id: 子appid。协议字段为 sub_appid。
    """

    sp_app_id: str = Field(alias="sp_appid", description="sp_appid")
    sub_mch_id: str = Field(alias="sub_mchid", description="子商户号。")
    device_id: str = Field(description="设备id。")
    raw_data: str = Field(
        description="微信人脸 SDK 返回的终端初始化数据，按原字符串传入。"
    )
    organization_id: str = Field(description="机构id。")
    sub_app_id: Optional[str] = Field(None, alias="sub_appid", description="子appid。")
