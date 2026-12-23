"""公众号数据统计的数据模型."""

from typing import Annotated, List, Optional, Union

from pydantic import Field

from ....core.models import (
    BaseRequest,
    BaseResponse,
    ISODateString,
    JSONNumber,
    date_span,
)
from ....core.models import StatusResponse as StatusResponse


class GetInterfaceSummaryList(BaseResponse):
    """数据条目.

    Attributes:
        ref_date: 数据的日期。
        callback_count: 通过服务器配置地址获得消息后，被动回复用户消息的次数。
        fail_count: 上述动作的失败次数。
        total_time_cost: 总耗时，除以callback_count即为平均耗时。
        max_time_cost: 最大耗时。
    """

    ref_date: Optional[str] = Field(None, description="数据的日期")
    callback_count: Optional[int] = Field(
        None, description="通过服务器配置地址获得消息后，被动回复用户消息的次数"
    )
    fail_count: Optional[int] = Field(None, description="上述动作的失败次数")
    total_time_cost: Optional[int] = Field(
        None, description="总耗时，除以callback_count即为平均耗时"
    )
    max_time_cost: Optional[int] = Field(None, description="最大耗时")


class GetInterfaceSummaryResponse(BaseResponse):
    """查询指定日期内被动回复接口的调用次数、失败次数和耗时的响应数据.

    Attributes:
        list: 数据列表。
    """

    list: Optional[Union[GetInterfaceSummaryList, List[GetInterfaceSummaryList]]] = (
        Field(None, description="数据列表")
    )


class GetInterfaceSummaryHourList(BaseResponse):
    """数据条目.

    Attributes:
        ref_date: 数据的日期。
        ref_hour: 数据的小时。
        callback_count: 通过服务器配置地址获得消息后，被动回复用户消息的次数。
        fail_count: 上述动作的失败次数。
        total_time_cost: 总耗时，除以callback_count即为平均耗时。
        max_time_cost: 最大耗时。
    """

    ref_date: Optional[str] = Field(None, description="数据的日期")
    ref_hour: Optional[JSONNumber] = Field(None, description="数据的小时")
    callback_count: Optional[int] = Field(
        None, description="通过服务器配置地址获得消息后，被动回复用户消息的次数"
    )
    fail_count: Optional[int] = Field(None, description="上述动作的失败次数")
    total_time_cost: Optional[int] = Field(
        None, description="总耗时，除以callback_count即为平均耗时"
    )
    max_time_cost: Optional[int] = Field(None, description="最大耗时")


class GetInterfaceSummaryHourResponse(BaseResponse):
    """按小时查询被动回复接口的调用次数、失败次数和耗时的响应数据.

    Attributes:
        list: 数据列表。
    """

    list: Optional[
        Union[GetInterfaceSummaryHourList, List[GetInterfaceSummaryHourList]]
    ] = Field(None, description="数据列表")


class GetInterfaceSummaryRequest(BaseRequest):
    """查询指定日期内被动回复接口的调用次数、失败次数和耗时的请求参数.

    Attributes:
        begin_date: 起始日期(YYYY-MM-DD格式)。
        end_date: 结束日期(最大时间跨度30天)。
    """

    begin_date: ISODateString = Field(description="起始日期(YYYY-MM-DD格式)。")
    end_date: Annotated[ISODateString, date_span(range(31))] = Field(
        description="结束日期(最大时间跨度30天)。"
    )


class GetInterfaceSummaryHourRequest(BaseRequest):
    """按小时查询被动回复接口的调用次数、失败次数和耗时的请求参数.

    Attributes:
        begin_date: 查询起始日期。
        end_date: 查询结束日期。
    """

    begin_date: str = Field(description="查询起始日期。")
    end_date: str = Field(description="查询结束日期。")
