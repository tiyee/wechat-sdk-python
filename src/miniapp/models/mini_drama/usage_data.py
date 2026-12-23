"""小程序短剧用量统计的数据模型."""

from typing import Optional, Union

from pydantic import Field, model_validator

from ....core.models import (
    BaseRequest,
    BaseResponse,
    JSONNumber,
    check_timestamp_span,
)
from ....core.models import StatusResponse as StatusResponse


class GetCdnLogsDomesticCdnLogs(BaseResponse):
    """国内CDN节点的日志下载条目.

    Attributes:
        date: 日志所属日期。
        name: 日志名称。
        url: 日志下载链接，24小时内下载有效。
        start_time: 日志起始时间。
        end_time: 日志结束时间。
    """

    date: Optional[Union[JSONNumber, str]] = Field(None, description="日志所属日期")
    name: Optional[Union[JSONNumber, str]] = Field(None, description="日志名称")
    url: Optional[Union[JSONNumber, str]] = Field(
        None, description="日志下载链接，24小时内下载有效"
    )
    start_time: Optional[int] = Field(None, description="日志起始时间")
    end_time: Optional[int] = Field(None, description="日志结束时间")


class GetCdnLogsResponse(BaseResponse):
    """查询CDN日志下载链接列表的响应数据.

    Attributes:
        total_count: 日志下载链接总数量。
        domestic_cdn_logs: 国内CDN节点的日志下载列表。
    """

    total_count: Optional[int] = Field(None, description="日志下载链接总数量")
    domestic_cdn_logs: Optional[
        Union[GetCdnLogsDomesticCdnLogs, list[GetCdnLogsDomesticCdnLogs]]
    ] = Field(None, description="国内CDN节点的日志下载列表")


class GetCdnUsageDataItemList(BaseResponse):
    """CDN 统计数据条目.

    Attributes:
        time: 数据所在时间区间的开始时间戳。
        value: 数据大小，单位：字节。
    """

    time: Optional[int] = Field(None, description="数据所在时间区间的开始时间戳")
    value: Optional[JSONNumber] = Field(None, description="数据大小，单位：字节")


class GetCdnUsageDataResponse(BaseResponse):
    """查询CDN用量数据的响应数据.

    Attributes:
        data_interval: 时间粒度，单位：分钟。
        item_list: CDN 统计数据。
    """

    data_interval: Optional[int] = Field(None, description="时间粒度，单位：分钟")
    item_list: Optional[list[GetCdnUsageDataItemList]] = Field(
        None, description="CDN 统计数据"
    )


class ListPackagesPackageList(BaseResponse):
    """流量包详情条目.

    Attributes:
        start_time: 有效期起始时间。
        end_time: 有效期截止时间。
        used: 流量包已消耗流量的数值（MB）。
        all: 流量包总额（MB），剩余流量=流量包总额-已消耗流量。
        order_id: 订单号。
        status: 流量包状态，参考请求参数status中的说明。
        is_deleted: 是否已删除（失效），例如已退款。
        package_id: 流量包编号。
    """

    start_time: Optional[int] = Field(None, description="有效期起始时间")
    end_time: Optional[int] = Field(None, description="有效期截止时间")
    used: Optional[JSONNumber] = Field(None, description="流量包已消耗流量的数值（MB）")
    all: Optional[JSONNumber] = Field(
        None, description="流量包总额（MB），剩余流量=流量包总额-已消耗流量"
    )
    order_id: Optional[Union[str, int]] = Field(None, description="订单号")
    status: Optional[int] = Field(
        None, description="流量包状态，参考请求参数status中的说明"
    )
    is_deleted: Optional[JSONNumber] = Field(
        None, description="是否已删除（失效），例如已退款"
    )
    package_id: Optional[str] = Field(None, description="流量包编号")


class ListPackagesResponse(BaseResponse):
    """查询流量包详情的响应数据.

    Attributes:
        total_count: 当前查询条件下的流量包总数。
        package_list: 流量包详情列表。
    """

    total_count: Optional[int] = Field(None, description="当前查询条件下的流量包总数")
    package_list: Optional[list[ListPackagesPackageList]] = Field(
        None, description="流量包详情列表"
    )


class GetCdnLogsRequest(BaseRequest):
    """查询CDN日志下载链接列表的请求参数.

    Attributes:
        start_time: 起始时间戳。
        end_time: 结束时间戳，必须大于起始时间，起始到结束时间的跨度不要超过48小时（end_time-start_time<=48h）。
        limit: 每次请求的记录数上限。
        offset: 从首条记录起计算的分页偏移量。
        query_type: 查询类型，0：通用播放流量和短剧播放器定向流量；1：短剧播放器定向流量；2：通用播放流量。默认值为0。
    """

    start_time: int = Field(description="起始时间戳。")
    end_time: int = Field(
        description="结束时间戳，必须大于起始时间，起始到结束时间的跨度不要超过48小时（end_time-start_time<=48h）。"
    )
    limit: Optional[int] = Field(None, description="每次请求的记录数上限。")
    offset: Optional[int] = Field(None, description="从首条记录起计算的分页偏移量。")
    query_type: Optional[int] = Field(
        0,
        description="查询类型，0：通用播放流量和短剧播放器定向流量；1：短剧播放器定向流量；2：通用播放流量。默认值为0。",
    )

    @model_validator(mode="after")
    def check_time_range(self):
        """检查起止时间和允许的区间长度.

        Returns:
            通过校验的 GetCdnLogsRequest 实例。
        """
        check_timestamp_span(self.start_time, self.end_time, 48 * 3600, minimum=1)
        return self


class GetCdnUsageDataRequest(BaseRequest):
    """查询CDN用量数据的请求参数.

    Attributes:
        start_time: 起始时间戳。
        end_time: 截止时间戳。
        data_interval: 用量数据的时间粒度，单位：分钟，取值有：5：5 分钟粒度，返回指定查询时间内5分钟粒度的明细数据。
        query_type: 查询类型，0：通用播放流量和短剧播放器定向流量；1：短剧播放器定向流量；2：通用播放流量。默认值为0。
    """

    start_time: int = Field(description="起始时间戳。")
    end_time: int = Field(description="截止时间戳。")
    data_interval: str = Field(
        description="用量数据的时间粒度，单位：分钟，取值有：5：5 分钟粒度，返回指定查询时间内5分钟粒度的明细数据。"
    )
    query_type: Optional[int] = Field(
        0,
        description="查询类型，0：通用播放流量和短剧播放器定向流量；1：短剧播放器定向流量；2：通用播放流量。默认值为0。",
    )


class ListPackagesRequest(BaseRequest):
    """查询流量包详情的请求参数.

    Attributes:
        status: 按流量包状态过滤，取值有：0-不过滤，1-有效的，2-无效的，3-过期的。
        offset: 偏移值，分页请求用。
        limit: 分页大小，最大值为100。
        query_type: 查询类型，0：通用流量；1：定向流量。默认值为0。
    """

    status: int = Field(
        description="按流量包状态过滤，取值有：0-不过滤，1-有效的，2-无效的，3-过期的。"
    )
    offset: int = Field(description="偏移值，分页请求用。")
    limit: int = Field(le=100, description="分页大小，最大值为100。")
    query_type: Optional[int] = Field(
        0, description="查询类型，0：通用流量；1：定向流量。默认值为0。"
    )
