# Generated from src/work/api/pstn_cc.py by tools/generate_aio_api.py.
"""企业微信电话客服接口."""

from typing_extensions import Unpack

from ...core.responses import response_parser
from ..models.pstn_cc import (
    CallBody,
    CallResponse,
    GetStatesBody,
    GetStatesResponse,
)
from . import WorkAPI


class PstnCcAPI(WorkAPI):
    """企业微信电话客服接口."""

    async def call(self, **fields: Unpack[CallBody]) -> CallResponse:
        """接口英文名：call.

        该接口用于发起语音电话。

        代开发应用、第三方应用暂不支持此接口。

        Args:
            **fields (Unpack[CallBody]): 必填参数为 callee_user_id。按 CallBody 的 Python 字段名传参，嵌套字典使用微信协议字段名。

        Returns:
            CallResponse: 包含 states。

        Notes:
            https://developer.work.weixin.qq.com/document/path/91627
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/pstncc/call",
            json=self._checked_body(CallBody, fields),
            unsupported=("customized", "third-party"),
            result_processor=response_parser(CallResponse),
        )

    async def get_states(self, **fields: Unpack[GetStatesBody]) -> GetStatesResponse:
        """接口英文名：getstates.

        该接口用于获取接听状态。

        代开发应用、第三方应用暂不支持此接口。

        Args:
            **fields (Unpack[GetStatesBody]): 必填参数为 callee_user_id、call_id。按 GetStatesBody 的 Python 字段名传参，嵌套字典使用微信协议字段名。

        Returns:
            GetStatesResponse: 包含 is_talked、call_time、talk_time、reason。

        Notes:
            https://developer.work.weixin.qq.com/document/path/91628
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/pstncc/getstates",
            json=self._checked_body(GetStatesBody, fields),
            unsupported=("customized", "third-party"),
            result_processor=response_parser(GetStatesResponse),
        )

    getstates = get_states


PstnccAPI = PstnCcAPI
