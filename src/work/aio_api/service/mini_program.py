# Generated from src/work/api/service/mini_program.py by tools/generate_aio_api.py.
from wechat_sdk.core.responses import response_parser
from wechat_sdk.work.aio_api import WorkAPI
from wechat_sdk.work.models.service.mini_program import JsCodeToSessionResponse


class MiniProgramAPI(WorkAPI):
    async def js_code_to_session(self, *, js_code: str) -> JsCodeToSessionResponse:
        """接口英文名：code2Session

        该接口用于用小程序临时登录码换取用户身份和会话密钥。

        :type js_code: str
        :returns: JsCodeToSessionResponse 对象，保留微信返回的业务字段。
        :rtype: JsCodeToSessionResponse

        https://developer.work.weixin.qq.com/document/path/92423
        """
        return await self._arequest(
            "GET",
            "/cgi-bin/service/miniprogram/jscode2session",
            params={"js_code": js_code, "grant_type": "authorization_code"},
            credential="suite",
            result_processor=response_parser(JsCodeToSessionResponse),
        )

    jscode2session = js_code_to_session


MiniprogramAPI = MiniProgramAPI
