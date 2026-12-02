# Generated from src/miniapp/api/user_info/internet.py by tools/generate_aio_api.py.
from typing import Optional

from wechat_sdk.core.request import parse_query, renamed_keywords, validate_request
from wechat_sdk.core.responses import response_parser
from wechat_sdk.miniapp.aio_api._base import MiniAppAPI
from wechat_sdk.miniapp.models.user_info.internet import (
    GetUserEncryptKeyResponse,
    SessionSignatureParams,
)


class InternetAPI(MiniAppAPI):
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
        """接口英文名：getUserEncryptKey

        该接口用于获取用户encryptKey。

        :param open_id: 用户的openid。
        :type open_id: str
        :param signature: 用sessionkey作为密钥对空字符串签名得到的结果。
        :type signature: Optional[str]
        :param session_key: 当前用户的会话密钥，用于由 Client 计算签名。
        :type session_key: Optional[str]
        :param sig_method: 签名方法，只支持 hmac_sha256。
        :type sig_method: str
        :returns: GetUserEncryptKeyResponse 对象中的 key_info_list 表示用户最近三次的加密key列表。
        :rtype: GetUserEncryptKeyResponse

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
