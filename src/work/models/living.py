"""企业微信直播的数据模型."""

from typing import Annotated

from pydantic import Field
from typing_extensions import Required, TypedDict

from ...core.models import JSONObject, JSONValue
from ...core.models import StatusResponse as StatusResponse


class CancelBody(TypedDict, total=False):
    """取消预约直播的 JSON 业务字段.

    Attributes:
        living_id: 直播 ID。协议字段为 livingid。
    """

    living_id: Required[Annotated[str, Field(alias="livingid")]]


class CreateBody(TypedDict, total=False):
    """创建预约直播的 JSON 业务字段.

    Attributes:
        anchor_user_id: 主播用户 ID。协议字段为 anchor_userid。
        theme: 主题。
        living_start: 直播开始时间。
        living_duration: 直播时长。
        description: 描述。
        type: 类型。
        agent_id: 企业应用 ID。协议字段为 agentid。
        remind_time: 提醒时间。
        activity_cover_media_id: 活动封面素材 ID。协议字段为 activity_cover_mediaid。
        activity_share_media_id: 活动分享素材 ID。协议字段为 activity_share_mediaid。
        activity_detail: 活动详情。
    """

    anchor_user_id: Required[Annotated[str, Field(alias="anchor_userid")]]
    theme: Required[str]
    living_start: Required[int]
    living_duration: Required[int]
    description: str
    type: int
    agent_id: Annotated[int, Field(alias="agentid")]
    remind_time: int
    activity_cover_media_id: Annotated[str, Field(alias="activity_cover_mediaid")]
    activity_share_media_id: Annotated[str, Field(alias="activity_share_mediaid")]
    activity_detail: JSONObject


class CreateResponse(StatusResponse):
    """创建预约直播的返回字段.

    Attributes:
        living_id: 直播id，通过此id可调用“进入直播”接口(包括小程序接口和JS-SDK接口)，以实现主播到点后的开播操作，以及观众进入直播详情预约和观看直播。协议字段为 livingid。
    """

    living_id: JSONValue = Field(
        None,
        alias="livingid",
        description="直播id，通过此id可调用“进入直播”接口(包括小程序接口和JS-SDK接口)，以实现主播到点后的开播操作，以及观众进入直播详情预约和观看直播",
    )


class DeleteReplayDataBody(TypedDict, total=False):
    """删除直播回放的 JSON 业务字段.

    Attributes:
        living_id: 直播 ID。协议字段为 livingid。
    """

    living_id: Required[Annotated[str, Field(alias="livingid")]]


class GetLivingCodeBody(TypedDict, total=False):
    """获取在微信中观看直播及回放的凭证的 JSON 业务字段.

    Attributes:
        living_id: 直播 ID。协议字段为 livingid。
        open_id: 用户 OpenID。协议字段为 openid。
    """

    living_id: Required[Annotated[str, Field(alias="livingid")]]
    open_id: Required[Annotated[str, Field(alias="openid")]]


class GetLivingCodeResponse(StatusResponse):
    """获取在微信中观看直播及回放的凭证的返回字段.

    Attributes:
        living_code: 微信观看直播凭证，5分钟内可以重复使用，且仅能在微信上使用。
    """

    living_code: JSONValue = Field(
        None, description="微信观看直播凭证，5分钟内可以重复使用，且仅能在微信上使用"
    )


class GetLivingInfoResponse(StatusResponse):
    """获取直播详情的返回字段.

    Attributes:
        living_info: 直播信息。
    """

    living_info: JSONValue = Field(None, description="直播信息")


class GetLivingShareInfoBody(TypedDict, total=False):
    """获取跳转小程序商城的直播观众信息的 JSON 业务字段.

    Attributes:
        ww_share_code: 企业微信分享码。
    """

    ww_share_code: Required[str]


class GetLivingShareInfoResponse(StatusResponse):
    """获取跳转小程序商城的直播观众信息的返回字段.

    Attributes:
        living_id: 直播id。协议字段为 livingid。
        viewer_user_id: 观众的userid，观众为企业内部成员时返回。协议字段为 viewer_userid。
        viewer_external_user_id: 观众的external_userid，观众为非企业内部成员时返回。协议字段为 viewer_external_userid。
        invitor_user_id: 邀请人的userid，邀请人为企业内部成员时返回（观众首次进入直播时，其使用的直播卡片/二维码所对应的分享人）。协议字段为 invitor_userid。
        invitor_external_user_id: 邀请人的external_userid，邀请人为非企业内部成员时返回 （观众首次进入直播时，其使用的直播卡片/二维码所对应的分享人）。协议字段为 invitor_external_userid。
    """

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
    """获取老师直播ID列表的 JSON 业务字段.

    Attributes:
        user_id: 用户 ID。协议字段为 userid。
        cursor: 分页游标。
        limit: 每页返回数量上限。
    """

    user_id: Required[Annotated[str, Field(alias="userid")]]
    cursor: str
    limit: int


class GetUserAllLivingIdResponse(StatusResponse):
    """获取老师直播ID列表的返回字段.

    Attributes:
        next_cursor: 当前数据最后一个key值，如果下次调用带上该值则从该key值往后拉，用于实现分页拉取，返回空字符串代表已经是最后一页。
        living_id_list: 直播ID列表。协议字段为 livingid_list。
    """

    next_cursor: JSONValue = Field(
        None,
        description="当前数据最后一个key值，如果下次调用带上该值则从该key值往后拉，用于实现分页拉取，返回空字符串代表已经是最后一页",
    )
    living_id_list: JSONValue = Field(
        None, alias="livingid_list", description="直播ID列表"
    )


class GetUserLivingIdBody(TypedDict, total=False):
    """获取成员直播ID列表的 JSON 业务字段.

    Attributes:
        user_id: 用户 ID。协议字段为 userid。
        begin_time: 开始时间。
        end_time: 结束时间。
        next_key: 下一页查询键。
        limit: 每页返回数量上限。
    """

    user_id: Required[Annotated[str, Field(alias="userid")]]
    begin_time: Required[int]
    end_time: Required[int]
    next_key: str
    limit: int


class GetUserLivingIdResponse(StatusResponse):
    """获取成员直播ID列表的返回字段.

    Attributes:
        ending: 是否结束。
        next_key: 当前数据最后一个key值，如果下次调用带上该值则从该key值往后拉，用于实现分页拉取。
        living_id_list: 直播ID列表。协议字段为 livingid_list。
    """

    ending: JSONValue = Field(None, description="是否结束")
    next_key: JSONValue = Field(
        None,
        description="当前数据最后一个key值，如果下次调用带上该值则从该key值往后拉，用于实现分页拉取",
    )
    living_id_list: JSONValue = Field(
        None, alias="livingid_list", description="直播ID列表"
    )


class GetWatchStatBody(TypedDict, total=False):
    """获取直播观看明细的 JSON 业务字段.

    Attributes:
        living_id: 直播 ID。协议字段为 livingid。
        next_key: 下一页查询键。
    """

    living_id: Required[Annotated[str, Field(alias="livingid")]]
    next_key: str


class GetWatchStatResponse(StatusResponse):
    """获取直播观看明细的返回字段.

    Attributes:
        ending: 是否结束。
        next_key: 当前数据最后一个key值，如果下次调用带上该值则从该key值往后拉，用于实现分页拉取。
        stat_info: 统计信息列表。
    """

    ending: JSONValue = Field(None, description="是否结束")
    next_key: JSONValue = Field(
        None,
        description="当前数据最后一个key值，如果下次调用带上该值则从该key值往后拉，用于实现分页拉取",
    )
    stat_info: JSONValue = Field(None, description="统计信息列表")


class ModifyBody(TypedDict, total=False):
    """修改预约直播的 JSON 业务字段.

    Attributes:
        living_id: 直播 ID。协议字段为 livingid。
        theme: 主题。
        living_start: 直播开始时间。
        living_duration: 直播时长。
        description: 描述。
        type: 类型。
        remind_time: 提醒时间。
    """

    living_id: Required[Annotated[str, Field(alias="livingid")]]
    theme: str
    living_start: int
    living_duration: int
    description: str
    type: int
    remind_time: int


GetUserAllLivingidBody = GetUserAllLivingIdBody
GetUserAllLivingidResponse = GetUserAllLivingIdResponse
GetUserLivingidBody = GetUserLivingIdBody
GetUserLivingidResponse = GetUserLivingIdResponse
