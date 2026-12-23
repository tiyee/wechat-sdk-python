"""企业微信办公的数据模型."""

from typing import Annotated, Union

from pydantic import Field
from typing_extensions import Required, TypedDict

from ....core.models import JSONObject, JSONValue, StatusResponse


class ApplyEventBody(TypedDict, total=False):
    """提交审批申请的 JSON 业务字段.

    Attributes:
        creator_user_id: 创建人用户 ID。协议字段为 creator_userid。
        template_id: 模板 ID。
        use_template_approver: 是否使用模板审批人。
        choose_department: 所选部门。
        process: 流程信息。
        apply_data: 申请数据。
        summary_list: 汇总列表。
    """

    creator_user_id: Required[Annotated[str, Field(alias="creator_userid")]]
    template_id: Required[str]
    use_template_approver: int
    choose_department: int
    process: JSONObject
    apply_data: Required[JSONObject]
    summary_list: Required[list[JSONObject]]


class ApplyEventResponse(StatusResponse):
    """提交审批申请的返回字段.

    Attributes:
        sp_no: 表单提交成功后，返回的表单编号。
    """

    sp_no: JSONValue = Field(None, description="表单提交成功后，返回的表单编号")


class GetApprovalDetailBody(TypedDict, total=False):
    """获取审批申请详情的 JSON 业务字段.

    Attributes:
        sp_no: 审批单号。
    """

    sp_no: Required[str]


class GetApprovalDetailResponse(StatusResponse):
    """获取审批申请详情的返回字段.

    Attributes:
        info: 信息。
    """

    info: JSONValue = Field(None, description="info")


class GetApprovalInfoBody(TypedDict, total=False):
    """批量获取审批单号的 JSON 业务字段.

    Attributes:
        start_time: 开始时间。协议字段为 starttime。
        end_time: 结束时间。协议字段为 endtime。
        new_cursor: 新游标。
        size: 大小。
        filters: 过滤器列表。
    """

    start_time: Required[Annotated[Union[str, int], Field(alias="starttime")]]
    end_time: Required[Annotated[Union[str, int], Field(alias="endtime")]]
    new_cursor: str
    size: int
    filters: list[JSONObject]


class GetApprovalInfoResponse(StatusResponse):
    """批量获取审批单号的返回字段.

    Attributes:
        sp_no_list: 审批单号列表，包含满足条件的审批申请。
    """

    sp_no_list: JSONValue = Field(
        None, description="审批单号列表，包含满足条件的审批申请"
    )


class GetTemplateDetailBody(TypedDict, total=False):
    """获取审批模板详情的 JSON 业务字段.

    Attributes:
        template_id: 模板 ID。
    """

    template_id: Required[str]


class GetTemplateDetailResponse(StatusResponse):
    """获取审批模板详情的返回字段.

    Attributes:
        template_names: 模板名称，若配置了多语言则会包含中英文的模板名称，默认为zh_CN中文。
        template_content: 模板控件信息。
    """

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
