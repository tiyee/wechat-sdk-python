from wechat_sdk.core.request import validate_request
from wechat_sdk.core.responses import (
    AccountResponse,
    account_response_parser,
)
from wechat_sdk.miniapp.base_api import MiniAppAPI
from wechat_sdk.miniapp.models.soter import (
    VerifySignatureRequest,
    VerifySignatureResponse,
)


class SoterAPI(MiniAppAPI):
    @validate_request
    def verifysignature(
        self, openid: str, json_string: str, json_signature: str
    ) -> AccountResponse[VerifySignatureResponse]:
        """接口英文名：verifySignature

        该接口用于校验用户的 SOTER 生物认证签名。

        :param openid: 用户 openid。
        :type openid: str
        :param json_string: 通过 wx.startSoterAuthentication 成功回调获得的 resultJSON 字段。
        :type json_string: str
        :param json_signature: 通过wx.startSoterAuthentication 成功回调获得的 resultJSONSignature 字段。
        :type json_signature: str
        :returns: VerifySignatureResponse 对象中的 is_ok 表示验证结果。仅返回操作状态时为 StatusResponse。
        :rtype: AccountResponse[VerifySignatureResponse]

        适用账号：小程序、公众号、服务号。
        调用凭据：access_token。
        官方页面：https://developers.weixin.qq.com/miniprogram/dev/server/API/soter/api_verifysignature.html
        Markdown：https://developers.weixin.qq.com/miniprogram/dev/server/API/soter/api_verifysignature.md
        """
        return self._request(
            "POST",
            "/cgi-bin/soter/verify_signature",
            json=VerifySignatureRequest(
                openid=openid, json_string=json_string, json_signature=json_signature
            ).to_payload(),
            result_processor=account_response_parser(VerifySignatureResponse),
        )
