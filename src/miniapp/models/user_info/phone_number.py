"""小程序用户手机号的数据模型."""

from typing import Optional

from pydantic import Field

from ....core.models import BaseRequest, BaseResponse
from ....core.models import StatusResponse as StatusResponse


class GetPhoneNumberPhoneInfoWatermark(BaseResponse):
    """数据水印的字段.

    Attributes:
        timestamp: 用户获取手机号操作的时间戳。
        app_id: 小程序appid。
    """

    timestamp: Optional[int] = Field(None, description="用户获取手机号操作的时间戳")
    app_id: Optional[str] = Field(None, alias="appid", description="小程序appid")


class GetPhoneNumberPhoneInfo(BaseResponse):
    """用户手机号信息.

    Attributes:
        phone_number: 用户绑定的手机号（国外手机号会有区号）。协议字段为 phoneNumber。
        pure_phone_number: 没有区号的手机号。协议字段为 purePhoneNumber。
        country_code: 区号。协议字段为 countryCode。
        watermark: 数据水印。
    """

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
    """获取手机号的响应数据.

    Attributes:
        phone_info: 用户手机号信息。
    """

    phone_info: Optional[GetPhoneNumberPhoneInfo] = Field(
        None, description="用户手机号信息"
    )


class GetPhoneNumberRequest(BaseRequest):
    """获取手机号的请求参数.

    Attributes:
        code: 手机号获取凭证。
        open_id: 用户openid， 填入后会校验openid和code的绑定关系，并在不匹配时报错。
    """

    code: str = Field(description="手机号获取凭证。")
    open_id: Optional[str] = Field(
        None,
        alias="openid",
        description="用户openid， 填入后会校验openid和code的绑定关系，并在不匹配时报错。",
    )
