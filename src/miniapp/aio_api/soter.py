# Generated from src/miniapp/api/soter.py by tools/generate_aio_api.py.
from wechat_sdk.core.request import renamed_keywords, validate_request
from wechat_sdk.core.responses import response_parser
from wechat_sdk.miniapp.aio_api._base import MiniAppAPI
from wechat_sdk.miniapp.models.soter import (
    VerifySignatureRequest,
    VerifySignatureResponse,
)


class SoterAPI(MiniAppAPI):
    @renamed_keywords(openid="open_id")
    @validate_request
    async def verify_signature(
        self, open_id: str, json_string: str, json_signature: str
    ) -> VerifySignatureResponse:
        """接口英文名：verifySignature

        该接口用于校验用户的 SOTER 生物认证签名。

        :param open_id: 用户 openid。
        :type open_id: str
        :param json_string: 通过 wx.startSoterAuthentication 成功回调获得的 resultJSON 字段。
        :type json_string: str
        :param json_signature: 通过wx.startSoterAuthentication 成功回调获得的 resultJSONSignature 字段。
        :type json_signature: str
        :returns: VerifySignatureResponse 对象中的 is_ok 表示验证结果。
        :rtype: VerifySignatureResponse

        适用账号：小程序、公众号、服务号。
        调用凭据：access_token。
        官方页面：https://developers.weixin.qq.com/miniprogram/dev/server/API/soter/api_verifysignature.html
        Markdown：https://developers.weixin.qq.com/miniprogram/dev/server/API/soter/api_verifysignature.md
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/soter/verify_signature",
            json=VerifySignatureRequest(
                openid=open_id, json_string=json_string, json_signature=json_signature
            ).to_payload(),
            result_processor=response_parser(VerifySignatureResponse),
        )
