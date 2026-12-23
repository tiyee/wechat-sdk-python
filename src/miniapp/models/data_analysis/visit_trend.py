"""小程序数据分析访问趋势的数据模型."""

from typing import Annotated, List, Optional

from pydantic import Field

from ....core.models import (
    BaseRequest,
    BaseResponse,
    CompactDateString,
    JSONNumber,
    date_span,
)
from ....core.models import StatusResponse as StatusResponse


class GetDailyVisitTrendList(BaseResponse):
    """数据条目.

    Attributes:
        ref_date: 日期，格式为 yyyymmdd。
        session_cnt: 打开次数。
        visit_pv: 访问次数。
        visit_uv: 访问人数。
        visit_uv_new: 新用户数。
        stay_time_uv: 人均停留时长 (浮点型，单位：秒)。
        stay_time_session: 次均停留时长 (浮点型，单位：秒)。
        visit_depth: 平均访问深度 (浮点型)。
    """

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
    """获取用户访问小程序数据日趋势的响应数据.

    Attributes:
        list: 数据列表。
    """

    list: Optional[List[GetDailyVisitTrendList]] = Field(None, description="数据列表")


class GetMonthlyVisitTrendResponse(BaseResponse):
    """获取用户访问小程序数据月趋势的响应数据.

    Attributes:
        list: 数据列表。
    """

    list: Optional[List[GetDailyVisitTrendList]] = Field(None, description="数据列表")


class GetWeeklyVisitTrendResponse(BaseResponse):
    """获取用户访问小程序数据周趋势的响应数据.

    Attributes:
        list: 数据列表。
    """

    list: Optional[List[GetDailyVisitTrendList]] = Field(None, description="数据列表")


class GetDailyVisitTrendRequest(BaseRequest):
    """获取用户访问小程序数据日趋势的请求参数.

    Attributes:
        begin_date: 开始日期。
        end_date: 结束日期，限定查询1天数据，允许设置的最大值为昨日。
    """

    begin_date: CompactDateString = Field(description="开始日期。")
    end_date: Annotated[CompactDateString, date_span((0,))] = Field(
        description="结束日期，限定查询1天数据，允许设置的最大值为昨日。"
    )


class GetMonthlyVisitTrendRequest(BaseRequest):
    """获取用户访问小程序数据月趋势的请求参数.

    Attributes:
        begin_date: 开始日期，为自然月第一天。
        end_date: 结束日期，为自然月最后一天，限定查询一个月的数据。
    """

    begin_date: str = Field(description="开始日期，为自然月第一天。")
    end_date: str = Field(
        description="结束日期，为自然月最后一天，限定查询一个月的数据。"
    )


class GetWeeklyVisitTrendRequest(BaseRequest):
    """获取用户访问小程序数据周趋势的请求参数.

    Attributes:
        begin_date: 开始日期，为周一日期。
        end_date: 结束日期，为周日日期，限定查询一周数据。
    """

    begin_date: str = Field(description="开始日期，为周一日期。")
    end_date: str = Field(description="结束日期，为周日日期，限定查询一周数据。")
