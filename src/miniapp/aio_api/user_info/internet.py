# Generated from src/miniapp/api/user_info/internet.py by tools/generate_aio_api.py.
"""小程序用户信息网络接口."""

from typing import Optional

from ....core.request import (
    parse_query,
    renamed_keywords,
    validate_request,
)
from ....core.responses import response_parser
from ...models.user_info.internet import (
    GetUserEncryptKeyResponse,
    SessionSignatureParams,
)
from .._base import MiniAppAPI


class InternetAPI(MiniAppAPI):
    """小程序用户信息网络接口."""

    @renamed_keywords(openid="open_id")
    @validate_request
    async def get_user_encrypt_key(
        self,
        open_id: str,
        signature: Optional[str] = None,
        *,
        session_key: Optional[str] = None,
        sig_method: str = "hmac_sha256",
    ) -> GetUserEncryptKeyResponse:
        """接口英文名：getUserEncryptKey.

        该接口用于获取用户encryptKey。

        Args:
            open_id (str): 用户的openid。
            signature (Optional[str]): 用sessionkey作为密钥对空字符串签名得到的结果。
            session_key (Optional[str]): 当前用户的会话密钥，用于由 Client 计算签名。
            sig_method (str): 签名方法，只支持 hmac_sha256。

        Returns:
            GetUserEncryptKeyResponse: key_info_list 表示用户最近三次的加密key列表。

        Notes:
            适用账号：小程序、小游戏。
            调用凭据：access_token 或 authorizer_access_token。
            支持服务通信二次加密与签名。
            官方页面：https://developers.weixin.qq.com/miniprogram/dev/server/API/user-info/internet/api_getuserencryptkey.html
            Markdown：https://developers.weixin.qq.com/miniprogram/dev/server/API/user-info/internet/api_getuserencryptkey.md
        """
        return await self._encryptable_request(
            "GET",
            "/wxa/business/getuserencryptkey",
            params=parse_query(
                SessionSignatureParams,
                {
                    "openid": open_id,
                    "signature": self.client._session_signature(session_key, signature),
                    "sig_method": sig_method,
                },
            ),
            result_processor=response_parser(GetUserEncryptKeyResponse),
        )
