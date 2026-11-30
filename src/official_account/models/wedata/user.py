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


class GetUsercumulateList(BaseResponse):
    ref_date: Optional[str] = Field(None, description="数据的日期")
    cumulate_user: Optional[JSONNumber] = Field(None, description="总用户量")


class GetUsercumulateResponse(BaseResponse):
    list: Optional[Union[GetUsercumulateList, List[GetUsercumulateList]]] = Field(
        None, description="数据列表"
    )


class GetUserSummaryList(BaseResponse):
    ref_date: Optional[str] = Field(None, description="数据的日期")
    user_source: Optional[JSONNumber] = Field(None, description="用户的渠道")
    new_user: Optional[int] = Field(None, description="新增的用户数量")
    cancel_user: Optional[int] = Field(
        None, description="取消关注的用户数量，new_user减去cancel_user即为净增用户数量"
    )


class GetUserSummaryResponse(BaseResponse):
    list: Optional[List[GetUserSummaryList]] = Field(None, description="数据列表")


class GetUsercumulateRequest(BaseRequest):
    begin_date: ISODateString = Field(description="起始日期(格式yyyy-MM-dd)。")
    end_date: Annotated[ISODateString, date_span(range(8))] = Field(
        description="结束日期(最大跨度7天)。"
    )


class GetUserSummaryRequest(BaseRequest):
    begin_date: ISODateString = Field(description="起始日期(格式yyyy-MM-dd)。")
    end_date: Annotated[ISODateString, date_span(range(8))] = Field(
        description="结束日期(最大跨度7天)。"
    )
