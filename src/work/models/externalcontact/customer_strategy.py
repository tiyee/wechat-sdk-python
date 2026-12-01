from pydantic import Field
from typing_extensions import Required, TypedDict

from wechat_sdk.core.models import JSONObject, JSONValue
from wechat_sdk.core.models import StatusResponse as StatusResponse


class CreateBody(TypedDict, total=False):
    """创建新的规则组的 JSON 业务字段。"""

    parent_id: JSONValue
    strategy_name: Required[JSONValue]
    admin_list: Required[list[JSONValue]]
    privilege: JSONObject
    range: list[JSONValue]


class CreateResponse(StatusResponse):
    """创建新的规则组的返回字段。"""

    strategy_id: JSONValue = Field(None, description="规则组id")


class DelBody(TypedDict, total=False):
    """删除规则组的 JSON 业务字段。"""

    strategy_id: Required[JSONValue]


class EditBody(TypedDict, total=False):
    """编辑规则组及其管理范围的 JSON 业务字段。"""

    strategy_id: Required[JSONValue]
    strategy_name: JSONValue
    admin_list: list[JSONValue]
    privilege: JSONObject
    range_add: list[JSONValue]
    range_del: list[JSONValue]


class GetBody(TypedDict, total=False):
    """获取规则组详情的 JSON 业务字段。"""

    strategy_id: Required[JSONValue]


class GetRangeBody(TypedDict, total=False):
    """获取规则组管理范围的 JSON 业务字段。"""

    strategy_id: Required[JSONValue]
    cursor: JSONValue
    limit: JSONValue


class GetRangeResponse(StatusResponse):
    """获取规则组管理范围的返回字段。"""

    range: JSONValue = Field(None, description="range")
    next_cursor: JSONValue = Field(
        None, description="分页游标，用于查询下一个分页的数据，无更多数据时不返回"
    )


class GetResponse(StatusResponse):
    """获取规则组详情的返回字段。"""

    strategy: JSONValue = Field(None, description="strategy")


class ListBody(TypedDict, total=False):
    """获取规则组列表的 JSON 业务字段。"""

    cursor: JSONValue
    limit: JSONValue


class ListResponse(StatusResponse):
    """获取规则组列表的返回字段。"""

    strategy: JSONValue = Field(None, description="strategy")
    next_cursor: JSONValue = Field(
        None, description="分页游标，用于查询下一个分页的数据，无更多数据时不返回"
    )
