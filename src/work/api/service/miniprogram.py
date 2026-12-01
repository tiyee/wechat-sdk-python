from wechat_sdk.core.responses import response_parser
from wechat_sdk.work.api import WorkAPI
from wechat_sdk.work.models.service.miniprogram import Jscode2sessionResponse


class MiniprogramAPI(WorkAPI):
    def js_code_to_session(self, *, js_code: str) -> Jscode2sessionResponse:
        """接口英文名：code2Session

        该接口用于用小程序临时登录码换取用户身份和会话密钥。

        :type js_code: str
        :returns: Jscode2sessionResponse 对象，保留微信返回的业务字段。
        :rtype: Jscode2sessionResponse

        https://developer.work.weixin.qq.com/document/path/92423
        """
        return self._request(
            "GET",
            "/cgi-bin/service/miniprogram/jscode2session",
            params={"js_code": js_code, "grant_type": "authorization_code"},
            credential="suite",
            result_processor=response_parser(Jscode2sessionResponse),
        )

    jscode2session = js_code_to_session
