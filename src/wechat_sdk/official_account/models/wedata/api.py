from typing import Annotated, List, Optional, Union

from pydantic import Field

from wechat_sdk.core.models import (
    BaseRequest,
    BaseResponse,
    ISODateString,
    JSONNumber,
    date_span,
)
from wechat_sdk.core.models import StatusResponse as StatusResponse


class GetInterfaceSummaryList(BaseResponse):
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
    list: Optional[Union[GetInterfaceSummaryList, List[GetInterfaceSummaryList]]] = (
        Field(None, description="数据列表")
    )


class GetInterfaceSummaryHourList(BaseResponse):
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
    list: Optional[
        Union[GetInterfaceSummaryHourList, List[GetInterfaceSummaryHourList]]
    ] = Field(None, description="数据列表")


class GetInterfaceSummaryRequest(BaseRequest):
    begin_date: ISODateString = Field(description="起始日期(YYYY-MM-DD格式)。")
    end_date: Annotated[ISODateString, date_span(range(31))] = Field(
        description="结束日期(最大时间跨度30天)。"
    )


class GetInterfaceSummaryHourRequest(BaseRequest):
    begin_date: str = Field(description="查询起始日期。")
    end_date: str = Field(description="查询结束日期。")
