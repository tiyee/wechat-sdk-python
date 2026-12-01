from pydantic import Field
from typing_extensions import Required, TypedDict

from wechat_sdk.core.models import JSONValue, StatusResponse


class GetCorpSharedChainListBody(TypedDict, total=False):
    """获取下级企业加入的上下游的 JSON 业务字段。"""

    corpid: JSONValue


class GetCorpSharedChainListResponse(StatusResponse):
    """获取下级企业加入的上下游的返回字段。"""

    chains: JSONValue = Field(None, description="上下游列表")


class GetresultResponse(StatusResponse):
    """获取异步任务结果的返回字段。"""

    status: JSONValue = Field(
        None,
        description="任务状态，整型，1表示任务开始，2表示任务进行中，3表示任务已完成",
    )
    result: JSONValue = Field(None, description="详细的处理结果")


class ImportChainContactBody(TypedDict, total=False):
    """批量导入上下游联系人的 JSON 业务字段。"""

    chain_id: Required[JSONValue]
    contact_list: Required[list[JSONValue]]


class ImportChainContactResponse(StatusResponse):
    """批量导入上下游联系人的返回字段。"""

    jobid: JSONValue = Field(None, description="异步任务id，最大长度为64字节")


class UnionidToExternalUseridBody(TypedDict, total=False):
    """将 unionid 转换为上下游已添加客户的 external_userid的 JSON 业务字段。"""

    unionid: Required[JSONValue]
    openid: Required[JSONValue]
    corpid: JSONValue
    mass_call_ticket: JSONValue


class UnionidToExternalUseridResponse(StatusResponse):
    """将 unionid 转换为上下游已添加客户的 external_userid的返回字段。"""

    corpid: JSONValue = Field(None, description="corpid")
    external_userid: JSONValue = Field(None, description="external_userid")


class UnionidToPendingIdBody(TypedDict, total=False):
    """unionid查询pending_id的 JSON 业务字段。"""

    unionid: Required[JSONValue]
    openid: Required[JSONValue]


class UnionidToPendingIdResponse(StatusResponse):
    """unionid查询pending_id的返回字段。"""

    pending_id: JSONValue = Field(None, description="unionid和openid对应的pending_id")
