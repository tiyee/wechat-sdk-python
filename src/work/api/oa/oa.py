from typing_extensions import Unpack

from wechat_sdk.core.responses import response_parser
from wechat_sdk.work.api import WorkAPI
from wechat_sdk.work.api.oa.approval import ApprovalAPI
from wechat_sdk.work.api.oa.calendar import CalendarAPI
from wechat_sdk.work.api.oa.journal import JournalAPI
from wechat_sdk.work.api.oa.meetingroom.meetingroom import MeetingroomAPI
from wechat_sdk.work.api.oa.schedule import ScheduleAPI
from wechat_sdk.work.api.oa.vacation import VacationAPI
from wechat_sdk.work.models.oa.oa import (
    ApplyeventBody,
    ApplyeventResponse,
    GetapprovaldetailBody,
    GetapprovaldetailResponse,
    GetapprovalinfoBody,
    GetapprovalinfoResponse,
    GettemplatedetailBody,
    GettemplatedetailResponse,
)


class OaAPI(WorkAPI):
    def __init__(self, client):
        super().__init__(client)
        self.approval = ApprovalAPI(client)
        self.calendar = CalendarAPI(client)
        self.journal = JournalAPI(client)
        self.meeting_room = self.meetingroom = MeetingroomAPI(client)
        self.schedule = ScheduleAPI(client)
        self.vacation = VacationAPI(client)

    def apply_event(self, **fields: Unpack[ApplyeventBody]) -> ApplyeventResponse:
        """接口英文名：applyevent

        该接口用于提交审批申请。

        :param fields: 已声明的关键字参数使用蛇形命名，嵌套字典使用微信协议字段名。
        :type fields: Unpack[ApplyeventBody]
        :returns: ApplyeventResponse 对象，保留微信返回的业务字段。
        :rtype: ApplyeventResponse

        https://developer.work.weixin.qq.com/document/path/91853
        """
        return self._request(
            "POST",
            "/cgi-bin/oa/applyevent",
            json=self._checked_body(
                ApplyeventBody,
                fields,
                required=("process",)
                if fields.get("use_template_approver", 0) == 0
                else (),
            ),
            result_processor=response_parser(ApplyeventResponse),
        )

    def get_approval_detail(
        self, **fields: Unpack[GetapprovaldetailBody]
    ) -> GetapprovaldetailResponse:
        """接口英文名：getapprovaldetail

        该接口用于获取审批申请详情。

        :param fields: 已声明的关键字参数使用蛇形命名，嵌套字典使用微信协议字段名。
        :type fields: Unpack[GetapprovaldetailBody]
        :returns: GetapprovaldetailResponse 对象，保留微信返回的业务字段。
        :rtype: GetapprovaldetailResponse

        https://developer.work.weixin.qq.com/document/path/91983
        """
        return self._request(
            "POST",
            "/cgi-bin/oa/getapprovaldetail",
            json=self._checked_body(GetapprovaldetailBody, fields),
            result_processor=response_parser(GetapprovaldetailResponse),
        )

    def get_approval_info(
        self, **fields: Unpack[GetapprovalinfoBody]
    ) -> GetapprovalinfoResponse:
        """接口英文名：getapprovalinfo

        该接口用于批量获取审批单号。

        :param fields: 已声明的关键字参数使用蛇形命名，嵌套字典使用微信协议字段名。
        :type fields: Unpack[GetapprovalinfoBody]
        :returns: GetapprovalinfoResponse 对象，保留微信返回的业务字段。
        :rtype: GetapprovalinfoResponse

        https://developer.work.weixin.qq.com/document/path/91816
        """
        return self._request(
            "POST",
            "/cgi-bin/oa/getapprovalinfo",
            json=self._checked_body(GetapprovalinfoBody, fields),
            result_processor=response_parser(GetapprovalinfoResponse),
        )

    def get_template_detail(
        self, **fields: Unpack[GettemplatedetailBody]
    ) -> GettemplatedetailResponse:
        """接口英文名：gettemplatedetail

        该接口用于获取审批模板详情。

        :param fields: 已声明的关键字参数使用蛇形命名，嵌套字典使用微信协议字段名。
        :type fields: Unpack[GettemplatedetailBody]
        :returns: GettemplatedetailResponse 对象，保留微信返回的业务字段。
        :rtype: GettemplatedetailResponse

        https://developer.work.weixin.qq.com/document/path/91982
        """
        return self._request(
            "POST",
            "/cgi-bin/oa/gettemplatedetail",
            json=self._checked_body(GettemplatedetailBody, fields),
            result_processor=response_parser(GettemplatedetailResponse),
        )

    applyevent = apply_event
    getapprovaldetail = get_approval_detail
    getapprovalinfo = get_approval_info
    gettemplatedetail = get_template_detail
