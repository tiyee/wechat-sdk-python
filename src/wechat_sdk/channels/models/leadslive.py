from typing import Optional, Union

from pydantic import Field

from wechat_sdk.core.models import BaseRequest, BaseResponse
from wechat_sdk.core.models import StatusResponse as StatusResponse


class FinderAttributes(BaseResponse):
    uniq_id: Optional[str] = Field(None, description="视频号唯一标识")
    nickname: Optional[str] = Field(None, description="视频号昵称")
    fans_count: Optional[int] = Field(None, description="视频号的粉丝数")


class GetFinderAttrByAppIDResponse(BaseResponse):
    finder_attr: Optional[Union[FinderAttributes, list[FinderAttributes]]] = Field(
        None, description="视频号信息"
    )


class GetFinderLiveDataListItem(BaseResponse):
    export_id: Optional[str] = Field(None, description="直播唯一id")
    live_start_time: Optional[int] = Field(None, description="开播时间戳")
    live_duration_in_seconds: Optional[int] = Field(None, description="直播时长")
    total_audience_count: Optional[int] = Field(None, description="观看人数")
    total_cheer_count: Optional[int] = Field(None, description="喝彩次数")
    forward_count: Optional[int] = Field(None, description="分享次数")
    total_comment_count: Optional[int] = Field(None, description="评论条数")
    audiences_avg_seconds: Optional[int] = Field(None, description="人均观看时长")
    max_online_count: Optional[int] = Field(None, description="最高在线人数")
    new_follow_count: Optional[int] = Field(None, description="新增粉丝")
    new_follow_count_biz: Optional[int] = Field(None, description="公众号新增粉丝")


class GetFinderLiveDataListResponse(BaseResponse):
    last_buffer: Optional[str] = Field(
        None, description="本次翻页的上下文，用于顺序翻页请求"
    )
    continue_flag: Optional[bool] = Field(None, description="是否还有直播")
    item: Optional[list[GetFinderLiveDataListItem]] = Field(
        None, description="直播信息"
    )


class GetFinderLiveLeadsDataItem(BaseResponse):
    component_type: Optional[int] = Field(
        None, description="组件类型，枚举值详情请参考下文"
    )
    traffic_type: Optional[int] = Field(
        None, description="流量来源，枚举值详情请参考下文"
    )
    leads_count: Optional[int] = Field(None, description="留资条数")


class GetFinderLiveLeadsDataResponse(BaseResponse):
    item: Optional[list[GetFinderLiveLeadsDataItem]] = Field(
        None, description="留资详情"
    )


class GetFinderLiveDataListRequest(BaseRequest):
    start_time: Optional[int] = Field(
        None, description="查询范围的开始时间（与关播时间对比）。"
    )
    end_time: Optional[int] = Field(
        None, description="查询范围的结束时间（与关播时间对比）。"
    )
    last_buffer: Optional[str] = Field(
        None,
        description="顺序翻页，传入上次请求返回的last_buffer, 会从上次返回的结果往后翻一页。",
    )


class GetFinderLiveLeadsDataRequest(BaseRequest):
    start_time: int = Field(description="查询范围的开始时间（与用户留资时间对比）。")
    end_time: int = Field(description="查询范围的结束时间（与用户留资时间对比）。")
    source_type: Optional[int] = Field(
        None, description="来源类型，枚举值详情请参考下文。"
    )
