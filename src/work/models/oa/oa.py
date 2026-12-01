from typing import Annotated

from pydantic import Field
from typing_extensions import Required, TypedDict

from wechat_sdk.core.models import JSONObject, JSONValue, StatusResponse


class ApplyEventBody(TypedDict, total=False):
    """提交审批申请的 JSON 业务字段。"""

    creator_user_id: Required[Annotated[JSONValue, Field(alias="creator_userid")]]
    template_id: Required[JSONValue]
    use_template_approver: JSONValue
    choose_department: JSONValue
    process: JSONObject
    apply_data: Required[JSONObject]
    summary_list: Required[list[JSONValue]]


class ApplyEventResponse(StatusResponse):
    """提交审批申请的返回字段。"""

    sp_no: JSONValue = Field(None, description="表单提交成功后，返回的表单编号")


class GetApprovalDetailBody(TypedDict, total=False):
    """获取审批申请详情的 JSON 业务字段。"""

    sp_no: Required[JSONValue]


class GetApprovalDetailResponse(StatusResponse):
    """获取审批申请详情的返回字段。"""

    info: JSONValue = Field(None, description="info")


class GetApprovalInfoBody(TypedDict, total=False):
    """批量获取审批单号的 JSON 业务字段。"""

    start_time: Required[Annotated[JSONValue, Field(alias="starttime")]]
    end_time: Required[Annotated[JSONValue, Field(alias="endtime")]]
    new_cursor: JSONValue
    size: JSONValue
    filters: list[JSONValue]


class GetApprovalInfoResponse(StatusResponse):
    """批量获取审批单号的返回字段。"""

    sp_no_list: JSONValue = Field(
        None, description="审批单号列表，包含满足条件的审批申请"
    )


class GetTemplateDetailBody(TypedDict, total=False):
    """获取审批模板详情的 JSON 业务字段。"""

    template_id: Required[JSONValue]


class GetTemplateDetailResponse(StatusResponse):
    """获取审批模板详情的返回字段。"""

    template_names: JSONValue = Field(
        None,
        description="模板名称，若配置了多语言则会包含中英文的模板名称，默认为zh_CN中文",
    )
    template_content: JSONValue = Field(None, description="模板控件信息")


ApplyeventBody = ApplyEventBody
ApplyeventResponse = ApplyEventResponse
GetapprovaldetailBody = GetApprovalDetailBody
GetapprovaldetailResponse = GetApprovalDetailResponse
GetapprovalinfoBody = GetApprovalInfoBody
GetapprovalinfoResponse = GetApprovalInfoResponse
GettemplatedetailBody = GetTemplateDetailBody
GettemplatedetailResponse = GetTemplateDetailResponse
