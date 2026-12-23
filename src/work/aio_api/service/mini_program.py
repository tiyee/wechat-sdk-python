# Generated from src/work/api/service/mini_program.py by tools/generate_aio_api.py.
"""企业微信服务商小程序接口."""

from ....core.responses import response_parser
from ...models.query import JsCodeToSessionParams
from ...models.service.mini_program import JsCodeToSessionResponse
from .. import WorkAPI


class MiniProgramAPI(WorkAPI):
    """企业微信服务商小程序接口."""

    async def js_code_to_session(self, *, js_code: str) -> JsCodeToSessionResponse:
        """接口英文名：code2Session.

        该接口用于用小程序临时登录码换取用户身份和会话密钥。

        Args:
            js_code (str): 小程序登录时取得的临时登录凭证。

        Returns:
            JsCodeToSessionResponse: 包含 corp_id、user_id、session_key、open_user_id。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。

        Notes:
            https://developer.work.weixin.qq.com/document/path/92423
        """
        return await self._arequest(
            "GET",
            "/cgi-bin/service/miniprogram/jscode2session",
            params=JsCodeToSessionParams(js_code=js_code).to_payload(),
            credential="suite",
            result_processor=response_parser(JsCodeToSessionResponse),
        )

    jscode2session = js_code_to_session


MiniprogramAPI = MiniProgramAPI
