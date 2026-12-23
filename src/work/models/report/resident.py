"""企业微信事件上报居民的数据模型."""

from typing import Annotated

from pydantic import Field
from typing_extensions import Required, TypedDict

from ....core.models import JSONValue, StatusResponse


class CategoryStatisticBody(TypedDict, total=False):
    """获取上报事件分类统计的 JSON 业务字段.

    Attributes:
        category_id: 类目 ID。
    """

    category_id: str


class CategoryStatisticResponse(StatusResponse):
    """获取上报事件分类统计的返回字段.

    Attributes:
        dashboard_list: 仪表盘列表。
    """

    dashboard_list: JSONValue = Field(None, description="dashboard_list")


class GetCorpStatusBody(TypedDict, total=False):
    """获取单位居民上报数据统计的 JSON 业务字段.

    Attributes:
        grid_id: 网格 ID。
    """

    grid_id: str


class GetCorpStatusResponse(StatusResponse):
    """获取单位居民上报数据统计的返回字段.

    Attributes:
        processing: 办理中。
        added_today: 今日上报。
        solved_today: 今日办结。
        pending: 待受理。
        total_case: 累计上报。
        total_accepted: 累计受理。
        total_solved: 累计办结。
    """

    processing: JSONValue = Field(None, description="办理中")
    added_today: JSONValue = Field(None, description="今日上报")
    solved_today: JSONValue = Field(None, description="今日办结")
    pending: JSONValue = Field(None, description="待受理")
    total_case: JSONValue = Field(None, description="累计上报")
    total_accepted: JSONValue = Field(None, description="累计受理")
    total_solved: JSONValue = Field(None, description="累计办结")


class GetGridInfoResponse(StatusResponse):
    """获取配置的网格及网格负责人的返回字段.

    Attributes:
        grid_list: 网格列表。
    """

    grid_list: JSONValue = Field(None, description="grid_list")


class GetOrderInfoBody(TypedDict, total=False):
    """获取居民上报的事件详情信息的 JSON 业务字段.

    Attributes:
        order_id: 订单 ID。
    """

    order_id: Required[str]


class GetOrderInfoResponse(StatusResponse):
    """获取居民上报的事件详情信息的返回字段.

    Attributes:
        order_info: 订单信息。
    """

    order_info: JSONValue = Field(None, description="order_info")


class GetOrderListBody(TypedDict, total=False):
    """获取居民上报事件列表的 JSON 业务字段.

    Attributes:
        begin_create_time: 创建时间下限。
        begin_modify_time: 修改时间下限。
        cursor: 分页游标。
        limit: 每页返回数量上限。
    """

    begin_create_time: int
    begin_modify_time: int
    cursor: str
    limit: int


class GetOrderListResponse(StatusResponse):
    """获取居民上报事件列表的返回字段.

    Attributes:
        next_cursor: 获取下一页数据的凭据，为空字符串代表是最后一页。
        order_list: 订单列表。
    """

    next_cursor: JSONValue = Field(
        None, description="获取下一页数据的凭据，为空字符串代表是最后一页"
    )
    order_list: JSONValue = Field(None, description="order_list")


class GetUserStatusBody(TypedDict, total=False):
    """获取个人居民上报数据统计的 JSON 业务字段.

    Attributes:
        user_id: 用户 ID。协议字段为 userid。
    """

    user_id: Required[Annotated[str, Field(alias="userid")]]


class GetUserStatusResponse(StatusResponse):
    """获取个人居民上报数据统计的返回字段.

    Attributes:
        processing: 办理中。
        added_today: 今日上报。
        solved_today: 今日办结。
        pending: 待受理。
    """

    processing: JSONValue = Field(None, description="办理中")
    added_today: JSONValue = Field(None, description="今日上报")
    solved_today: JSONValue = Field(None, description="今日办结")
    pending: JSONValue = Field(None, description="待受理")
