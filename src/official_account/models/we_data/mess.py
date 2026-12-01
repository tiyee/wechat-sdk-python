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


class GetUpstreamMsgList(BaseResponse):
    ref_date: Optional[str] = Field(
        None, description="数据的日期，需在begin_date和end_date之间"
    )
    msg_type: Optional[int] = Field(
        None,
        description="消息类型，代表含义如下： 1代表文字 2代表图片 3代表语音 4代表视频 6代表第三方应用消息（链接消息）",
    )
    msg_user: Optional[JSONNumber] = Field(
        None, description="上行发送了（向公众号发送了）消息的用户数"
    )
    msg_count: Optional[int] = Field(None, description="上行发送了消息的消息总数")


class GetUpstreamMsgResponse(BaseResponse):
    list: Optional[List[GetUpstreamMsgList]] = Field(None, description="数据列表")


class GetUpstreamMsgDistList(BaseResponse):
    ref_date: Optional[str] = Field(
        None, description="数据的日期，需在begin_date和end_date之间"
    )
    count_interval: Optional[int] = Field(
        None,
        description="当日发送消息量分布的区间，0代表 “0”，1代表“1-5”，2代表“6-10”，3代表“10次以上”",
    )
    msg_user: Optional[JSONNumber] = Field(
        None, description="上行发送了（向公众号发送了）消息的用户数"
    )


class GetUpstreamMsgDistResponse(BaseResponse):
    list: Optional[Union[GetUpstreamMsgDistList, List[GetUpstreamMsgDistList]]] = Field(
        None, description="数据列表"
    )


class GetUpstreamMsgDistMonthResponse(BaseResponse):
    list: Optional[Union[GetUpstreamMsgDistList, List[GetUpstreamMsgDistList]]] = Field(
        None, description="数据列表"
    )


class GetUpstreamMsgDistWeekResponse(BaseResponse):
    list: Optional[Union[GetUpstreamMsgDistList, List[GetUpstreamMsgDistList]]] = Field(
        None, description="数据列表"
    )


class GetUpstreamMsgHourList(BaseResponse):
    ref_date: Optional[str] = Field(
        None, description="数据的日期，需在begin_date和end_date之间"
    )
    msg_type: Optional[int] = Field(
        None,
        description="消息类型，代表含义如下： 1代表文字 2代表图片 3代表语音 4代表视频 6代表第三方应用消息（链接消息）",
    )
    msg_user: Optional[JSONNumber] = Field(
        None, description="上行发送了（向公众号发送了）消息的用户数"
    )
    msg_count: Optional[int] = Field(None, description="上行发送了消息的消息总数")
    ref_hour: Optional[int] = Field(None, description="统计时段所在的小时")


class GetUpstreamMsgHourResponse(BaseResponse):
    list: Optional[List[GetUpstreamMsgHourList]] = Field(None, description="数据列表")


class GetUpstreamMsgMonthResponse(BaseResponse):
    list: Optional[List[GetUpstreamMsgList]] = Field(None, description="数据列表")


class GetUpstreamMsgWeekResponse(BaseResponse):
    list: Optional[List[GetUpstreamMsgList]] = Field(None, description="数据列表")


class GetUpstreamMsgRequest(BaseRequest):
    begin_date: ISODateString = Field(
        description="起始日期(格式: yyyy-MM-dd)，与end_date差值小于7天。"
    )
    end_date: Annotated[ISODateString, date_span(range(7))] = Field(
        description="结束日期(最大值为昨日)。"
    )


class GetUpstreamMsgDistRequest(BaseRequest):
    begin_date: ISODateString = Field(
        description="起始日期(格式: yyyy-MM-dd)，跨度不超过15天。"
    )
    end_date: Annotated[ISODateString, date_span(range(16))] = Field(
        description="结束日期。"
    )


class GetUpstreamMsgDistMonthRequest(BaseRequest):
    begin_date: ISODateString = Field(
        description="起始日期(格式: yyyy-MM-dd)，跨度不超过15天。"
    )
    end_date: Annotated[ISODateString, date_span(range(16))] = Field(
        description="结束日期。"
    )


class GetUpstreamMsgDistWeekRequest(BaseRequest):
    begin_date: ISODateString = Field(
        description="起始日期(格式: yyyy-MM-dd)，跨度不超过15天。"
    )
    end_date: Annotated[ISODateString, date_span(range(16))] = Field(
        description="结束日期。"
    )


class GetUpstreamMsgHourRequest(BaseRequest):
    begin_date: ISODateString = Field(description="起始日期(格式: yyyy-MM-dd)。")
    end_date: Annotated[ISODateString, date_span((0,))] = Field(
        description="结束日期(必须为同一天)。"
    )


class GetUpstreamMsgMonthRequest(BaseRequest):
    begin_date: ISODateString = Field(description="起始日期(格式: yyyy-MM-dd)。")
    end_date: Annotated[ISODateString, date_span((0,))] = Field(
        description="结束日期(必须为同一天)。"
    )


class GetUpstreamMsgWeekRequest(BaseRequest):
    begin_date: ISODateString = Field(description="起始日期(格式: yyyy-MM-dd)。")
    end_date: Annotated[ISODateString, date_span((0,))] = Field(
        description="结束日期(必须为同一天)。"
    )
