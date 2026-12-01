from typing import Optional

from pydantic import Field

from wechat_sdk.core.models import BaseRequest, BaseResponse
from wechat_sdk.core.models import StatusResponse as StatusResponse


class GetPhoneNumberPhoneInfoWatermark(BaseResponse):
    timestamp: Optional[int] = Field(None, description="用户获取手机号操作的时间戳")
    app_id: Optional[str] = Field(None, alias="appid", description="小程序appid")


class GetPhoneNumberPhoneInfo(BaseResponse):
    phone_number: Optional[str] = Field(
        None, alias="phoneNumber", description="用户绑定的手机号（国外手机号会有区号）"
    )
    pure_phone_number: Optional[str] = Field(
        None, alias="purePhoneNumber", description="没有区号的手机号"
    )
    country_code: Optional[str] = Field(None, alias="countryCode", description="区号")
    watermark: Optional[GetPhoneNumberPhoneInfoWatermark] = Field(
        None, description="数据水印"
    )


class GetPhoneNumberResponse(BaseResponse):
    phone_info: Optional[GetPhoneNumberPhoneInfo] = Field(
        None, description="用户手机号信息"
    )


class GetPhoneNumberRequest(BaseRequest):
    code: str = Field(description="手机号获取凭证。")
    open_id: Optional[str] = Field(
        None,
        alias="openid",
        description="用户openid， 填入后会校验openid和code的绑定关系，并在不匹配时报错。",
    )
