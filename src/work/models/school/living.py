"""企业微信学校直播的数据模型."""

from typing import Annotated

from pydantic import Field
from typing_extensions import Required, TypedDict

from ....core.models import JSONValue, StatusResponse


class GetLivingInfoResponse(StatusResponse):
    """获取直播详情的返回字段.

    Attributes:
        living_info: 直播信息。
    """

    living_info: JSONValue = Field(None, description="直播信息")


class GetUnwatchStatBody(TypedDict, total=False):
    """获取未观看直播统计的 JSON 业务字段.

    Attributes:
        living_id: 直播 ID。协议字段为 livingid。
        next_key: 下一页查询键。
    """

    living_id: Required[Annotated[str, Field(alias="livingid")]]
    next_key: str


class GetUnwatchStatResponse(StatusResponse):
    """获取未观看直播统计的返回字段.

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


class GetUnwatchStatV2Body(TypedDict, total=False):
    """获取未观看直播统计V2的 JSON 业务字段.

    Attributes:
        living_id: 直播 ID。协议字段为 livingid。
        next_cursor: 下一页游标。
    """

    living_id: Required[Annotated[str, Field(alias="livingid")]]
    next_cursor: str


class GetUnwatchStatV2Response(StatusResponse):
    """获取未观看直播统计V2的返回字段.

    Attributes:
        has_more: 是否结束。
        next_cursor: 当前数据最后一个cursor值，如果下次调用带上该值则从该cursor值往后拉，用于实现分页拉取。
        stat_info: 统计信息列表。
    """

    has_more: JSONValue = Field(None, description="是否结束")
    next_cursor: JSONValue = Field(
        None,
        description="当前数据最后一个cursor值，如果下次调用带上该值则从该cursor值往后拉，用于实现分页拉取",
    )
    stat_info: JSONValue = Field(None, description="统计信息列表")


class GetWatchStatBody(TypedDict, total=False):
    """获取观看直播统计的 JSON 业务字段.

    Attributes:
        living_id: 直播 ID。协议字段为 livingid。
        next_key: 下一页查询键。
    """

    living_id: Required[Annotated[str, Field(alias="livingid")]]
    next_key: str


class GetWatchStatResponse(StatusResponse):
    """获取观看直播统计的返回字段.

    Attributes:
        ending: 是否结束。
        next_key: 当前数据最后一个key值，如果下次调用带上该值则从该key值往后拉，用于实现分页拉取。
        stat_infoes: 统计信息列表。
    """

    ending: JSONValue = Field(None, description="是否结束")
    next_key: JSONValue = Field(
        None,
        description="当前数据最后一个key值，如果下次调用带上该值则从该key值往后拉，用于实现分页拉取",
    )
    stat_infoes: JSONValue = Field(None, description="统计信息列表")


class GetWatchStatV2Body(TypedDict, total=False):
    """获取观看直播统计V2的 JSON 业务字段.

    Attributes:
        living_id: 直播 ID。协议字段为 livingid。
        next_cursor: 下一页游标。
    """

    living_id: Required[Annotated[str, Field(alias="livingid")]]
    next_cursor: str


class GetWatchStatV2Response(StatusResponse):
    """获取观看直播统计V2的返回字段.

    Attributes:
        has_more: 是否结束。
        next_cursor: 当前数据最后一个cursor值，如果下次调用带上该值则从该cursor值往后拉，用于实现分页拉取。
        stat_info: 统计信息列表。
    """

    has_more: JSONValue = Field(None, description="是否结束")
    next_cursor: JSONValue = Field(
        None,
        description="当前数据最后一个cursor值，如果下次调用带上该值则从该cursor值往后拉，用于实现分页拉取",
    )
    stat_info: JSONValue = Field(None, description="统计信息列表")
