"""企业微信客户管理策略的数据模型."""

from pydantic import Field
from typing_extensions import Required, TypedDict

from ....core.models import JSONObject, JSONValue
from ....core.models import StatusResponse as StatusResponse


class CreateBody(TypedDict, total=False):
    """创建新的规则组的 JSON 业务字段.

    Attributes:
        parent_id: 父级 ID。
        strategy_name: 策略名称。
        admin_list: 管理员列表。
        privilege: 权限。
        range: 适用范围。
    """

    parent_id: int
    strategy_name: Required[str]
    admin_list: Required[list[str]]
    privilege: JSONObject
    range: list[JSONObject]


class CreateResponse(StatusResponse):
    """创建新的规则组的返回字段.

    Attributes:
        strategy_id: 规则组id。
    """

    strategy_id: JSONValue = Field(None, description="规则组id")


class DelBody(TypedDict, total=False):
    """删除规则组的 JSON 业务字段.

    Attributes:
        strategy_id: 策略 ID。
    """

    strategy_id: Required[int]


class EditBody(TypedDict, total=False):
    """编辑规则组及其管理范围的 JSON 业务字段.

    Attributes:
        strategy_id: 策略 ID。
        strategy_name: 策略名称。
        admin_list: 管理员列表。
        privilege: 权限。
        range_add: 新增范围。
        range_del: 移除范围。
    """

    strategy_id: Required[int]
    strategy_name: str
    admin_list: list[str]
    privilege: JSONObject
    range_add: list[JSONObject]
    range_del: list[JSONObject]


class GetBody(TypedDict, total=False):
    """获取规则组详情的 JSON 业务字段.

    Attributes:
        strategy_id: 策略 ID。
    """

    strategy_id: Required[int]


class GetRangeBody(TypedDict, total=False):
    """获取规则组管理范围的 JSON 业务字段.

    Attributes:
        strategy_id: 策略 ID。
        cursor: 分页游标。
        limit: 每页返回数量上限。
    """

    strategy_id: Required[int]
    cursor: str
    limit: int


class GetRangeResponse(StatusResponse):
    """获取规则组管理范围的返回字段.

    Attributes:
        range: 适用范围。
        next_cursor: 分页游标，用于查询下一个分页的数据，无更多数据时不返回。
    """

    range: JSONValue = Field(None, description="range")
    next_cursor: JSONValue = Field(
        None, description="分页游标，用于查询下一个分页的数据，无更多数据时不返回"
    )


class GetResponse(StatusResponse):
    """获取规则组详情的返回字段.

    Attributes:
        strategy: 策略。
    """

    strategy: JSONValue = Field(None, description="strategy")


class ListBody(TypedDict, total=False):
    """获取规则组列表的 JSON 业务字段.

    Attributes:
        cursor: 分页游标。
        limit: 每页返回数量上限。
    """

    cursor: str
    limit: int


class ListResponse(StatusResponse):
    """获取规则组列表的返回字段.

    Attributes:
        strategy: 策略。
        next_cursor: 分页游标，用于查询下一个分页的数据，无更多数据时不返回。
    """

    strategy: JSONValue = Field(None, description="strategy")
    next_cursor: JSONValue = Field(
        None, description="分页游标，用于查询下一个分页的数据，无更多数据时不返回"
    )
