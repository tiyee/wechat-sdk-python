# Generated from src/miniapp/api/soter.py by tools/generate_aio_api.py.
"""小程序生物认证接口."""

from ...core.request import renamed_keywords, validate_request
from ...core.responses import response_parser
from ..models.soter import (
    VerifySignatureRequest,
    VerifySignatureResponse,
)
from ._base import MiniAppAPI


class SoterAPI(MiniAppAPI):
    """小程序生物认证接口."""

    @renamed_keywords(openid="open_id")
    @validate_request
    async def verify_signature(
        self, open_id: str, json_string: str, json_signature: str
    ) -> VerifySignatureResponse:
        """接口英文名：verifySignature.

        该接口用于校验用户的 SOTER 生物认证签名。

        Args:
            open_id (str): 用户 openid。
            json_string (str): 通过 wx.startSoterAuthentication 成功回调获得的 resultJSON 字段。
            json_signature (str): 通过wx.startSoterAuthentication 成功回调获得的 resultJSONSignature 字段。

        Returns:
            VerifySignatureResponse: is_ok 表示验证结果。

        Notes:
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
