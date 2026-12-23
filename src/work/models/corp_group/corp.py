"""企业微信上下游的数据模型."""

from typing import Annotated

from pydantic import Field
from typing_extensions import Required, TypedDict

from ....core.models import AccessTokenResponse as AccessTokenResponse
from ....core.models import JSONValue
from ....core.models import StatusResponse as StatusResponse


class GetChainCorpInfoBody(TypedDict, total=False):
    """获取企业上下游通讯录下的企业信息的 JSON 业务字段.

    Attributes:
        chain_id: 上下游 ID。
        corp_id: 企业 ID。协议字段为 corpid。
        pending_corp_id: 待处理企业 ID。协议字段为 pending_corpid。
    """

    chain_id: Required[str]
    corp_id: Annotated[str, Field(alias="corpid")]
    pending_corp_id: Annotated[str, Field(alias="pending_corpid")]


class GetChainCorpInfoListBody(TypedDict, total=False):
    """获取企业上下游通讯录分组下的企业详情列表的 JSON 业务字段.

    Attributes:
        chain_id: 上下游 ID。
        group_id: 分组 ID。协议字段为 groupid。
        need_pending: 是否需要待处理记录。
        cursor: 分页游标。
        limit: 每页返回数量上限。
    """

    chain_id: Required[str]
    group_id: Annotated[int, Field(alias="groupid")]
    need_pending: bool
    cursor: str
    limit: int


class GetChainCorpInfoListResponse(StatusResponse):
    """获取企业上下游通讯录分组下的企业详情列表的返回字段.

    Attributes:
        has_more: 开启分页时告知是否还有更多记录。
        next_cursor: 下次请求时应传入的cursor。
        group_corps: 分组列表数据。
    """

    has_more: JSONValue = Field(None, description="开启分页时告知是否还有更多记录")
    next_cursor: JSONValue = Field(None, description="下次请求时应传入的cursor")
    group_corps: JSONValue = Field(None, description="分组列表数据")


class GetChainCorpInfoResponse(StatusResponse):
    """获取企业上下游通讯录下的企业信息的返回字段.

    Attributes:
        corp_name: 企业名称。
        qualification_status: 企业是否验证或认证，1表示未验证，2表示已验证，3表示已认证，已加入的企业返回。
        custom_id: 上下游企业自定义id，返回批量导入上下游联系人时指定的企业自定义id，如未指定则该字段为空。
        group_id: 企业所属上下游的分组id。协议字段为 groupid。
        is_joined: 企业是否已加入。
    """

    corp_name: JSONValue = Field(None, description="企业名称")
    qualification_status: JSONValue = Field(
        None,
        description="企业是否验证或认证，1表示未验证，2表示已验证，3表示已认证，已加入的企业返回",
    )
    custom_id: JSONValue = Field(
        None,
        description="上下游企业自定义id，返回批量导入上下游联系人时指定的企业自定义id，如未指定则该字段为空",
    )
    group_id: JSONValue = Field(
        None, alias="groupid", description="企业所属上下游的分组id"
    )
    is_joined: JSONValue = Field(None, description="企业是否已加入")


class GetChainGroupBody(TypedDict, total=False):
    """获取上下游通讯录分组的 JSON 业务字段.

    Attributes:
        chain_id: 上下游 ID。
        group_id: 分组 ID。协议字段为 groupid。
    """

    chain_id: Required[str]
    group_id: Annotated[int, Field(alias="groupid")]


class GetChainGroupResponse(StatusResponse):
    """获取上下游通讯录分组的返回字段.

    Attributes:
        groups: 分组列表数据。
    """

    groups: JSONValue = Field(None, description="分组列表数据")


class GetChainListResponse(StatusResponse):
    """获取上下游列表的返回字段.

    Attributes:
        chains: 企业上下游列表。
    """

    chains: JSONValue = Field(None, description="企业上下游列表")


class GetChainUserCustomIdBody(TypedDict, total=False):
    """查询成员自定义id的 JSON 业务字段.

    Attributes:
        chain_id: 上下游 ID。
        corp_id: 企业 ID。协议字段为 corpid。
        user_id: 用户 ID。协议字段为 userid。
    """

    chain_id: Required[str]
    corp_id: Required[Annotated[str, Field(alias="corpid")]]
    user_id: Required[Annotated[str, Field(alias="userid")]]


class GetChainUserCustomIdResponse(StatusResponse):
    """查询成员自定义id的返回字段.

    Attributes:
        user_custom_id: 成员自定义 id。
    """

    user_custom_id: JSONValue = Field(None, description="成员自定义 id")


class ListAppShareInfoBody(TypedDict, total=False):
    """获取应用共享信息的 JSON 业务字段.

    Attributes:
        agent_id: 企业应用 ID。协议字段为 agentid。
        business_type: 业务类型。
        corp_id: 企业 ID。协议字段为 corpid。
        limit: 每页返回数量上限。
        cursor: 分页游标。
    """

    agent_id: Required[Annotated[int, Field(alias="agentid")]]
    business_type: int
    corp_id: Annotated[str, Field(alias="corpid")]
    limit: int
    cursor: str


class ListAppShareInfoResponse(StatusResponse):
    """获取应用共享信息的返回字段.

    Attributes:
        ending: 1表示拉取完毕，0表示数据没有拉取完。
        corp_list: 应用共享信息。
        next_cursor: 分页游标，再下次请求时填写以获取之后分页的记录，如果已经没有更多的数据则返回空。
    """

    ending: JSONValue = Field(None, description="1表示拉取完毕，0表示数据没有拉取完")
    corp_list: JSONValue = Field(None, description="应用共享信息")
    next_cursor: JSONValue = Field(
        None,
        description="分页游标，再下次请求时填写以获取之后分页的记录，如果已经没有更多的数据则返回空",
    )


class RemoveCorpBody(TypedDict, total=False):
    """移除企业的 JSON 业务字段.

    Attributes:
        chain_id: 上下游 ID。
        corp_id: 企业 ID。协议字段为 corpid。
        pending_corp_id: 待处理企业 ID。协议字段为 pending_corpid。
    """

    chain_id: Required[str]
    corp_id: Annotated[str, Field(alias="corpid")]
    pending_corp_id: Annotated[str, Field(alias="pending_corpid")]


GetChainCorpinfoBody = GetChainCorpInfoBody
GetChainCorpinfoListBody = GetChainCorpInfoListBody
GetChainCorpinfoListResponse = GetChainCorpInfoListResponse
GetChainCorpinfoResponse = GetChainCorpInfoResponse


class GetTokenRequestBody(TypedDict):
    """获取下级或下游企业中已授权应用的调用凭据的请求体.

    Attributes:
        corp_id: 企业 ID，最小长度为 1。协议字段为 corpid。
        agent_id: 企业应用 ID。协议字段为 agentid。
        business_type: 业务类型。
    """

    corp_id: Annotated[str, Field(alias="corpid", min_length=1)]
    agent_id: Annotated[int, Field(alias="agentid")]
    business_type: int
