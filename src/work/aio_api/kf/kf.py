# Generated from src/work/api/kf/kf.py by tools/generate_aio_api.py.
"""企业微信客服接口."""

from typing_extensions import Unpack

from ....core.models import StatusResponse
from ....core.responses import response_parser
from ..._field_names import wire_body
from ...models.kf.kf import (
    AddContactWayBody,
    AddContactWayResponse,
    GetCorpStatisticBody,
    GetCorpStatisticResponse,
    GetServicerStatisticBody,
    GetServicerStatisticResponse,
    GetStatisticBody,
    GetStatisticResponse,
    RecallMsgBody,
    SendMsgBody,
    SendMsgOnEventBody,
    SendMsgOnEventResponse,
    SendMsgResponse,
    SyncMsgBody,
    SyncMsgResponse,
)
from .. import WorkAPI


class KfAPI(WorkAPI):
    """企业微信客服接口."""

    async def add_contact_way(
        self, **fields: Unpack[AddContactWayBody]
    ) -> AddContactWayResponse:
        """接口英文名：add_contact_way.

        该接口用于获取客服账号链接。

        Args:
            **fields (Unpack[AddContactWayBody]): 必填参数为 open_kf_id。按 AddContactWayBody 的 Python 字段名传参，嵌套字典使用微信协议字段名。

        Returns:
            AddContactWayResponse: 包含 url。

        Notes:
            https://developer.work.weixin.qq.com/document/path/94751
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/kf/add_contact_way",
            json=self._checked_body(AddContactWayBody, fields),
            result_processor=response_parser(AddContactWayResponse),
        )

    async def get_corp_statistic(
        self, **fields: Unpack[GetCorpStatisticBody]
    ) -> GetCorpStatisticResponse:
        """接口英文名：get_corp_statistic.

        该接口用于获取「客户数据统计」企业汇总数据。

        Args:
            **fields (Unpack[GetCorpStatisticBody]): 必填参数为 open_kf_id、start_time、end_time。按 GetCorpStatisticBody 的 Python 字段名传参，嵌套字典使用微信协议字段名。

        Returns:
            GetCorpStatisticResponse: 包含 statistic_list。

        Notes:
            https://developer.work.weixin.qq.com/document/path/95489
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/kf/get_corp_statistic",
            json=self._checked_body(GetCorpStatisticBody, fields),
            result_processor=response_parser(GetCorpStatisticResponse),
        )

    async def get_servicer_statistic(
        self, **fields: Unpack[GetServicerStatisticBody]
    ) -> GetServicerStatisticResponse:
        """接口英文名：get_servicer_statistic.

        该接口用于获取「客户数据统计」接待人员明细数据。

        Args:
            **fields (Unpack[GetServicerStatisticBody]): 必填参数为 open_kf_id、start_time、end_time。按 GetServicerStatisticBody 的 Python 字段名传参，嵌套字典使用微信协议字段名。

        Returns:
            GetServicerStatisticResponse: 包含 statistic_list。

        Notes:
            https://developer.work.weixin.qq.com/document/path/95490
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/kf/get_servicer_statistic",
            json=self._checked_body(GetServicerStatisticBody, fields),
            result_processor=response_parser(GetServicerStatisticResponse),
        )

    async def get_statistic(
        self, **fields: Unpack[GetStatisticBody]
    ) -> GetStatisticResponse:
        """接口英文名：get_statistic.

        该接口用于获取客服数据统计。

        Args:
            **fields (Unpack[GetStatisticBody]): 必填参数为 start_time、end_time。按 GetStatisticBody 的 Python 字段名传参，嵌套字典使用微信协议字段名。

        Returns:
            GetStatisticResponse: 包含 statistic_list。

        Notes:
            https://developer.work.weixin.qq.com/document/path/99367
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/kf/get_statistic",
            json=self._checked_body(GetStatisticBody, fields),
            result_processor=response_parser(GetStatisticResponse),
        )

    async def recall_msg(self, **fields: Unpack[RecallMsgBody]) -> StatusResponse:
        """接口英文名：recall_msg.

        该接口用于撤回消息。

        Args:
            **fields (Unpack[RecallMsgBody]): 必填参数为 msg_id、open_kf_id。按 RecallMsgBody 的 Python 字段名传参，嵌套字典使用微信协议字段名。

        Returns:
            StatusResponse: 微信返回的操作状态，包含错误码和状态说明。

        Notes:
            https://developer.work.weixin.qq.com/document/path/96020
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/kf/recall_msg",
            json=self._checked_body(RecallMsgBody, fields),
            result_processor=response_parser(StatusResponse),
        )

    async def send_msg(self, **fields: Unpack[SendMsgBody]) -> SendMsgResponse:
        """接口英文名：send_msg.

        该接口用于发送消息。

        Args:
            **fields (Unpack[SendMsgBody]): 消息参数使用蛇形命名，嵌套字典使用微信协议字段名。

        Returns:
            SendMsgResponse: 包含 msg_id。

        Notes:
            https://developer.work.weixin.qq.com/document/path/94744
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/kf/send_msg",
            json=self._checked_body(SendMsgBody, fields),
            result_processor=response_parser(SendMsgResponse),
        )

    async def send_msg_on_event(
        self, **fields: Unpack[SendMsgOnEventBody]
    ) -> SendMsgOnEventResponse:
        """接口英文名：send_msg_on_event.

        该接口用于发送欢迎语等事件响应消息。

        Args:
            **fields (Unpack[SendMsgOnEventBody]): 必填参数为 code、msg_type。按 SendMsgOnEventBody 的 Python 字段名传参，嵌套字典使用微信协议字段名。

        Returns:
            SendMsgOnEventResponse: 包含 msg_id。

        Notes:
            https://developer.work.weixin.qq.com/document/path/95122
        """
        msg_type = fields.get("msg_type", fields.get("msgtype"))
        content_field = "msg_menu" if msg_type == "msgmenu" else msg_type
        return await self._arequest(
            "POST",
            "/cgi-bin/kf/send_msg_on_event",
            json=self._checked_body(
                SendMsgOnEventBody,
                fields,
                required=(content_field,) if msg_type in ("text", "msgmenu") else (),
            ),
            result_processor=response_parser(SendMsgOnEventResponse),
        )

    async def sync_msg(self, **fields: Unpack[SyncMsgBody]) -> SyncMsgResponse:
        """接口英文名：sync_msg.

        该接口用于接收消息和事件。

        Args:
            **fields (Unpack[SyncMsgBody]): 按 SyncMsgBody 的 Python 字段名传参，嵌套字典使用微信协议字段名。

        Returns:
            SyncMsgResponse: 包含 next_cursor、has_more、msg_list。

        Notes:
            https://developer.work.weixin.qq.com/document/path/94745
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/kf/sync_msg",
            json=wire_body(SyncMsgBody, fields),
            result_processor=response_parser(SyncMsgResponse),
        )
