"""公众号数据统计用户的数据模型."""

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


class GetUserCumulateList(BaseResponse):
    """数据条目.

    Attributes:
        ref_date: 数据的日期。
        cumulate_user: 总用户量。
    """

    ref_date: Optional[str] = Field(None, description="数据的日期")
    cumulate_user: Optional[JSONNumber] = Field(None, description="总用户量")


class GetUserCumulateResponse(BaseResponse):
    """按日期查询账号累计关注人数的响应数据.

    Attributes:
        list: 数据列表。
    """

    list: Optional[Union[GetUserCumulateList, List[GetUserCumulateList]]] = Field(
        None, description="数据列表"
    )


class GetUserSummaryList(BaseResponse):
    """数据条目.

    Attributes:
        ref_date: 数据的日期。
        user_source: 用户的渠道。
        new_user: 新增的用户数量。
        cancel_user: 取消关注的用户数量，new_user减去cancel_user即为净增用户数量。
    """

    ref_date: Optional[str] = Field(None, description="数据的日期")
    user_source: Optional[JSONNumber] = Field(None, description="用户的渠道")
    new_user: Optional[int] = Field(None, description="新增的用户数量")
    cancel_user: Optional[int] = Field(
        None, description="取消关注的用户数量，new_user减去cancel_user即为净增用户数量"
    )


class GetUserSummaryResponse(BaseResponse):
    """按日期查询账号新增关注和取消关注的人数的响应数据.

    Attributes:
        list: 数据列表。
    """

    list: Optional[List[GetUserSummaryList]] = Field(None, description="数据列表")


class GetUserCumulateRequest(BaseRequest):
    """按日期查询账号累计关注人数的请求参数.

    Attributes:
        begin_date: 起始日期(格式yyyy-MM-dd)。
        end_date: 结束日期(最大跨度7天)。
    """

    begin_date: ISODateString = Field(description="起始日期(格式yyyy-MM-dd)。")
    end_date: Annotated[ISODateString, date_span(range(8))] = Field(
        description="结束日期(最大跨度7天)。"
    )


class GetUserSummaryRequest(BaseRequest):
    """按日期查询账号新增关注和取消关注的人数的请求参数.

    Attributes:
        begin_date: 起始日期(格式yyyy-MM-dd)。
        end_date: 结束日期(最大跨度7天)。
    """

    begin_date: ISODateString = Field(description="起始日期(格式yyyy-MM-dd)。")
    end_date: Annotated[ISODateString, date_span(range(8))] = Field(
        description="结束日期(最大跨度7天)。"
    )
