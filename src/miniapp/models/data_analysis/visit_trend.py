from typing import Annotated, List, Optional

from pydantic import Field

from wechat_sdk.core.models import (
    BaseRequest,
    BaseResponse,
    CompactDateString,
    JSONNumber,
    date_span,
)
from wechat_sdk.core.models import StatusResponse as StatusResponse


class GetDailyVisitTrendList(BaseResponse):
    ref_date: Optional[str] = Field(None, description="日期，格式为 yyyymmdd")
    session_cnt: Optional[int] = Field(None, description="打开次数")
    visit_pv: Optional[int] = Field(None, ge=0, description="访问次数")
    visit_uv: Optional[JSONNumber] = Field(None, description="访问人数")
    visit_uv_new: Optional[JSONNumber] = Field(None, description="新用户数")
    stay_time_uv: Optional[JSONNumber] = Field(
        None, description="人均停留时长 (浮点型，单位：秒)"
    )
    stay_time_session: Optional[JSONNumber] = Field(
        None, description="次均停留时长 (浮点型，单位：秒)"
    )
    visit_depth: Optional[JSONNumber] = Field(None, description="平均访问深度 (浮点型)")


class GetDailyVisitTrendResponse(BaseResponse):
    list: Optional[List[GetDailyVisitTrendList]] = Field(None, description="数据列表")


class GetMonthlyVisitTrendResponse(BaseResponse):
    list: Optional[List[GetDailyVisitTrendList]] = Field(None, description="数据列表")


class GetWeeklyVisitTrendResponse(BaseResponse):
    list: Optional[List[GetDailyVisitTrendList]] = Field(None, description="数据列表")


class GetDailyVisitTrendRequest(BaseRequest):
    begin_date: CompactDateString = Field(description="开始日期。")
    end_date: Annotated[CompactDateString, date_span((0,))] = Field(
        description="结束日期，限定查询1天数据，允许设置的最大值为昨日。"
    )


class GetMonthlyVisitTrendRequest(BaseRequest):
    begin_date: str = Field(description="开始日期，为自然月第一天。")
    end_date: str = Field(
        description="结束日期，为自然月最后一天，限定查询一个月的数据。"
    )


class GetWeeklyVisitTrendRequest(BaseRequest):
    begin_date: str = Field(description="开始日期，为周一日期。")
    end_date: str = Field(description="结束日期，为周日日期，限定查询一周数据。")
