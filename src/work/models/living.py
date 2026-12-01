from typing import Annotated

from pydantic import Field
from typing_extensions import Required, TypedDict

from wechat_sdk.core.models import JSONObject, JSONValue
from wechat_sdk.core.models import StatusResponse as StatusResponse


class CancelBody(TypedDict, total=False):
    """取消预约直播的 JSON 业务字段。"""

    living_id: Required[Annotated[JSONValue, Field(alias="livingid")]]


class CreateBody(TypedDict, total=False):
    """创建预约直播的 JSON 业务字段。"""

    anchor_user_id: Required[Annotated[JSONValue, Field(alias="anchor_userid")]]
    theme: Required[JSONValue]
    living_start: Required[JSONValue]
    living_duration: Required[JSONValue]
    description: JSONValue
    type: JSONValue
    agent_id: Annotated[JSONValue, Field(alias="agentid")]
    remind_time: JSONValue
    activity_cover_media_id: Annotated[JSONValue, Field(alias="activity_cover_mediaid")]
    activity_share_media_id: Annotated[JSONValue, Field(alias="activity_share_mediaid")]
    activity_detail: JSONObject


class CreateResponse(StatusResponse):
    """创建预约直播的返回字段。"""

    living_id: JSONValue = Field(
        None,
        alias="livingid",
        description="直播id，通过此id可调用“进入直播”接口(包括小程序接口和JS-SDK接口)，以实现主播到点后的开播操作，以及观众进入直播详情预约和观看直播",
    )


class DeleteReplayDataBody(TypedDict, total=False):
    """删除直播回放的 JSON 业务字段。"""

    living_id: Required[Annotated[JSONValue, Field(alias="livingid")]]


class GetLivingCodeBody(TypedDict, total=False):
    """获取在微信中观看直播及回放的凭证的 JSON 业务字段。"""

    living_id: Required[Annotated[JSONValue, Field(alias="livingid")]]
    open_id: Required[Annotated[JSONValue, Field(alias="openid")]]


class GetLivingCodeResponse(StatusResponse):
    """获取在微信中观看直播及回放的凭证的返回字段。"""

    living_code: JSONValue = Field(
        None, description="微信观看直播凭证，5分钟内可以重复使用，且仅能在微信上使用"
    )


class GetLivingInfoResponse(StatusResponse):
    """获取直播详情的返回字段。"""

    living_info: JSONValue = Field(None, description="直播信息")


class GetLivingShareInfoBody(TypedDict, total=False):
    """获取跳转小程序商城的直播观众信息的 JSON 业务字段。"""

    ww_share_code: Required[JSONValue]


class GetLivingShareInfoResponse(StatusResponse):
    """获取跳转小程序商城的直播观众信息的返回字段。"""

    living_id: JSONValue = Field(None, alias="livingid", description="直播id")
    viewer_user_id: JSONValue = Field(
        None,
        alias="viewer_userid",
        description="观众的userid，观众为企业内部成员时返回",
    )
    viewer_external_user_id: JSONValue = Field(
        None,
        alias="viewer_external_userid",
        description="观众的external_userid，观众为非企业内部成员时返回",
    )
    invitor_user_id: JSONValue = Field(
        None,
        alias="invitor_userid",
        description="邀请人的userid，邀请人为企业内部成员时返回（观众首次进入直播时，其使用的直播卡片/二维码所对应的分享人）",
    )
    invitor_external_user_id: JSONValue = Field(
        None,
        alias="invitor_external_userid",
        description="邀请人的external_userid，邀请人为非企业内部成员时返回 （观众首次进入直播时，其使用的直播卡片/二维码所对应的分享人）",
    )


class GetUserAllLivingIdBody(TypedDict, total=False):
    """获取老师直播ID列表的 JSON 业务字段。"""

    user_id: Required[Annotated[JSONValue, Field(alias="userid")]]
    cursor: JSONValue
    limit: JSONValue


class GetUserAllLivingIdResponse(StatusResponse):
    """获取老师直播ID列表的返回字段。"""

    next_cursor: JSONValue = Field(
        None,
        description="当前数据最后一个key值，如果下次调用带上该值则从该key值往后拉，用于实现分页拉取，返回空字符串代表已经是最后一页",
    )
    living_id_list: JSONValue = Field(
        None, alias="livingid_list", description="直播ID列表"
    )


class GetUserLivingIdBody(TypedDict, total=False):
    """获取成员直播ID列表的 JSON 业务字段。"""

    user_id: Required[Annotated[JSONValue, Field(alias="userid")]]
    begin_time: Required[JSONValue]
    end_time: Required[JSONValue]
    next_key: JSONValue
    limit: JSONValue


class GetUserLivingIdResponse(StatusResponse):
    """获取成员直播ID列表的返回字段。"""

    ending: JSONValue = Field(None, description="是否结束")
    next_key: JSONValue = Field(
        None,
        description="当前数据最后一个key值，如果下次调用带上该值则从该key值往后拉，用于实现分页拉取",
    )
    living_id_list: JSONValue = Field(
        None, alias="livingid_list", description="直播ID列表"
    )


class GetWatchStatBody(TypedDict, total=False):
    """获取直播观看明细的 JSON 业务字段。"""

    living_id: Required[Annotated[JSONValue, Field(alias="livingid")]]
    next_key: JSONValue


class GetWatchStatResponse(StatusResponse):
    """获取直播观看明细的返回字段。"""

    ending: JSONValue = Field(None, description="是否结束")
    next_key: JSONValue = Field(
        None,
        description="当前数据最后一个key值，如果下次调用带上该值则从该key值往后拉，用于实现分页拉取",
    )
    stat_info: JSONValue = Field(None, description="统计信息列表")


class ModifyBody(TypedDict, total=False):
    """修改预约直播的 JSON 业务字段。"""

    living_id: Required[Annotated[JSONValue, Field(alias="livingid")]]
    theme: JSONValue
    living_start: JSONValue
    living_duration: JSONValue
    description: JSONValue
    type: JSONValue
    remind_time: JSONValue


GetUserAllLivingidBody = GetUserAllLivingIdBody
GetUserAllLivingidResponse = GetUserAllLivingIdResponse
GetUserLivingidBody = GetUserLivingIdBody
GetUserLivingidResponse = GetUserLivingIdResponse
