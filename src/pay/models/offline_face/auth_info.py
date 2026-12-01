from typing import Optional

from pydantic import Field

from wechat_sdk.core.models import BaseRequest, BaseResponse


class GetAuthInfoResponse(BaseResponse):
    auth_info: str = Field(alias="authinfo", description="授权信息")


class GetAuthInfoRequest(BaseRequest):
    sp_app_id: str = Field(alias="sp_appid", description="sp_appid")
    sub_mch_id: str = Field(alias="sub_mchid", description="子商户号。")
    device_id: str = Field(description="设备id。")
    raw_data: str = Field(
        description="微信人脸 SDK 返回的终端初始化数据，按原字符串传入。"
    )
    organization_id: str = Field(description="机构id。")
    sub_app_id: Optional[str] = Field(None, alias="sub_appid", description="子appid。")
