# Generated from src/work/api/kf/kf.py by tools/generate_aio_api.py.
from typing_extensions import Unpack

from wechat_sdk.core.models import StatusResponse
from wechat_sdk.core.responses import response_parser
from wechat_sdk.work._field_names import wire_body
from wechat_sdk.work.aio_api import WorkAPI
from wechat_sdk.work.aio_api.kf.account import AccountAPI
from wechat_sdk.work.aio_api.kf.customer import CustomerAPI
from wechat_sdk.work.aio_api.kf.knowledge import KnowledgeAPI
from wechat_sdk.work.aio_api.kf.service_state import ServiceStateAPI
from wechat_sdk.work.aio_api.kf.servicer import ServicerAPI
from wechat_sdk.work.models.kf.kf import (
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


class KfAPI(WorkAPI):
    def __init__(self, client):
        super().__init__(client)
        self.account = AccountAPI(client)
        self.customer = CustomerAPI(client)
        self.knowledge = KnowledgeAPI(client)
        self.service_state = ServiceStateAPI(client)
        self.servicer = ServicerAPI(client)

    async def add_contact_way(
        self, **fields: Unpack[AddContactWayBody]
    ) -> AddContactWayResponse:
        """接口英文名：add_contact_way

        该接口用于获取客服账号链接。

        :param fields: 已声明的关键字参数使用蛇形命名，嵌套字典使用微信协议字段名。
        :type fields: Unpack[AddContactWayBody]
        :returns: AddContactWayResponse 对象，保留微信返回的业务字段。
        :rtype: AddContactWayResponse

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
        """接口英文名：get_corp_statistic

        该接口用于获取「客户数据统计」企业汇总数据。

        :param fields: 已声明的关键字参数使用蛇形命名，嵌套字典使用微信协议字段名。
        :type fields: Unpack[GetCorpStatisticBody]
        :returns: GetCorpStatisticResponse 对象，保留微信返回的业务字段。
        :rtype: GetCorpStatisticResponse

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
        """接口英文名：get_servicer_statistic

        该接口用于获取「客户数据统计」接待人员明细数据。

        :param fields: 已声明的关键字参数使用蛇形命名，嵌套字典使用微信协议字段名。
        :type fields: Unpack[GetServicerStatisticBody]
        :returns: GetServicerStatisticResponse 对象，保留微信返回的业务字段。
        :rtype: GetServicerStatisticResponse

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
        """接口英文名：get_statistic

        该接口用于获取客服数据统计。

        :param fields: 已声明的关键字参数使用蛇形命名，嵌套字典使用微信协议字段名。
        :type fields: Unpack[GetStatisticBody]
        :returns: GetStatisticResponse 对象，保留微信返回的业务字段。
        :rtype: GetStatisticResponse

        https://developer.work.weixin.qq.com/document/path/99367
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/kf/get_statistic",
            json=self._checked_body(GetStatisticBody, fields),
            result_processor=response_parser(GetStatisticResponse),
        )

    async def recall_msg(self, **fields: Unpack[RecallMsgBody]) -> StatusResponse:
        """接口英文名：recall_msg

        该接口用于撤回消息。

        :param fields: 已声明的关键字参数使用蛇形命名，嵌套字典使用微信协议字段名。
        :type fields: Unpack[RecallMsgBody]
        :returns: StatusResponse 对象，保留微信返回的业务字段。
        :rtype: StatusResponse

        https://developer.work.weixin.qq.com/document/path/96020
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/kf/recall_msg",
            json=self._checked_body(RecallMsgBody, fields),
            result_processor=response_parser(StatusResponse),
        )

    async def send_msg(self, **fields: Unpack[SendMsgBody]) -> SendMsgResponse:
        """接口英文名：send_msg

        该接口用于发送消息。

        :param fields: 消息参数使用蛇形命名，嵌套字典使用微信协议字段名。
        :type fields: Unpack[SendMsgBody]
        :returns: SendMsgResponse 对象，保留微信返回的业务字段。
        :rtype: SendMsgResponse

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
        """接口英文名：send_msg_on_event

        该接口用于发送欢迎语等事件响应消息。

        :param fields: 已声明的关键字参数使用蛇形命名，嵌套字典使用微信协议字段名。
        :type fields: Unpack[SendMsgOnEventBody]
        :returns: SendMsgOnEventResponse 对象，保留微信返回的业务字段。
        :rtype: SendMsgOnEventResponse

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
        """接口英文名：sync_msg

        该接口用于接收消息和事件。

        :param fields: 已声明的关键字参数使用蛇形命名，嵌套字典使用微信协议字段名。
        :type fields: Unpack[SyncMsgBody]
        :returns: SyncMsgResponse 对象，保留微信返回的业务字段。
        :rtype: SyncMsgResponse

        https://developer.work.weixin.qq.com/document/path/94745
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/kf/sync_msg",
            json=wire_body(SyncMsgBody, fields),
            result_processor=response_parser(SyncMsgResponse),
        )
