from typing import Optional

from pydantic import Field

from wechat_sdk.core.models import BaseRequest, BaseResponse


class GetAuthInfoResponse(BaseResponse):
    authinfo: str = Field(description="授权信息")


class GetAuthInfoRequest(BaseRequest):
    sp_appid: str = Field(description="sp_appid")
    sub_mchid: str = Field(description="子商户号。")
    device_id: str = Field(description="设备id。")
    raw_data: str = Field(
        description="微信人脸 SDK 返回的终端初始化数据，按原字符串传入。"
    )
    organization_id: str = Field(description="机构id。")
    sub_appid: Optional[str] = Field(None, description="子appid。")
