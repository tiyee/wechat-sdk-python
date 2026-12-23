"""视频号留资管理的数据模型."""

from typing import Optional

from pydantic import Field

from ...core.models import BaseRequest, BaseResponse, JSONNumber
from ...core.models import StatusResponse as StatusResponse


class GetLeadsInfoByRequestIdUserDataLeadsData(BaseResponse):
    """线索数据条目.

    Attributes:
        title: 标题。
        value: 值。
    """

    title: Optional[str] = Field(None, description="标题")
    value: Optional[str] = Field(None, description="值")


class GetLeadsInfoByRequestIdUserData(BaseResponse):
    """用户留资信息条目.

    Attributes:
        anchor_nickname: 名称。
        live_start_time: 直播开始时间。
        live_description: 直播描述。
        close_flag: 关闭标识。
        leads_data: 线索数据。
    """

    anchor_nickname: Optional[str] = Field(None, description="名称")
    live_start_time: Optional[int] = Field(None, description="直播开始时间")
    live_description: Optional[str] = Field(None, description="直播描述")
    close_flag: Optional[JSONNumber] = Field(None, description="关闭标识")
    leads_data: Optional[list[GetLeadsInfoByRequestIdUserDataLeadsData]] = Field(
        None, description="线索数据"
    )


class GetLeadsInfoByRequestIdResponse(BaseResponse):
    """按直播场次获取留资信息详情的响应数据.

    Attributes:
        user_data: 用户留资信息列表。
        last_buffer: 本次翻页的上下文，用于顺序翻页请求。
        continue_flag: 是否还有留资信息。
    """

    user_data: Optional[list[GetLeadsInfoByRequestIdUserData]] = Field(
        None, description="用户留资信息列表"
    )
    last_buffer: Optional[str] = Field(
        None, description="本次翻页的上下文，用于顺序翻页请求"
    )
    continue_flag: Optional[bool] = Field(None, description="是否还有留资信息")


class GetLeadsInfoByComponentIdUserData(BaseResponse):
    """用户留资信息条目.

    Attributes:
        anchor_nickname: 主播昵称。
        live_start_time: 直播开始时间。
        leads_data: 线索数据。
    """

    anchor_nickname: Optional[str] = Field(None, description="主播昵称")
    live_start_time: Optional[int] = Field(None, description="直播开始时间")
    leads_data: Optional[list[GetLeadsInfoByRequestIdUserDataLeadsData]] = Field(
        None, description="线索数据"
    )


class GetLeadsInfoByComponentIdResponse(BaseResponse):
    """按留资组件和时间范围查询用户留资详情的响应数据.

    Attributes:
        user_data: 用户留资信息列表。
        last_buffer: 本次翻页的上下文，用于顺序翻页请求。
        continue_flag: 是否还有留资信息。
    """

    user_data: Optional[list[GetLeadsInfoByComponentIdUserData]] = Field(
        None, description="用户留资信息列表"
    )
    last_buffer: Optional[str] = Field(
        None, description="本次翻页的上下文，用于顺序翻页请求"
    )
    continue_flag: Optional[bool] = Field(None, description="是否还有留资信息")


class GetLeadsRequestIdItem(BaseResponse):
    """直播功能条目.

    Attributes:
        request_id: 某一场直播对应的留资信息请求id。
        live_start_time: 直播开始时间。
        live_description: 直播描述。
    """

    request_id: Optional[str] = Field(
        None, description="某一场直播对应的留资信息请求id"
    )
    live_start_time: Optional[int] = Field(None, description="直播开始时间")
    live_description: Optional[str] = Field(None, description="直播描述")


class GetLeadsRequestIdResponse(BaseResponse):
    """查询留资组件关联的直播场次请求标识的响应数据.

    Attributes:
        item: 直播功能。
        last_buffer: 本次翻页的上下文，用于顺序翻页请求。
        continue_flag: 是否还有留资信息。
    """

    item: Optional[list[GetLeadsRequestIdItem]] = Field(None, description="直播功能")
    last_buffer: Optional[str] = Field(
        None, description="本次翻页的上下文，用于顺序翻页请求"
    )
    continue_flag: Optional[bool] = Field(None, description="是否还有留资信息")


class GetLeadsComponentPromoteRecordRecordData(BaseResponse):
    """留资组件直播推广记录条目.

    Attributes:
        anchor_nickname: 名称。
        live_description: 直播描述。
        live_start_time: 直播开始时间。
        live_audience_count: 直播观众数量。
        exposure_uv: uv值。
        click_uv: 点击率。
        exposure_click_rate: 点击转化率。
        leads_num: 线索数量。
        close_flag: 关闭标志。
    """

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
    """获取留资组件直播推广记录信息详情的响应数据.

    Attributes:
        record_data: 留资组件直播推广记录列表。
        last_buffer: 本次翻页的上下文，用于顺序翻页请求。
        continue_flag: 是否还有直播推广记录信息。
    """

    record_data: Optional[list[GetLeadsComponentPromoteRecordRecordData]] = Field(
        None, description="留资组件直播推广记录列表"
    )
    last_buffer: Optional[str] = Field(
        None, description="本次翻页的上下文，用于顺序翻页请求"
    )
    continue_flag: Optional[bool] = Field(None, description="是否还有直播推广记录信息")


class GetLeadsComponentIdItem(BaseResponse):
    """留资组件条目.

    Attributes:
        leads_component_id: 留资组件id。
        leads_description: 留资组件标题。
        status: 留资组件状态码，枚举值详情请参考下文。
    """

    leads_component_id: Optional[str] = Field(None, description="留资组件id")
    leads_description: Optional[str] = Field(None, description="留资组件标题")
    status: Optional[int] = Field(
        None, description="留资组件状态码，枚举值详情请参考下文"
    )


class GetLeadsComponentIdResponse(BaseResponse):
    """查询账号的留资组件 ID 列表的响应数据.

    Attributes:
        item: 留资组件。
        last_buffer: 本次翻页的上下文，用于顺序翻页请求。
        continue_flag: 是否还有留资组件Id。
    """

    item: Optional[list[GetLeadsComponentIdItem]] = Field(None, description="留资组件")
    last_buffer: Optional[str] = Field(
        None, description="本次翻页的上下文，用于顺序翻页请求"
    )
    continue_flag: Optional[bool] = Field(None, description="是否还有留资组件Id")


class GetLeadsInfoByRequestIdRequest(BaseRequest):
    """按直播场次获取留资信息详情的请求参数.

    Attributes:
        request_id: 用于查询某个留资组件某场直播收集的留资信息。
        last_buffer: 顺序翻页，传入上次请求返回的last_buffer, 会从上次返回的结果往后翻一页。
        version: 接口版本号。
    """

    request_id: str = Field(description="用于查询某个留资组件某场直播收集的留资信息。")
    last_buffer: Optional[str] = Field(
        None,
        description="顺序翻页，传入上次请求返回的last_buffer, 会从上次返回的结果往后翻一页。",
    )
    version: int = Field(description="接口版本号。")


class GetLeadsInfoByComponentIdRequest(BaseRequest):
    """按留资组件和时间范围查询用户留资详情的请求参数.

    Attributes:
        leads_component_id: 用于查询某个留资组件某段时间内收集的留资信息。
        start_time: 开始时间。
        end_time: 结束时间。
        last_buffer: 顺序翻页，传入上次请求返回的last_buffer, 会从上次返回的结果往后翻一页。
        version: 接口版本号。
    """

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
    """查询留资组件关联的直播场次请求标识的请求参数.

    Attributes:
        leads_component_id: 用于查询某个留资组件的直播列表对应的request_id列表信息。
        last_buffer: 顺序翻页，传入上次请求返回的last_buffer, 会从上次返回的结果往后翻一页。
    """

    leads_component_id: str = Field(
        description="用于查询某个留资组件的直播列表对应的request_id列表信息。"
    )
    last_buffer: Optional[str] = Field(
        None,
        description="顺序翻页，传入上次请求返回的last_buffer, 会从上次返回的结果往后翻一页。",
    )


class GetLeadsComponentPromoteRecordRequest(BaseRequest):
    """获取留资组件直播推广记录信息详情的请求参数.

    Attributes:
        leads_component_id: 用于查询某个留资组件某段时间内的直播推广记录信息。
        start_time: 开始时间。
        end_time: 结束时间。
        last_buffer: 顺序翻页，传入上次请求返回的last_buffer, 会从上次返回的结果往后翻一页。
    """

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
    """查询账号的留资组件 ID 列表的请求参数.

    Attributes:
        last_buffer: 顺序翻页，传入上次请求返回的last_buffer, 会从上次返回的结果往后翻一页。
    """

    last_buffer: Optional[str] = Field(
        None,
        description="顺序翻页，传入上次请求返回的last_buffer, 会从上次返回的结果往后翻一页。",
    )
