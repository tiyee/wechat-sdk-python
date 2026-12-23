# Generated from src/work/api/meeting/mra.py by tools/generate_aio_api.py.
"""企业微信会议 MRA 连接接口."""

from typing_extensions import Unpack

from ....core.models import StatusResponse
from ....core.responses import response_parser
from ...models.meeting.mra import (
    HangUpBody,
    QueryStatusBody,
    QueryStatusResponse,
    SetDefaultLayoutBody,
    SetRaiseHandBody,
)
from .. import WorkAPI


class MraAPI(WorkAPI):
    """企业微信会议 MRA 连接接口."""

    async def hang_up(self, **fields: Unpack[HangUpBody]) -> StatusResponse:
        """接口英文名：hangup.

        该接口用于挂断 MRA 呼叫。

        仅已配置在会议可调用列表中的自建应用可调用。

        Args:
            **fields (Unpack[HangUpBody]): 必填参数为 meeting_id。按 HangUpBody 的 Python 字段名传参，嵌套字典使用微信协议字段名。

        Returns:
            StatusResponse: 微信返回的操作状态，包含错误码和状态说明。

        Notes:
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
        """接口英文名：query_status.

        该接口用于获取 MRA 状态信息。

        仅已配置在会议可调用列表中的自建应用可调用。

        Args:
            **fields (Unpack[QueryStatusBody]): 必填参数为 meeting_id、tmp_open_id。按 QueryStatusBody 的 Python 字段名传参，嵌套字典使用微信协议字段名。

        Returns:
            QueryStatusResponse: 包含 tmp_open_id、instance_id、user_role、webinar_member_role 等业务字段。

        Notes:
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
        """接口英文名：set_default_layout.

        该接口用于切换 MRA 默认布局。

        仅已配置在会议可调用列表中的自建应用可调用。

        Args:
            **fields (Unpack[SetDefaultLayoutBody]): 必填参数为 meeting_id、default_layout、default_no_video_user。按 SetDefaultLayoutBody 的 Python 字段名传参，嵌套字典使用微信协议字段名。

        Returns:
            StatusResponse: 微信返回的操作状态，包含错误码和状态说明。

        Notes:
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
        """接口英文名：set_raise_hand.

        该接口用于设置 MRA 举手或手放下。

        仅已配置在会议可调用列表中的自建应用可调用。

        Args:
            **fields (Unpack[SetRaiseHandBody]): 必填参数为 meeting_id、raise_hand。按 SetRaiseHandBody 的 Python 字段名传参，嵌套字典使用微信协议字段名。

        Returns:
            StatusResponse: 微信返回的操作状态，包含错误码和状态说明。

        Notes:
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
