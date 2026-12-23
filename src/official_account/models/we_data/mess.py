"""公众号数据统计消息的数据模型."""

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


class GetUpstreamMsgList(BaseResponse):
    """数据条目.

    Attributes:
        ref_date: 数据的日期，需在begin_date和end_date之间。
        msg_type: 消息类型，代表含义如下： 1代表文字 2代表图片 3代表语音 4代表视频 6代表第三方应用消息（链接消息）。
        msg_user: 上行发送了（向公众号发送了）消息的用户数。
        msg_count: 上行发送了消息的消息总数。
    """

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
    """按天查询用户向账号发送的消息数量和发送人数的响应数据.

    Attributes:
        list: 数据列表。
    """

    list: Optional[List[GetUpstreamMsgList]] = Field(None, description="数据列表")


class GetUpstreamMsgDistList(BaseResponse):
    """数据条目.

    Attributes:
        ref_date: 数据的日期，需在begin_date和end_date之间。
        count_interval: 当日发送消息量分布的区间，0代表 “0”，1代表“1-5”，2代表“6-10”，3代表“10次以上”。
        msg_user: 上行发送了（向公众号发送了）消息的用户数。
    """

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
    """按用户每日发送消息的次数区间统计人数分布的响应数据.

    Attributes:
        list: 数据列表。
    """

    list: Optional[Union[GetUpstreamMsgDistList, List[GetUpstreamMsgDistList]]] = Field(
        None, description="数据列表"
    )


class GetUpstreamMsgDistMonthResponse(BaseResponse):
    """查询按月统计的用户消息发送次数分布的响应数据.

    Attributes:
        list: 数据列表。
    """

    list: Optional[Union[GetUpstreamMsgDistList, List[GetUpstreamMsgDistList]]] = Field(
        None, description="数据列表"
    )


class GetUpstreamMsgDistWeekResponse(BaseResponse):
    """查询按周统计的用户消息发送次数分布的响应数据.

    Attributes:
        list: 数据列表。
    """

    list: Optional[Union[GetUpstreamMsgDistList, List[GetUpstreamMsgDistList]]] = Field(
        None, description="数据列表"
    )


class GetUpstreamMsgHourList(BaseResponse):
    """数据条目.

    Attributes:
        ref_date: 数据的日期，需在begin_date和end_date之间。
        msg_type: 消息类型，代表含义如下： 1代表文字 2代表图片 3代表语音 4代表视频 6代表第三方应用消息（链接消息）。
        msg_user: 上行发送了（向公众号发送了）消息的用户数。
        msg_count: 上行发送了消息的消息总数。
        ref_hour: 统计时段所在的小时。
    """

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
    """按小时查询用户向账号发送的消息数量和发送人数的响应数据.

    Attributes:
        list: 数据列表。
    """

    list: Optional[List[GetUpstreamMsgHourList]] = Field(None, description="数据列表")


class GetUpstreamMsgMonthResponse(BaseResponse):
    """按月查询用户向账号发送的消息数量和发送人数的响应数据.

    Attributes:
        list: 数据列表。
    """

    list: Optional[List[GetUpstreamMsgList]] = Field(None, description="数据列表")


class GetUpstreamMsgWeekResponse(BaseResponse):
    """按周查询用户向账号发送的消息数量和发送人数的响应数据.

    Attributes:
        list: 数据列表。
    """

    list: Optional[List[GetUpstreamMsgList]] = Field(None, description="数据列表")


class GetUpstreamMsgRequest(BaseRequest):
    """按天查询用户向账号发送的消息数量和发送人数的请求参数.

    Attributes:
        begin_date: 起始日期(格式: yyyy-MM-dd)，与end_date差值小于7天。
        end_date: 结束日期(最大值为昨日)。
    """

    begin_date: ISODateString = Field(
        description="起始日期(格式: yyyy-MM-dd)，与end_date差值小于7天。"
    )
    end_date: Annotated[ISODateString, date_span(range(7))] = Field(
        description="结束日期(最大值为昨日)。"
    )


class GetUpstreamMsgDistRequest(BaseRequest):
    """按用户每日发送消息的次数区间统计人数分布的请求参数.

    Attributes:
        begin_date: 起始日期(格式: yyyy-MM-dd)，跨度不超过15天。
        end_date: 结束日期。
    """

    begin_date: ISODateString = Field(
        description="起始日期(格式: yyyy-MM-dd)，跨度不超过15天。"
    )
    end_date: Annotated[ISODateString, date_span(range(16))] = Field(
        description="结束日期。"
    )


class GetUpstreamMsgDistMonthRequest(BaseRequest):
    """查询按月统计的用户消息发送次数分布的请求参数.

    Attributes:
        begin_date: 起始日期(格式: yyyy-MM-dd)，跨度不超过15天。
        end_date: 结束日期。
    """

    begin_date: ISODateString = Field(
        description="起始日期(格式: yyyy-MM-dd)，跨度不超过15天。"
    )
    end_date: Annotated[ISODateString, date_span(range(16))] = Field(
        description="结束日期。"
    )


class GetUpstreamMsgDistWeekRequest(BaseRequest):
    """查询按周统计的用户消息发送次数分布的请求参数.

    Attributes:
        begin_date: 起始日期(格式: yyyy-MM-dd)，跨度不超过15天。
        end_date: 结束日期。
    """

    begin_date: ISODateString = Field(
        description="起始日期(格式: yyyy-MM-dd)，跨度不超过15天。"
    )
    end_date: Annotated[ISODateString, date_span(range(16))] = Field(
        description="结束日期。"
    )


class GetUpstreamMsgHourRequest(BaseRequest):
    """按小时查询用户向账号发送的消息数量和发送人数的请求参数.

    Attributes:
        begin_date: 起始日期(格式: yyyy-MM-dd)。
        end_date: 结束日期(必须为同一天)。
    """

    begin_date: ISODateString = Field(description="起始日期(格式: yyyy-MM-dd)。")
    end_date: Annotated[ISODateString, date_span((0,))] = Field(
        description="结束日期(必须为同一天)。"
    )


class GetUpstreamMsgMonthRequest(BaseRequest):
    """按月查询用户向账号发送的消息数量和发送人数的请求参数.

    Attributes:
        begin_date: 起始日期(格式: yyyy-MM-dd)。
        end_date: 结束日期(必须为同一天)。
    """

    begin_date: ISODateString = Field(description="起始日期(格式: yyyy-MM-dd)。")
    end_date: Annotated[ISODateString, date_span((0,))] = Field(
        description="结束日期(必须为同一天)。"
    )


class GetUpstreamMsgWeekRequest(BaseRequest):
    """按周查询用户向账号发送的消息数量和发送人数的请求参数.

    Attributes:
        begin_date: 起始日期(格式: yyyy-MM-dd)。
        end_date: 结束日期(必须为同一天)。
    """

    begin_date: ISODateString = Field(description="起始日期(格式: yyyy-MM-dd)。")
    end_date: Annotated[ISODateString, date_span((0,))] = Field(
        description="结束日期(必须为同一天)。"
    )
