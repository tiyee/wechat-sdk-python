# Generated from src/work/api/meeting/mra.py by tools/generate_aio_api.py.
from typing_extensions import Unpack

from wechat_sdk.core.models import StatusResponse
from wechat_sdk.core.responses import response_parser
from wechat_sdk.work.aio_api import WorkAPI
from wechat_sdk.work.models.meeting.mra import (
    HangUpBody,
    QueryStatusBody,
    QueryStatusResponse,
    SetDefaultLayoutBody,
    SetRaiseHandBody,
)


class MraAPI(WorkAPI):
    async def hang_up(self, **fields: Unpack[HangUpBody]) -> StatusResponse:
        """接口英文名：hangup

        该接口用于挂断 MRA 呼叫。

        仅已配置在会议可调用列表中的自建应用可调用。

        :param fields: 已声明的关键字参数使用蛇形命名，嵌套字典使用微信协议字段名。
        :type fields: Unpack[HangUpBody]
        :returns: StatusResponse 对象，保留微信返回的业务字段。
        :rtype: StatusResponse

        https://developer.work.weixin.qq.com/document/path/98789
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/meeting/mra/hangup",
            json=self._checked_body(HangUpBody, fields),
            unsupported=("customized", "third-party"),
            result_processor=response_parser(StatusResponse),
        )

    async def query_status(
        self, **fields: Unpack[QueryStatusBody]
    ) -> QueryStatusResponse:
        """接口英文名：query_status

        该接口用于获取 MRA 状态信息。

        仅已配置在会议可调用列表中的自建应用可调用。

        :param fields: 已声明的关键字参数使用蛇形命名，嵌套字典使用微信协议字段名。
        :type fields: Unpack[QueryStatusBody]
        :returns: QueryStatusResponse 对象，保留微信返回的业务字段。
        :rtype: QueryStatusResponse

        https://developer.work.weixin.qq.com/document/path/98786
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/meeting/mra/query_status",
            json=self._checked_body(QueryStatusBody, fields),
            unsupported=("customized", "third-party"),
            result_processor=response_parser(QueryStatusResponse),
        )

    async def set_default_layout(
        self, **fields: Unpack[SetDefaultLayoutBody]
    ) -> StatusResponse:
        """接口英文名：set_default_layout

        该接口用于切换 MRA 默认布局。

        仅已配置在会议可调用列表中的自建应用可调用。

        :param fields: 已声明的关键字参数使用蛇形命名，嵌套字典使用微信协议字段名。
        :type fields: Unpack[SetDefaultLayoutBody]
        :returns: StatusResponse 对象，保留微信返回的业务字段。
        :rtype: StatusResponse

        https://developer.work.weixin.qq.com/document/path/98787
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/meeting/mra/set_default_layout",
            json=self._checked_body(SetDefaultLayoutBody, fields),
            unsupported=("customized", "third-party"),
            result_processor=response_parser(StatusResponse),
        )

    async def set_raise_hand(
        self, **fields: Unpack[SetRaiseHandBody]
    ) -> StatusResponse:
        """接口英文名：set_raise_hand

        该接口用于设置 MRA 举手或手放下。

        仅已配置在会议可调用列表中的自建应用可调用。

        :param fields: 已声明的关键字参数使用蛇形命名，嵌套字典使用微信协议字段名。
        :type fields: Unpack[SetRaiseHandBody]
        :returns: StatusResponse 对象，保留微信返回的业务字段。
        :rtype: StatusResponse

        https://developer.work.weixin.qq.com/document/path/98788
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/meeting/mra/set_raise_hand",
            json=self._checked_body(SetRaiseHandBody, fields),
            unsupported=("customized", "third-party"),
            result_processor=response_parser(StatusResponse),
        )

    hangup = hang_up
