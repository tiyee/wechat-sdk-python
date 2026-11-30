from typing import Annotated, Optional

from pydantic import Field

from wechat_sdk.core.models import (
    BaseRequest,
    BaseResponse,
    CompactDateString,
    JSONNumber,
    date_span,
)
from wechat_sdk.core.models import StatusResponse as StatusResponse


class GetDailyRetainVisitUvNew(BaseResponse):
    key: Optional[JSONNumber] = Field(
        None, description="标识，0开始，表示当天，1表示1天后"
    )
    value: Optional[JSONNumber] = Field(
        None,
        description="key对应日期的新增用户数/活跃用户数（key=0时）或留存用户数（k>0时）",
    )


class GetDailyRetainVisitUv(BaseResponse):
    key: Optional[JSONNumber] = Field(
        None, description="标识，0开始，表示当天，1表示1天后"
    )
    value: Optional[JSONNumber] = Field(
        None,
        description="key对应日期的新增用户数/活跃用户数（key=0时）或留存用户数（k>0时）",
    )


class GetDailyRetainResponse(BaseResponse):
    ref_date: Optional[str] = Field(None, description="日期")
    visit_uv_new: Optional[list[GetDailyRetainVisitUvNew]] = Field(
        None, description="新增用户留存"
    )
    visit_uv: Optional[list[GetDailyRetainVisitUv]] = Field(
        None, description="活跃用户留存"
    )


class GetMonthlyRetainResponse(BaseResponse):
    ref_date: Optional[str] = Field(None, description='时间，如："201702"')
    visit_uv_new: Optional[list[GetDailyRetainVisitUvNew]] = Field(
        None, description="新增用户留存"
    )
    visit_uv: Optional[list[GetDailyRetainVisitUv]] = Field(
        None, description="活跃用户留存"
    )


class GetWeeklyRetainResponse(BaseResponse):
    ref_date: Optional[str] = Field(None, description='时间，如："20170306-20170312"')
    visit_uv_new: Optional[list[GetDailyRetainVisitUvNew]] = Field(
        None, description="新增用户留存"
    )
    visit_uv: Optional[list[GetDailyRetainVisitUv]] = Field(
        None, description="活跃用户留存"
    )


class GetDailyRetainRequest(BaseRequest):
    begin_date: CompactDateString = Field(description="开始日期。")
    end_date: Annotated[CompactDateString, date_span((0,))] = Field(
        description="结束日期，限定查询1天数据，允许设置的最大值为昨日。"
    )


class GetMonthlyRetainRequest(BaseRequest):
    begin_date: str = Field(description="开始日期，为自然月第一天。")
    end_date: str = Field(
        description="结束日期，为自然月最后一天，限定查询一个月数据。"
    )


class GetWeeklyRetainRequest(BaseRequest):
    begin_date: str = Field(description="开始日期，为周一日期。")
    end_date: str = Field(description="结束日期，为周日日期，限定查询一周数据。")
