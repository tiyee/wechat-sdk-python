# Generated from src/miniapp/api/user_info/phone_number.py by tools/generate_aio_api.py.
from typing import Optional

from wechat_sdk.core.request import renamed_keywords, validate_request
from wechat_sdk.core.responses import response_parser
from wechat_sdk.miniapp.aio_api._base import MiniAppAPI
from wechat_sdk.miniapp.models.user_info.phone_number import (
    GetPhoneNumberRequest,
    GetPhoneNumberResponse,
)


class PhoneNumberAPI(MiniAppAPI):
    @renamed_keywords(openid="open_id")
    @validate_request
    async def get_phone_number(
        self,
        code: str,
        *,
        open_id: Optional[str] = None,
    ) -> GetPhoneNumberResponse:
        """接口英文名：getPhoneNumber

        该接口用于获取手机号。

        :param code: 手机号获取凭证。
        :type code: str
        :param open_id: 用户openid， 填入后会校验openid和code的绑定关系，并在不匹配时报错。
        :type open_id: Optional[str]
        :returns: GetPhoneNumberResponse 对象中的 phone_info 表示用户手机号信息。
        :rtype: GetPhoneNumberResponse

        适用账号：小程序、小游戏。
        调用凭据：access_token 或 authorizer_access_token。
        支持服务通信二次加密与签名。
        官方页面：https://developers.weixin.qq.com/miniprogram/dev/server/API/user-info/phone-number/api_getphonenumber.html
        Markdown：https://developers.weixin.qq.com/miniprogram/dev/server/API/user-info/phone-number/api_getphonenumber.md
        """
        return await self._encryptable_request(
            "POST",
            "/wxa/business/getuserphonenumber",
            json=GetPhoneNumberRequest(code=code, openid=open_id).to_payload(),
            result_processor=response_parser(GetPhoneNumberResponse),
        )
