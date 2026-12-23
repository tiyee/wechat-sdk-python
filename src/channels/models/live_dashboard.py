"""视频号直播看板的数据模型."""

from typing import Optional

from pydantic import Field

from ...core.models import (
    BaseRequest,
    BaseResponse,
    JSONNumber,
    JSONValue,
)
from ...core.models import StatusResponse as StatusResponse


class LiveRecord(BaseResponse):
    """直播信息条目.

    Attributes:
        export_id: 直播唯一ID。
        create_time: 直播创建时间。
    """

    export_id: Optional[str] = Field(None, description="直播唯一ID")
    create_time: Optional[int] = Field(None, description="直播创建时间")


class GetLiveListResponse(BaseResponse):
    """获取直播大屏直播列表的响应数据.

    Attributes:
        trace_id: 追踪ID，报bug带。
        live_items: 直播信息。
        has_more: 是否还有下一页。
    """

    trace_id: Optional[str] = Field(None, description="追踪ID，报bug带")
    live_items: Optional[list[LiveRecord]] = Field(None, description="直播信息")
    has_more: Optional[bool] = Field(None, description="是否还有更多的直播")


class GetLiveDataLiveDashboardDataLiveDashboardData2Summary(BaseResponse):
    """直播基础数据.

    Attributes:
        new_watch_uv: 观看人数。
        max_online_watch_uv: 最大在线人数。
        impression_uv: 曝光人数。
        average_watch_seconds_per_audience: 平均观看时长（秒）。
        new_follow_uv: 新增关注人数。
        new_fans_club_uv: 新增粉丝团人数。
        comment_uv: 评论人数。
        reward_uv: 打赏人数。
        sharing_uv: 分享直播间人数。
        hot_quota: 热度。
    """

    new_watch_uv: Optional[JSONNumber] = Field(None, description="观看人数")
    max_online_watch_uv: Optional[JSONNumber] = Field(None, description="最大在线人数")
    impression_uv: Optional[JSONNumber] = Field(None, description="曝光人数")
    average_watch_seconds_per_audience: Optional[int] = Field(
        None, description="平均观看时长（秒）"
    )
    new_follow_uv: Optional[JSONNumber] = Field(None, description="新增关注人数")
    new_fans_club_uv: Optional[JSONNumber] = Field(None, description="新增粉丝团人数")
    comment_uv: Optional[JSONNumber] = Field(None, description="评论人数")
    reward_uv: Optional[JSONNumber] = Field(None, description="打赏人数")
    sharing_uv: Optional[JSONNumber] = Field(None, description="分享直播间人数")
    hot_quota: Optional[JSONNumber] = Field(None, description="热度")


class GetLiveDataLiveDashboardDataLiveDashboardData2Source(BaseResponse):
    """直播流量渠道的字段.

    Attributes:
        new_watch_uv: 观看人数的渠道分布。
    """

    new_watch_uv: Optional[dict[str, JSONValue]] = Field(
        None, description="观看人数的渠道分布"
    )


class GetLiveDataLiveDashboardDataLiveDashboardData2Portrait(BaseResponse):
    """直播观众画像的字段.

    Attributes:
        online_watch_uv: 在线人数的画像。
        new_watch_uv: 观看人数的画像。
    """

    online_watch_uv: Optional[dict[str, JSONValue]] = Field(
        None, description="在线人数的画像"
    )
    new_watch_uv: Optional[dict[str, JSONValue]] = Field(
        None, description="观看人数的画像"
    )


class GetLiveDataLiveDashboardDataLiveDashboardData2(BaseResponse):
    """直播看板指标数据.

    Attributes:
        summary: 直播基础数据。
        source: 直播流量渠道。
        portrait: 直播观众画像。
    """

    summary: Optional[GetLiveDataLiveDashboardDataLiveDashboardData2Summary] = Field(
        None, description="直播基础数据"
    )
    source: Optional[GetLiveDataLiveDashboardDataLiveDashboardData2Source] = Field(
        None, description="直播流量渠道"
    )
    portrait: Optional[GetLiveDataLiveDashboardDataLiveDashboardData2Portrait] = Field(
        None, description="直播观众画像"
    )


class GetLiveDataLiveDashboardData(BaseResponse):
    """直播大屏基础数据json的字段.

    Attributes:
        live_dashboard_data2: 直播看板指标数据。协议字段为 LiveDashboardData2。
    """

    live_dashboard_data2: Optional[GetLiveDataLiveDashboardDataLiveDashboardData2] = (
        Field(None, alias="LiveDashboardData2", description="直播看板指标数据")
    )


class GetLiveDataLiveComparisonIndexOnAir(BaseResponse):
    """直播中的对比指标.

    Attributes:
        recommend_effective_new_watch_2_uv_over_impression_uv: 曝光有效CTR（万分比）。
        average_watch_seconds: 人均看播时长。
        comment_uv_over_new_watch_uv: 评论率（万分比）。
        like_uv_over_new_watch_uv: 点赞率（万分比）。
    """

    recommend_effective_new_watch_2_uv_over_impression_uv: Optional[JSONValue] = Field(
        None, description="曝光有效CTR（万分比）"
    )
    average_watch_seconds: Optional[JSONValue] = Field(None, description="人均看播时长")
    comment_uv_over_new_watch_uv: Optional[JSONValue] = Field(
        None, description="评论率（万分比）"
    )
    like_uv_over_new_watch_uv: Optional[JSONValue] = Field(
        None, description="点赞率（万分比）"
    )


class GetLiveDataLiveComparisonIndexEnded(BaseResponse):
    """直播结束后的对比指标.

    Attributes:
        recommend_effective_new_watch_2_uv_over_impression_uv: 曝光有效CTR（万分比）。
        average_watch_seconds: 人均看播时长。
        comment_uv_over_new_watch_uv: 评论率（万分比）。
        like_uv_over_new_watch_uv: 点赞率（万分比）。
    """

    recommend_effective_new_watch_2_uv_over_impression_uv: Optional[JSONValue] = Field(
        None, description="曝光有效CTR（万分比）"
    )
    average_watch_seconds: Optional[JSONValue] = Field(None, description="人均看播时长")
    comment_uv_over_new_watch_uv: Optional[JSONValue] = Field(
        None, description="评论率（万分比）"
    )
    like_uv_over_new_watch_uv: Optional[JSONValue] = Field(
        None, description="点赞率（万分比）"
    )


class GetLiveDataLiveComparisonIndex(BaseResponse):
    """内容力数据json的字段.

    Attributes:
        is_living: 是否正在直播。
        on_air: 是否正在直播。
        ended: 是否已结束。
    """

    is_living: Optional[bool] = Field(None, description="是否正在直播")
    on_air: Optional[GetLiveDataLiveComparisonIndexOnAir] = Field(
        None, description="是否正在直播"
    )
    ended: Optional[GetLiveDataLiveComparisonIndexEnded] = Field(
        None, description="是否已结束"
    )


class GetLiveDataLiveEcDataSummary(BaseResponse):
    """电商数据概要数据json的字段.

    Attributes:
        total_gmv: 成交金额（单位：分）。
        total_pay_pv: 成交次数。
        total_pay_uv: 成交人数。
        total_create_pv: 订单创建次数。
        total_create_uv: 订单创建人数。
        refund_amount: 退款金额（单位：分）。
    """

    total_gmv: Optional[int] = Field(None, description="成交金额（单位：分）")
    total_pay_pv: Optional[int] = Field(None, description="成交次数")
    total_pay_uv: Optional[int] = Field(None, description="成交人数")
    total_create_pv: Optional[int] = Field(None, description="订单创建次数")
    total_create_uv: Optional[int] = Field(None, description="订单创建人数")
    refund_amount: Optional[int] = Field(None, description="退款金额（单位：分）")


class GetLiveDataLiveEcConversionMetric(BaseResponse):
    """直播电商转化指标.

    Attributes:
        recent_10_min_conversion: 近10分钟转化率数据。
        whole_live_conversion: 整场直播转化率数据。
    """

    recent_10_min_conversion: Optional[JSONValue] = Field(
        None, description="近10分钟转化率数据"
    )
    whole_live_conversion: Optional[JSONValue] = Field(
        None, description="整场直播转化率数据"
    )


class GetLiveDataLiveEcProfile(BaseResponse):
    """电商画像数据json的字段.

    Attributes:
        profiles: 包含不同用户群体的统计数据。
        totals: 总体数据统计信息。
    """

    profiles: Optional[list[JSONValue]] = Field(
        None, description="包含不同用户群体的统计数据"
    )
    totals: Optional[list[JSONValue]] = Field(None, description="总体数据统计信息")


class GetLiveDataLiveDistributionChannelLiveDistChannelSourceBySceneStatsDistFlowTypeStatsJSubChannelSourceStats(
    BaseResponse
):
    """流量来源子渠道指标数据统计值的字段.

    Attributes:
        level: 渠道层级。
        source_channel_id: 来源渠道ID。
        metric_value: 在该渠道下的统计值。
        gmv: GMV总值（单位：分）。
        uv: UV总值。
        gmv_per_uv: 千次看播成交（单位：分）。
        gmv_ratio: gmv占比。
        uv_ratio: uv占比。
        metric_value_ratio: 在该渠道下的统计值比率。
        source_channel_name: 渠道名称。
        pv: 访问次数。
        pv_ratio: pv在该渠道下的统计值比率。
    """

    level: Optional[JSONNumber] = Field(None, description="渠道层级")
    source_channel_id: Optional[int] = Field(None, description="来源渠道ID")
    metric_value: Optional[JSONNumber] = Field(None, description="在该渠道下的统计值")
    gmv: Optional[int] = Field(None, description="GMV总值（单位：分）")
    uv: Optional[JSONNumber] = Field(None, description="UV总值")
    gmv_per_uv: Optional[int] = Field(None, description="千次看播成交（单位：分）")
    gmv_ratio: Optional[JSONNumber] = Field(None, description="gmv占比")
    uv_ratio: Optional[JSONNumber] = Field(None, description="uv占比")
    metric_value_ratio: Optional[JSONNumber] = Field(
        None, description="在该渠道下的统计值比率"
    )
    source_channel_name: Optional[str] = Field(None, description="渠道名称")
    pv: Optional[JSONNumber] = Field(None, ge=0, description="访问次数")
    pv_ratio: Optional[JSONNumber] = Field(None, description="pv在该渠道下的统计值比率")


class GetLiveDataLiveDistributionChannelLiveDistChannelSourceBySceneStatsDistFlowTypeStatsJ(
    BaseResponse
):
    """一级类目渠道来源指标划分的字段.

    Attributes:
        level: 渠道层级。
        source_channel_id: 来源渠道ID。
        sub_channel_source_stats: 流量来源子渠道指标数据统计值，指标渠道来源统计分析统计数据（二级）。
        gmv: GMV总值（单位：分）。
        uv: UV总值。
        gmv_per_uv: 千次看播成交（单位：分）(GPV)。
        gmv_ratio: gmv占比。
        uv_ratio: uv占比。
        source_channel_name: 渠道名称。
        pv_ratio: 当前层级pv占总pv的比例。
    """

    level: Optional[JSONNumber] = Field(None, description="渠道层级")
    source_channel_id: Optional[int] = Field(None, description="来源渠道ID")
    sub_channel_source_stats: Optional[
        GetLiveDataLiveDistributionChannelLiveDistChannelSourceBySceneStatsDistFlowTypeStatsJSubChannelSourceStats
    ] = Field(
        None,
        description="流量来源子渠道指标数据统计值，指标渠道来源统计分析统计数据（二级）",
    )
    gmv: Optional[int] = Field(None, description="GMV总值（单位：分）")
    uv: Optional[JSONNumber] = Field(None, description="UV总值")
    gmv_per_uv: Optional[int] = Field(None, description="千次看播成交（单位：分）(GPV)")
    gmv_ratio: Optional[JSONNumber] = Field(None, description="gmv占比")
    uv_ratio: Optional[JSONNumber] = Field(None, description="uv占比")
    source_channel_name: Optional[str] = Field(None, description="渠道名称")
    pv_ratio: Optional[JSONNumber] = Field(None, description="当前层级pv占总pv的比例")


class GetLiveDataLiveDistributionChannelLiveDistChannelSourceBySceneStatsDistFlowTypeStats(
    BaseResponse
):
    """不同流量类型的渠道分布.

    Attributes:
        live_dst_channel_type: 渠道流量类型。
        j: 一级类目渠道来源指标划分。
        gmv: GMV总值（单位：分）。
        uv: UV总值。
        gmv_per_uv: 千次看播成交（单位：分）(GPV)。
        pv: PV总值。
        pv_ratio: 当前层级pv占总pv的比例。
        uv_ratio: uv占比。
    """

    live_dst_channel_type: Optional[JSONValue] = Field(None, description="渠道流量类型")
    j: Optional[
        GetLiveDataLiveDistributionChannelLiveDistChannelSourceBySceneStatsDistFlowTypeStatsJ
    ] = Field(None, description="一级类目渠道来源指标划分")
    gmv: Optional[int] = Field(None, description="GMV总值（单位：分）")
    uv: Optional[JSONNumber] = Field(None, description="UV总值")
    gmv_per_uv: Optional[int] = Field(None, description="千次看播成交（单位：分）(GPV)")
    pv: Optional[JSONNumber] = Field(None, description="PV总值")
    pv_ratio: Optional[JSONNumber] = Field(None, description="当前层级pv占总pv的比例")
    uv_ratio: Optional[JSONNumber] = Field(None, description="uv占比")


class GetLiveDataLiveDistributionChannelLiveDistChannelSourceBySceneStats(BaseResponse):
    """按场景划分的渠道分析统计值的字段.

    Attributes:
        scene_type: 场景类型。
        dist_flow_type_stats: 该场景下的渠道分析统计值。
        metric_value_total: 指标值总数。
        gmv: GMV总值（单位：分）。
        uv: UV总值。
        gmv_per_uv: 千次看播成交（单位：分）。
        metric_value: 指标值。
        metric_value_ratio: 在该渠道下的统计值比率。
        pv: 访问次数。
    """

    scene_type: Optional[JSONValue] = Field(None, description="场景类型")
    dist_flow_type_stats: Optional[
        GetLiveDataLiveDistributionChannelLiveDistChannelSourceBySceneStatsDistFlowTypeStats
    ] = Field(None, description="该场景下的渠道分析统计值")
    metric_value_total: Optional[int] = Field(None, description="指标值总数")
    gmv: Optional[int] = Field(None, description="GMV总值（单位：分）")
    uv: Optional[JSONNumber] = Field(None, description="UV总值")
    gmv_per_uv: Optional[int] = Field(None, description="千次看播成交（单位：分）")
    metric_value: Optional[JSONNumber] = Field(None, description="指标值")
    metric_value_ratio: Optional[JSONNumber] = Field(
        None, description="在该渠道下的统计值比率"
    )
    pv: Optional[JSONNumber] = Field(None, ge=0, description="访问次数")


class GetLiveDataLiveDistributionChannelLiveDistChannelSourceStats(BaseResponse):
    """按照流量类型的字段.

    Attributes:
        live_dst_channel_type: 渠道流量类型。
        j: 一级类目渠道来源指标划分。
        gmv: GMV总值（单位：分）。
        uv: UV总值。
        gmv_per_uv: 千次看播成交（单位：分）(GPV)。
        pv: PV总值。
        pv_ratio: 当前层级pv占总pv的比例。
        uv_ratio: uv占比。
    """

    live_dst_channel_type: Optional[JSONValue] = Field(None, description="渠道流量类型")
    j: Optional[
        GetLiveDataLiveDistributionChannelLiveDistChannelSourceBySceneStatsDistFlowTypeStatsJ
    ] = Field(None, description="一级类目渠道来源指标划分")
    gmv: Optional[int] = Field(None, description="GMV总值（单位：分）")
    uv: Optional[JSONNumber] = Field(None, description="UV总值")
    gmv_per_uv: Optional[int] = Field(None, description="千次看播成交（单位：分）(GPV)")
    pv: Optional[JSONNumber] = Field(None, description="PV总值")
    pv_ratio: Optional[JSONNumber] = Field(None, description="当前层级pv占总pv的比例")
    uv_ratio: Optional[JSONNumber] = Field(None, description="uv占比")


class GetLiveDataLiveDistributionChannel(BaseResponse):
    """直播分发渠道统计.

    Attributes:
        live_dist_channel_source_by_scene_stats: 按场景划分的渠道分析统计值。
        live_dist_channel_source_stats: 按照流量类型、渠道层级划分的渠道分析统计数据。
    """

    live_dist_channel_source_by_scene_stats: Optional[
        GetLiveDataLiveDistributionChannelLiveDistChannelSourceBySceneStats
    ] = Field(None, description="按场景划分的渠道分析统计值")
    live_dist_channel_source_stats: Optional[
        GetLiveDataLiveDistributionChannelLiveDistChannelSourceStats
    ] = Field(None, description="按照流量类型、渠道层级划分的渠道分析统计数据")


class GetLiveDataSingleLiveEcSpuDataPageV2SpuDataListBaseData(BaseResponse):
    """基础数据.

    Attributes:
        src_spu_id: 商品id。
        src: 店铺名称。
        spu_name: 商品名称。
    """

    src_spu_id: Optional[str] = Field(None, description="商品id")
    src: Optional[JSONNumber] = Field(None, description="店铺名称")
    spu_name: Optional[str] = Field(None, description="商品名称")


class GetLiveDataSingleLiveEcSpuDataPageV2SpuDataList(BaseResponse):
    """商品明细数据.

    Attributes:
        exp_uv: 商品曝光人数。
        clk_uv: 商品点击人数。
        share_uv: 商品分享人数。
        clk_pv: 商品点击次数。
        exp_clk_ratio: 商品曝光点击率。
        clk_pay_ratio: 商品点击成交率。
        gmv: 商品成交金额（单位：分）。
        pay_pv: 商品成交订单数。
        refund_amount: 商品退款金额（单位：分）。
        refund_pv: 商品退款订单数。
        base_data: 基础数据。
    """

    exp_uv: Optional[JSONNumber] = Field(None, description="商品曝光人数")
    clk_uv: Optional[JSONNumber] = Field(None, description="商品点击人数")
    share_uv: Optional[JSONNumber] = Field(None, description="商品分享人数")
    clk_pv: Optional[int] = Field(None, description="商品点击次数")
    exp_clk_ratio: Optional[JSONNumber] = Field(None, description="商品曝光点击率")
    clk_pay_ratio: Optional[JSONNumber] = Field(None, description="商品点击成交率")
    gmv: Optional[int] = Field(None, description="商品成交金额（单位：分）")
    pay_pv: Optional[JSONNumber] = Field(None, description="商品成交订单数")
    refund_amount: Optional[int] = Field(None, description="商品退款金额（单位：分）")
    refund_pv: Optional[JSONNumber] = Field(None, description="商品退款订单数")
    base_data: Optional[GetLiveDataSingleLiveEcSpuDataPageV2SpuDataListBaseData] = (
        Field(None, description="基础数据")
    )


class GetLiveDataSingleLiveEcSpuDataPageV2(BaseResponse):
    """单场直播的商品统计分页.

    Attributes:
        spu_data_list: 商品明细数据。
        total_cnt: spu_data_list 的总长度。
    """

    spu_data_list: Optional[GetLiveDataSingleLiveEcSpuDataPageV2SpuDataList] = Field(
        None, description="商品明细数据"
    )
    total_cnt: Optional[int] = Field(None, description="spu_data_list 的总长度")


class GetLiveDataResponse(BaseResponse):
    """获取直播大屏数据的响应数据.

    Attributes:
        trace_id: 追踪ID，报bug带。
        live_dashboard_data: 直播大屏基础数据json，对应实体 LiveDashboardData。
        live_comparison_index: 内容力数据json，对应实体 LiveComparisonIndex。
        live_ec_data_summary: 电商数据概要数据json，对应实体 LiveEcDataSummary。
        live_ec_conversion_metric: 电商转化力数据json，对应实体 LiveEcConversionMetric。
        live_ec_profile: 电商画像数据json，对应实体 LiveEcProfile。
        live_distribution_channel: 电商渠道分布json，对应实体 LiveDistributionChannel。
        single_live_ec_spu_data_page_v2: 电商商品数据json，对应实体 SingleLiveEcSpuDataPageV2。
    """

    trace_id: Optional[str] = Field(None, description="追踪ID，报bug带")
    live_dashboard_data: Optional[GetLiveDataLiveDashboardData] = Field(
        None, description="直播大屏基础数据json，对应实体 LiveDashboardData"
    )
    live_comparison_index: Optional[GetLiveDataLiveComparisonIndex] = Field(
        None, description="内容力数据json，对应实体 LiveComparisonIndex"
    )
    live_ec_data_summary: Optional[GetLiveDataLiveEcDataSummary] = Field(
        None, description="电商数据概要数据json，对应实体 LiveEcDataSummary"
    )
    live_ec_conversion_metric: Optional[GetLiveDataLiveEcConversionMetric] = Field(
        None, description="电商转化力数据json，对应实体 LiveEcConversionMetric"
    )
    live_ec_profile: Optional[GetLiveDataLiveEcProfile] = Field(
        None, description="电商画像数据json，对应实体 LiveEcProfile"
    )
    live_distribution_channel: Optional[GetLiveDataLiveDistributionChannel] = Field(
        None, description="电商渠道分布json，对应实体 LiveDistributionChannel"
    )
    single_live_ec_spu_data_page_v2: Optional[GetLiveDataSingleLiveEcSpuDataPageV2] = (
        Field(None, description="电商商品数据json，对应实体 SingleLiveEcSpuDataPageV2")
    )


class GetLiveListRequest(BaseRequest):
    """获取直播大屏直播列表的请求参数.

    Attributes:
        ds: 直播日期，按 YYYYMMDD 传入，例如 20240612。
    """

    ds: int = Field(description="直播日期，按 YYYYMMDD 传入，例如 20240612。")


class GetLiveDataRequest(BaseRequest):
    """获取直播大屏数据的请求参数.

    Attributes:
        export_id: 直播唯一ID。
    """

    export_id: str = Field(description="直播唯一ID。")
