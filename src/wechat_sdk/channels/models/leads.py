from typing import Optional

from pydantic import Field

from wechat_sdk.core.models import BaseRequest, BaseResponse, JSONNumber
from wechat_sdk.core.models import StatusResponse as StatusResponse


class GetLeadsinfobyrequestidUserDataLeadsData(BaseResponse):
    title: Optional[str] = Field(None, description="标题")
    value: Optional[str] = Field(None, description="值")


class GetLeadsinfobyrequestidUserData(BaseResponse):
    anchor_nickname: Optional[str] = Field(None, description="名称")
    live_start_time: Optional[int] = Field(None, description="直播开始时间")
    live_description: Optional[str] = Field(None, description="直播描述")
    close_flag: Optional[JSONNumber] = Field(None, description="关闭标识")
    leads_data: Optional[list[GetLeadsinfobyrequestidUserDataLeadsData]] = Field(
        None, description="线索数据"
    )


class GetLeadsinfobyrequestidResponse(BaseResponse):
    user_data: Optional[list[GetLeadsinfobyrequestidUserData]] = Field(
        None, description="用户留资信息列表"
    )
    last_buffer: Optional[str] = Field(
        None, description="本次翻页的上下文，用于顺序翻页请求"
    )
    continue_flag: Optional[bool] = Field(None, description="是否还有留资信息")


class GetLeadsinfobycomponentidUserData(BaseResponse):
    anchor_nickname: Optional[str] = Field(None, description="主播昵称")
    live_start_time: Optional[int] = Field(None, description="直播开始时间")
    leads_data: Optional[list[GetLeadsinfobyrequestidUserDataLeadsData]] = Field(
        None, description="线索数据"
    )


class GetLeadsinfobycomponentidResponse(BaseResponse):
    user_data: Optional[list[GetLeadsinfobycomponentidUserData]] = Field(
        None, description="用户留资信息列表"
    )
    last_buffer: Optional[str] = Field(
        None, description="本次翻页的上下文，用于顺序翻页请求"
    )
    continue_flag: Optional[bool] = Field(None, description="是否还有留资信息")


class GetLeadsRequestIdItem(BaseResponse):
    request_id: Optional[str] = Field(
        None, description="某一场直播对应的留资信息请求id"
    )
    live_start_time: Optional[int] = Field(None, description="直播开始时间")
    live_description: Optional[str] = Field(None, description="直播描述")


class GetLeadsRequestIdResponse(BaseResponse):
    item: Optional[list[GetLeadsRequestIdItem]] = Field(None, description="直播功能")
    last_buffer: Optional[str] = Field(
        None, description="本次翻页的上下文，用于顺序翻页请求"
    )
    continue_flag: Optional[bool] = Field(None, description="是否还有留资信息")


class GetLeadsComponentPromoteRecordRecordData(BaseResponse):
    anchor_nickname: Optional[str] = Field(None, description="名称")
    live_description: Optional[str] = Field(None, description="直播描述")
    live_start_time: Optional[int] = Field(None, description="直播开始时间")
    live_audience_count: Optional[str] = Field(None, description="直播观众数量")
    exposure_uv: Optional[str] = Field(None, description="uv值")
    click_uv: Optional[str] = Field(None, description="点击率")
    exposure_click_rate: Optional[bool] = Field(None, description="点击转化率")
    leads_num: Optional[str] = Field(None, description="线索数量")
    close_flag: Optional[JSONNumber] = Field(None, description="关闭标志")


class GetLeadsComponentPromoteRecordResponse(BaseResponse):
    record_data: Optional[list[GetLeadsComponentPromoteRecordRecordData]] = Field(
        None, description="留资组件直播推广记录列表"
    )
    last_buffer: Optional[str] = Field(
        None, description="本次翻页的上下文，用于顺序翻页请求"
    )
    continue_flag: Optional[bool] = Field(None, description="是否还有直播推广记录信息")


class GetLeadsComponentIdItem(BaseResponse):
    leads_component_id: Optional[str] = Field(None, description="留资组件id")
    leads_description: Optional[str] = Field(None, description="留资组件标题")
    status: Optional[int] = Field(
        None, description="留资组件状态码，枚举值详情请参考下文"
    )


class GetLeadsComponentIdResponse(BaseResponse):
    item: Optional[list[GetLeadsComponentIdItem]] = Field(None, description="留资组件")
    last_buffer: Optional[str] = Field(
        None, description="本次翻页的上下文，用于顺序翻页请求"
    )
    continue_flag: Optional[bool] = Field(None, description="是否还有留资组件Id")


class GetLeadsinfobyrequestidRequest(BaseRequest):
    request_id: str = Field(description="用于查询某个留资组件某场直播收集的留资信息。")
    last_buffer: Optional[str] = Field(
        None,
        description="顺序翻页，传入上次请求返回的last_buffer, 会从上次返回的结果往后翻一页。",
    )
    version: int = Field(description="接口版本号。")


class GetLeadsinfobycomponentidRequest(BaseRequest):
    leads_component_id: str = Field(
        description="用于查询某个留资组件某段时间内收集的留资信息。"
    )
    start_time: Optional[int] = Field(None, description="开始时间。")
    end_time: Optional[int] = Field(None, description="结束时间。")
    last_buffer: Optional[str] = Field(
        None,
        description="顺序翻页，传入上次请求返回的last_buffer, 会从上次返回的结果往后翻一页。",
    )
    version: int = Field(description="接口版本号。")


class GetLeadsRequestIdRequest(BaseRequest):
    leads_component_id: str = Field(
        description="用于查询某个留资组件的直播列表对应的request_id列表信息。"
    )
    last_buffer: Optional[str] = Field(
        None,
        description="顺序翻页，传入上次请求返回的last_buffer, 会从上次返回的结果往后翻一页。",
    )


class GetLeadsComponentPromoteRecordRequest(BaseRequest):
    leads_component_id: str = Field(
        description="用于查询某个留资组件某段时间内的直播推广记录信息。"
    )
    start_time: Optional[int] = Field(None, description="开始时间。")
    end_time: Optional[int] = Field(None, description="结束时间。")
    last_buffer: Optional[str] = Field(
        None,
        description="顺序翻页，传入上次请求返回的last_buffer, 会从上次返回的结果往后翻一页。",
    )


class GetLeadsComponentIdRequest(BaseRequest):
    last_buffer: Optional[str] = Field(
        None,
        description="顺序翻页，传入上次请求返回的last_buffer, 会从上次返回的结果往后翻一页。",
    )
