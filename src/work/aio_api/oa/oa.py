# Generated from src/work/api/oa/oa.py by tools/generate_aio_api.py.
from typing_extensions import Unpack

from wechat_sdk.core.responses import response_parser
from wechat_sdk.work.aio_api import WorkAPI
from wechat_sdk.work.aio_api.oa.approval import ApprovalAPI
from wechat_sdk.work.aio_api.oa.calendar import CalendarAPI
from wechat_sdk.work.aio_api.oa.journal import JournalAPI
from wechat_sdk.work.aio_api.oa.meeting_room.meeting_room import MeetingRoomAPI
from wechat_sdk.work.aio_api.oa.schedule import ScheduleAPI
from wechat_sdk.work.aio_api.oa.vacation import VacationAPI
from wechat_sdk.work.models.oa.oa import (
    ApplyEventBody,
    ApplyEventResponse,
    GetApprovalDetailBody,
    GetApprovalDetailResponse,
    GetApprovalInfoBody,
    GetApprovalInfoResponse,
    GetTemplateDetailBody,
    GetTemplateDetailResponse,
)


class OaAPI(WorkAPI):
    def __init__(self, client):
        super().__init__(client)
        self.approval = ApprovalAPI(client)
        self.calendar = CalendarAPI(client)
        self.journal = JournalAPI(client)
        self.meeting_room = self.meetingroom = MeetingRoomAPI(client)
        self.schedule = ScheduleAPI(client)
        self.vacation = VacationAPI(client)

    async def apply_event(self, **fields: Unpack[ApplyEventBody]) -> ApplyEventResponse:
        """接口英文名：applyevent

        该接口用于提交审批申请。

        :param fields: 已声明的关键字参数使用蛇形命名，嵌套字典使用微信协议字段名。
        :type fields: Unpack[ApplyEventBody]
        :returns: ApplyEventResponse 对象，保留微信返回的业务字段。
        :rtype: ApplyEventResponse

        https://developer.work.weixin.qq.com/document/path/91853
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/oa/applyevent",
            json=self._checked_body(
                ApplyEventBody,
                fields,
                required=("process",)
                if fields.get("use_template_approver", 0) == 0
                else (),
            ),
            result_processor=response_parser(ApplyEventResponse),
        )

    async def get_approval_detail(
        self, **fields: Unpack[GetApprovalDetailBody]
    ) -> GetApprovalDetailResponse:
        """接口英文名：getapprovaldetail

        该接口用于获取审批申请详情。

        :param fields: 已声明的关键字参数使用蛇形命名，嵌套字典使用微信协议字段名。
        :type fields: Unpack[GetApprovalDetailBody]
        :returns: GetApprovalDetailResponse 对象，保留微信返回的业务字段。
        :rtype: GetApprovalDetailResponse

        https://developer.work.weixin.qq.com/document/path/91983
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/oa/getapprovaldetail",
            json=self._checked_body(GetApprovalDetailBody, fields),
            result_processor=response_parser(GetApprovalDetailResponse),
        )

    async def get_approval_info(
        self, **fields: Unpack[GetApprovalInfoBody]
    ) -> GetApprovalInfoResponse:
        """接口英文名：getapprovalinfo

        该接口用于批量获取审批单号。

        :param fields: 已声明的关键字参数使用蛇形命名，嵌套字典使用微信协议字段名。
        :type fields: Unpack[GetApprovalInfoBody]
        :returns: GetApprovalInfoResponse 对象，保留微信返回的业务字段。
        :rtype: GetApprovalInfoResponse

        https://developer.work.weixin.qq.com/document/path/91816
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/oa/getapprovalinfo",
            json=self._checked_body(GetApprovalInfoBody, fields),
            result_processor=response_parser(GetApprovalInfoResponse),
        )

    async def get_template_detail(
        self, **fields: Unpack[GetTemplateDetailBody]
    ) -> GetTemplateDetailResponse:
        """接口英文名：gettemplatedetail

        该接口用于获取审批模板详情。

        :param fields: 已声明的关键字参数使用蛇形命名，嵌套字典使用微信协议字段名。
        :type fields: Unpack[GetTemplateDetailBody]
        :returns: GetTemplateDetailResponse 对象，保留微信返回的业务字段。
        :rtype: GetTemplateDetailResponse

        https://developer.work.weixin.qq.com/document/path/91982
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/oa/gettemplatedetail",
            json=self._checked_body(GetTemplateDetailBody, fields),
            result_processor=response_parser(GetTemplateDetailResponse),
        )

    applyevent = apply_event
    getapprovaldetail = get_approval_detail
    getapprovalinfo = get_approval_info
    gettemplatedetail = get_template_detail
