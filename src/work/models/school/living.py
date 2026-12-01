from typing import Annotated

from pydantic import Field
from typing_extensions import Required, TypedDict

from wechat_sdk.core.models import JSONValue, StatusResponse


class GetLivingInfoResponse(StatusResponse):
    """获取直播详情的返回字段。"""

    living_info: JSONValue = Field(None, description="直播信息")


class GetUnwatchStatBody(TypedDict, total=False):
    """获取未观看直播统计的 JSON 业务字段。"""

    living_id: Required[Annotated[JSONValue, Field(alias="livingid")]]
    next_key: JSONValue


class GetUnwatchStatResponse(StatusResponse):
    """获取未观看直播统计的返回字段。"""

    ending: JSONValue = Field(None, description="是否结束")
    next_key: JSONValue = Field(
        None,
        description="当前数据最后一个key值，如果下次调用带上该值则从该key值往后拉，用于实现分页拉取",
    )
    stat_info: JSONValue = Field(None, description="统计信息列表")


class GetUnwatchStatV2Body(TypedDict, total=False):
    """获取未观看直播统计V2的 JSON 业务字段。"""

    living_id: Required[Annotated[JSONValue, Field(alias="livingid")]]
    next_cursor: JSONValue


class GetUnwatchStatV2Response(StatusResponse):
    """获取未观看直播统计V2的返回字段。"""

    has_more: JSONValue = Field(None, description="是否结束")
    next_cursor: JSONValue = Field(
        None,
        description="当前数据最后一个cursor值，如果下次调用带上该值则从该cursor值往后拉，用于实现分页拉取",
    )
    stat_info: JSONValue = Field(None, description="统计信息列表")


class GetWatchStatBody(TypedDict, total=False):
    """获取观看直播统计的 JSON 业务字段。"""

    living_id: Required[Annotated[JSONValue, Field(alias="livingid")]]
    next_key: JSONValue


class GetWatchStatResponse(StatusResponse):
    """获取观看直播统计的返回字段。"""

    ending: JSONValue = Field(None, description="是否结束")
    next_key: JSONValue = Field(
        None,
        description="当前数据最后一个key值，如果下次调用带上该值则从该key值往后拉，用于实现分页拉取",
    )
    stat_infoes: JSONValue = Field(None, description="统计信息列表")


class GetWatchStatV2Body(TypedDict, total=False):
    """获取观看直播统计V2的 JSON 业务字段。"""

    living_id: Required[Annotated[JSONValue, Field(alias="livingid")]]
    next_cursor: JSONValue


class GetWatchStatV2Response(StatusResponse):
    """获取观看直播统计V2的返回字段。"""

    has_more: JSONValue = Field(None, description="是否结束")
    next_cursor: JSONValue = Field(
        None,
        description="当前数据最后一个cursor值，如果下次调用带上该值则从该cursor值往后拉，用于实现分页拉取",
    )
    stat_info: JSONValue = Field(None, description="统计信息列表")
