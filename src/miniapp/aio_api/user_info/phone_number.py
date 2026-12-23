# Generated from src/miniapp/api/user_info/phone_number.py by tools/generate_aio_api.py.
"""小程序用户手机号接口."""

from typing import Optional

from ....core.request import renamed_keywords, validate_request
from ....core.responses import response_parser
from ...models.user_info.phone_number import (
    GetPhoneNumberRequest,
    GetPhoneNumberResponse,
)
from .._base import MiniAppAPI


class PhoneNumberAPI(MiniAppAPI):
    """小程序用户手机号接口."""

    @renamed_keywords(openid="open_id")
    @validate_request
    async def get_phone_number(
        self,
        code: str,
        *,
        open_id: Optional[str] = None,
    ) -> GetPhoneNumberResponse:
        """接口英文名：getPhoneNumber.

        该接口用于获取手机号。

        Args:
            code (str): 手机号获取凭证。
            open_id (Optional[str]): 用户openid， 填入后会校验openid和code的绑定关系，并在不匹配时报错。

        Returns:
            GetPhoneNumberResponse: phone_info 表示用户手机号信息。

        Notes:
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
