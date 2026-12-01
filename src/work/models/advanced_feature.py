from pydantic import Field
from typing_extensions import Required, TypedDict

from wechat_sdk.core.models import JSONObject, JSONValue
from wechat_sdk.core.models import StatusResponse as StatusResponse


class GetApplyIdListBody(TypedDict, total=False):
    """批量获取申请单ID的 JSON 业务字段。"""

    business_type: Required[int]
    limit: int
    cursor: str
    req_type: int


class GetApplyIdListResponse(StatusResponse):
    """批量获取申请单ID的返回字段。"""

    next_cursor: JSONValue = Field(None, description="分页请求的下一页游标")
    apply_id_list: JSONValue = Field(None, description="申请id列表")
    has_more: JSONValue = Field(None, description="是否还有下一页数据")


class GetApprovalInfoBody(TypedDict, total=False):
    """获取申请单详细信息的 JSON 业务字段。"""

    apply_id: Required[str]


class GetApprovalInfoResponse(StatusResponse):
    """获取申请单详细信息的返回字段。"""

    approval_info: JSONValue = Field(None, description="approval_info")


class SetApprovalDetailBody(TypedDict, total=False):
    """设置审批单审批信息的 JSON 业务字段。"""

    approval_id: Required[str]
    approval_status: Required[int]
    apply_id: Required[str]
    approval_url: Required[str]
    process_list: JSONObject
