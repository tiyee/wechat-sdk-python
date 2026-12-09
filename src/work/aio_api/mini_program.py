# Generated from src/work/api/mini_program.py by tools/generate_aio_api.py.
from typing_extensions import Unpack

from ...core.responses import response_parser
from ..models.mini_program import (
    JsCodeToSessionResponse,
    TransferSessionBody,
    TransferSessionResponse,
)
from ..models.query import JsCodeToSessionParams
from . import WorkAPI


class MiniProgramAPI(WorkAPI):
    async def js_code_to_session(self, *, js_code: str) -> JsCodeToSessionResponse:
        """接口英文名：code2Session

        该接口用于用小程序临时登录码换取用户身份和会话密钥。

        :param js_code: 小程序登录时取得的临时登录凭证。
        :type js_code: str
        :returns: JsCodeToSessionResponse 对象，保留微信返回的业务字段。
        :rtype: JsCodeToSessionResponse

        https://developer.work.weixin.qq.com/document/path/91507
        """
        return await self._arequest(
            "GET",
            "/cgi-bin/miniprogram/jscode2session",
            params=JsCodeToSessionParams(js_code=js_code).to_payload(),
            result_processor=response_parser(JsCodeToSessionResponse),
        )

    async def transfer_session(
        self, **fields: Unpack[TransferSessionBody]
    ) -> TransferSessionResponse:
        """接口英文名：transfer_session

        该接口用于将上游小程序会话转换为下级或下游企业的小程序会话。

        通过上游 Client 的 for_downstream(corp_id=..., agent_id=...) 绑定目标应用后调用。

        :param fields: 已声明的关键字参数使用蛇形命名，嵌套字典使用微信协议字段名。
        :type fields: Unpack[TransferSessionBody]
        :returns: TransferSessionResponse 对象，保留微信返回的业务字段。
        :rtype: TransferSessionResponse

        https://developer.work.weixin.qq.com/document/path/93355
        """
        if "access_token" in fields:
            raise ValueError("Configure the downstream credential on the client")
        return await self._arequest(
            "POST",
            "/cgi-bin/miniprogram/transfer_session",
            credential="downstream",
            json=self._checked_body(TransferSessionBody, fields),
            result_processor=response_parser(TransferSessionResponse),
        )

    jscode2session = js_code_to_session


MiniprogramAPI = MiniProgramAPI
