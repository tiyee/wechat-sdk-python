# Generated from src/work/api/pstn_cc.py by tools/generate_aio_api.py.
from typing_extensions import Unpack

from wechat_sdk.core.responses import response_parser
from wechat_sdk.work.aio_api import WorkAPI
from wechat_sdk.work.models.pstn_cc import (
    CallBody,
    CallResponse,
    GetStatesBody,
    GetStatesResponse,
)


class PstnCcAPI(WorkAPI):
    async def call(self, **fields: Unpack[CallBody]) -> CallResponse:
        """接口英文名：call

        该接口用于发起语音电话。

        代开发应用、第三方应用暂不支持此接口。

        :param fields: 已声明的关键字参数使用蛇形命名，嵌套字典使用微信协议字段名。
        :type fields: Unpack[CallBody]
        :returns: CallResponse 对象，保留微信返回的业务字段。
        :rtype: CallResponse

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
        """接口英文名：getstates

        该接口用于获取接听状态。

        代开发应用、第三方应用暂不支持此接口。

        :param fields: 已声明的关键字参数使用蛇形命名，嵌套字典使用微信协议字段名。
        :type fields: Unpack[GetStatesBody]
        :returns: GetStatesResponse 对象，保留微信返回的业务字段。
        :rtype: GetStatesResponse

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
