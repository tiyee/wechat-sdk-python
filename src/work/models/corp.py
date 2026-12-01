from typing import Optional

from pydantic import Field
from typing_extensions import Required, TypedDict

from wechat_sdk.core.models import JSONValue
from wechat_sdk.core.models import StatusResponse as StatusResponse


class GetJoinQrcodeResponse(StatusResponse):
    """获取加入企业二维码的返回字段。"""

    join_qrcode: JSONValue = Field(None, description="二维码链接，有效期7天")


class GetOpenidMigrationResponse(StatusResponse):
    """代开发应用查询迁移状态的返回字段。"""

    migration_info: JSONValue = Field(None, description="migration_info")


class GetapprovaldataBody(TypedDict, total=False):
    """获取审批数据（旧）的 JSON 业务字段。"""

    starttime: Required[JSONValue]
    endtime: Required[JSONValue]
    next_spnum: JSONValue


class GetapprovaldataResponse(StatusResponse):
    """获取审批数据（旧）的返回字段。"""

    count: JSONValue = Field(
        None,
        description="拉取的审批单个数，最大值为100，当total参数大于100时，可运用next_spnum参数进行多次拉取",
    )
    total: JSONValue = Field(None, description="时间段内的总审批单个数")
    next_spnum: JSONValue = Field(None, description="拉取列表的最后一个审批单号")
    data: JSONValue = Field(None, description="data")


class GetopenapprovaldataBody(TypedDict, total=False):
    """查询应用审批单的当前状态的 JSON 业务字段。"""

    thirdNo: Required[JSONValue]


class GetopenapprovaldataResponse(StatusResponse):
    """查询应用审批单的当前状态的返回字段。"""

    data: JSONValue = Field(None, description="data")


class OpencorpidToCorpidBody(TypedDict, total=False):
    """将服务商的加密企业 ID 转换为企业 ID的 JSON 业务字段。"""

    open_corpid: JSONValue
    source_agentid: JSONValue


class OpencorpidToCorpidResponse(StatusResponse):
    """将服务商的加密企业 ID 转换为企业 ID的返回字段。"""

    corpid: JSONValue = Field(None, description="明文corpid")


class ApplyMassCallTicketResponse(StatusResponse):
    """大批量调用凭据。"""

    mass_call_ticket: Optional[str] = Field(None, description="大批量调用凭据")
