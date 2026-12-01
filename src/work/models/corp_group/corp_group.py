from typing import Annotated

from pydantic import Field
from typing_extensions import Required, TypedDict

from wechat_sdk.core.models import JSONValue, StatusResponse


class GetCorpSharedChainListBody(TypedDict, total=False):
    """获取下级企业加入的上下游的 JSON 业务字段。"""

    corp_id: Annotated[JSONValue, Field(alias="corpid")]


class GetCorpSharedChainListResponse(StatusResponse):
    """获取下级企业加入的上下游的返回字段。"""

    chains: JSONValue = Field(None, description="上下游列表")


class GetResultResponse(StatusResponse):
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

    job_id: JSONValue = Field(
        None, alias="jobid", description="异步任务id，最大长度为64字节"
    )


class UnionIdToExternalUserIdBody(TypedDict, total=False):
    """将 unionid 转换为上下游已添加客户的 external_userid的 JSON 业务字段。"""

    union_id: Required[Annotated[JSONValue, Field(alias="unionid")]]
    open_id: Required[Annotated[JSONValue, Field(alias="openid")]]
    corp_id: Annotated[JSONValue, Field(alias="corpid")]
    mass_call_ticket: JSONValue


class UnionIdToExternalUserIdResponse(StatusResponse):
    """将 unionid 转换为上下游已添加客户的 external_userid的返回字段。"""

    corp_id: JSONValue = Field(None, alias="corpid", description="corpid")
    external_user_id: JSONValue = Field(
        None, alias="external_userid", description="external_userid"
    )


class UnionIdToPendingIdBody(TypedDict, total=False):
    """unionid查询pending_id的 JSON 业务字段。"""

    union_id: Required[Annotated[JSONValue, Field(alias="unionid")]]
    open_id: Required[Annotated[JSONValue, Field(alias="openid")]]


class UnionIdToPendingIdResponse(StatusResponse):
    """unionid查询pending_id的返回字段。"""

    pending_id: JSONValue = Field(None, description="unionid和openid对应的pending_id")


GetresultResponse = GetResultResponse
UnionidToExternalUseridBody = UnionIdToExternalUserIdBody
UnionidToExternalUseridResponse = UnionIdToExternalUserIdResponse
UnionidToPendingIdBody = UnionIdToPendingIdBody
UnionidToPendingIdResponse = UnionIdToPendingIdResponse
