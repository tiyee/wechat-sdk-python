from pydantic import Field
from typing_extensions import Required, TypedDict

from wechat_sdk.core.models import JSONObject, JSONValue, StatusResponse


class GetresultResponse(StatusResponse):
    """获取异步任务结果的返回字段。"""

    status: JSONValue = Field(
        None,
        description="任务状态，整型，1表示任务开始，2表示任务进行中，3表示任务已完成",
    )
    type: JSONValue = Field(
        None,
        description="操作类型，字节串，目前分别有：1. sync_user(增量更新成员)  2. replace_user(全量覆盖成员)3. replace_party(全量覆盖部门)",
    )
    total: JSONValue = Field(None, description="任务运行总条数")
    percentage: JSONValue = Field(None, description="目前运行百分比，当任务完成时为100")
    result: JSONValue = Field(None, description="详细的处理结果，具体格式参考下面说明")


class InviteBody(TypedDict, total=False):
    """邀请成员的 JSON 业务字段。"""

    user: list[JSONValue]
    party: list[JSONValue]
    tag: list[JSONValue]


class InviteResponse(StatusResponse):
    """邀请成员的返回字段。"""

    invaliduser: JSONValue = Field(None, description="非法成员列表")
    invalidparty: JSONValue = Field(None, description="非法部门列表")
    invalidtag: JSONValue = Field(None, description="非法标签列表")


class OpenuseridToUseridBody(TypedDict, total=False):
    """将服务商或机器人的密文成员 ID 转为企业 userid的 JSON 业务字段。"""

    open_userid_list: Required[list[JSONValue]]
    source_agentid: JSONValue


class OpenuseridToUseridResponse(StatusResponse):
    """将服务商或机器人的密文成员 ID 转为企业 userid的返回字段。"""

    userid_list: JSONValue = Field(None, description="明文userid")
    invalid_open_userid_list: JSONValue = Field(
        None, description="不合法的open_userid列表"
    )


class ReplacepartyBody(TypedDict, total=False):
    """全量覆盖部门的 JSON 业务字段。"""

    media_id: Required[JSONValue]
    callback: JSONObject


class ReplacepartyResponse(StatusResponse):
    """全量覆盖部门的返回字段。"""

    jobid: JSONValue = Field(None, description="异步任务id，最大长度为64字节")


class ReplaceuserBody(TypedDict, total=False):
    """全量覆盖成员的 JSON 业务字段。"""

    media_id: Required[JSONValue]
    to_invite: JSONValue
    callback: JSONObject


class ReplaceuserResponse(StatusResponse):
    """全量覆盖成员的返回字段。"""

    jobid: JSONValue = Field(None, description="异步任务id，最大长度为64字节")


class SyncuserBody(TypedDict, total=False):
    """增量更新成员的 JSON 业务字段。"""

    media_id: Required[JSONValue]
    to_invite: JSONValue
    callback: JSONObject


class SyncuserResponse(StatusResponse):
    """增量更新成员的返回字段。"""

    jobid: JSONValue = Field(None, description="异步任务id，最大长度为64字节")


class UseridToOpenuseridBody(TypedDict, total=False):
    """将企业 userid 转为服务商的 open_userid的 JSON 业务字段。"""

    userid_list: Required[list[JSONValue]]


class UseridToOpenuseridResponse(StatusResponse):
    """将企业 userid 转为服务商的 open_userid的返回字段。"""

    open_userid_list: JSONValue = Field(
        None, description="该服务商第三方应用下的成员ID"
    )
    invalid_userid_list: JSONValue = Field(None, description="转换失败的userid列表")
