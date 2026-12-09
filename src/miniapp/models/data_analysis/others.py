from typing import Annotated, List, Optional

from pydantic import Field, model_validator

from ....core.models import (
    BaseRequest,
    BaseResponse,
    CompactDateString,
    JSONNumber,
    RequestFields,
    RequestObject,
    check_timestamp_span,
    date_span,
)
from ....core.models import StatusResponse as StatusResponse


class TimeFields(RequestFields, total=False):
    begin_timestamp: Optional[JSONNumber]
    end_timestamp: Optional[JSONNumber]


class ParamsFields(RequestFields, total=False):
    field: Optional[str]
    value: Optional[str]


class GetDailySummaryList(BaseResponse):
    ref_date: Optional[str] = Field(None, description="日期，格式为 yyyymmdd")
    visit_total: Optional[int] = Field(None, description="累计用户数")
    share_pv: Optional[int] = Field(None, description="转发次数")
    share_uv: Optional[JSONNumber] = Field(None, description="转发人数")


class GetDailySummaryResponse(BaseResponse):
    list: Optional[List[GetDailySummaryList]] = Field(None, description="数据列表")


class GetPerformanceDataDataBodyTablesLinesFields(BaseResponse):
    ref_date: Optional[str] = Field(None, alias="refdate", description="日期")
    value: Optional[str] = Field(None, description="性能数据值")


class GetPerformanceDataDataBodyTablesLines(BaseResponse):
    fields: Optional[list[GetPerformanceDataDataBodyTablesLinesFields]] = Field(
        None, description="单天的性能数据"
    )


class GetPerformanceDataDataBodyTables(BaseResponse):
    id: Optional[str] = Field(None, description="性能数据指标id")
    lines: Optional[list[GetPerformanceDataDataBodyTablesLines]] = Field(
        None, description="按时间排列的性能数据"
    )
    zh: Optional[str] = Field(None, description="性能数据指标中文名")


class GetPerformanceDataDataBody(BaseResponse):
    tables: Optional[list[GetPerformanceDataDataBodyTables]] = Field(
        None, description="返回的数据数组"
    )
    count: Optional[int] = Field(None, description="数组大小")


class GetPerformanceDataData(BaseResponse):
    body: Optional[GetPerformanceDataDataBody] = Field(
        None, description="返回的性能数据"
    )


class GetPerformanceDataResponse(BaseResponse):
    data: Optional[GetPerformanceDataData] = Field(None, description="返回的性能数据")


class GetUserPortraitVisitUvNewProvince(BaseResponse):
    id: Optional[int] = Field(None, description="属性值id")
    name: Optional[str] = Field(None, description="属性值名称，与id对应")
    value: Optional[JSONNumber] = Field(None, description="该场景访问uv")


class GetUserPortraitVisitUvNewCity(BaseResponse):
    id: Optional[int] = Field(None, description="属性值id")
    name: Optional[str] = Field(None, description="属性值名称，与id对应")
    value: Optional[JSONNumber] = Field(None, description="该场景访问uv")


class GetUserPortraitVisitUvNewGenders(BaseResponse):
    id: Optional[int] = Field(None, description="属性值id")
    name: Optional[str] = Field(None, description="属性值名称，与id对应")
    value: Optional[JSONNumber] = Field(None, description="该场景访问uv")


class GetUserPortraitVisitUvNewPlatforms(BaseResponse):
    id: Optional[int] = Field(None, description="属性值id")
    name: Optional[str] = Field(None, description="属性值名称，与id对应")
    value: Optional[JSONNumber] = Field(None, description="该场景访问uv")


class GetUserPortraitVisitUvNewDevices(BaseResponse):
    id: Optional[int] = Field(None, description="属性值id")
    name: Optional[str] = Field(None, description="属性值名称，与id对应")
    value: Optional[JSONNumber] = Field(None, description="该场景访问uv")


class GetUserPortraitVisitUvNewAges(BaseResponse):
    id: Optional[int] = Field(None, description="属性值id")
    name: Optional[str] = Field(None, description="属性值名称，与id对应")
    value: Optional[JSONNumber] = Field(None, description="该场景访问uv")


class GetUserPortraitVisitUvNew(BaseResponse):
    province: Optional[list[GetUserPortraitVisitUvNewProvince]] = Field(
        None, description="省份，如北京、广东等"
    )
    city: Optional[list[GetUserPortraitVisitUvNewCity]] = Field(
        None, description="城市，如北京、广州等"
    )
    genders: Optional[list[GetUserPortraitVisitUvNewGenders]] = Field(
        None, description="性别，包括男、女、未知"
    )
    platforms: Optional[list[GetUserPortraitVisitUvNewPlatforms]] = Field(
        None, description="平台类型，包括 Android、iOS 等"
    )
    devices: Optional[list[GetUserPortraitVisitUvNewDevices]] = Field(
        None, description="终端类型，包括 iPhone，android，其他"
    )
    ages: Optional[list[GetUserPortraitVisitUvNewAges]] = Field(
        None, description="年龄，包括17岁以下、18-24岁等区间"
    )


class GetUserPortraitVisitUv(BaseResponse):
    province: Optional[list[GetUserPortraitVisitUvNewProvince]] = Field(
        None, description="省份，如北京、广东等"
    )
    city: Optional[list[GetUserPortraitVisitUvNewCity]] = Field(
        None, description="城市，如北京、广州等"
    )
    genders: Optional[list[GetUserPortraitVisitUvNewGenders]] = Field(
        None, description="性别，包括男、女、未知"
    )
    platforms: Optional[list[GetUserPortraitVisitUvNewPlatforms]] = Field(
        None, description="平台类型，包括 Android、iOS 等"
    )
    devices: Optional[list[GetUserPortraitVisitUvNewDevices]] = Field(
        None, description="终端类型，包括 iPhone，android，其他"
    )
    ages: Optional[list[GetUserPortraitVisitUvNewAges]] = Field(
        None, description="年龄，包括17岁以下、18-24岁等区间"
    )


class GetUserPortraitResponse(BaseResponse):
    ref_date: Optional[str] = Field(
        None, description='时间范围，如："20170611-20170617"'
    )
    visit_uv_new: Optional[GetUserPortraitVisitUvNew] = Field(
        None, description="新用户画像"
    )
    visit_uv: Optional[GetUserPortraitVisitUv] = Field(None, description="活跃用户画像")


class GetVisitDistributionListItemList(BaseResponse):
    key: Optional[JSONNumber] = Field(
        None, description="场景 id，定义在各个 index 下不同，具体参见下方表格"
    )
    value: Optional[JSONNumber] = Field(None, description="该场景 id 访问 pv")


class GetVisitDistributionList(BaseResponse):
    index: Optional[str] = Field(None, description="分布类型")
    item_list: Optional[list[GetVisitDistributionListItemList]] = Field(
        None, description="分布数据列表"
    )


class GetVisitDistributionResponse(BaseResponse):
    ref_date: Optional[str] = Field(None, description="日期，格式为 yyyymmdd")
    list: Optional[List[GetVisitDistributionList]] = Field(None, description="数据列表")


class GetVisitPageList(BaseResponse):
    page_path: Optional[str] = Field(None, description="页面路径")
    page_visit_pv: Optional[int] = Field(None, ge=0, description="访问次数")
    page_visit_uv: Optional[int] = Field(None, description="访问人数")
    page_stay_time_pv: Optional[JSONNumber] = Field(
        None, alias="page_staytime_pv", description="次均停留时长"
    )
    entry_page_pv: Optional[int] = Field(
        None, alias="entrypage_pv", description="进入页次数"
    )
    exit_page_pv: Optional[int] = Field(
        None, alias="exitpage_pv", description="退出页次数"
    )
    page_share_pv: Optional[int] = Field(None, description="转发次数")
    page_share_uv: Optional[int] = Field(None, description="转发人数")


class GetVisitPageResponse(BaseResponse):
    ref_date: Optional[str] = Field(None, description="日期，格式为 yyyymmdd")
    list: Optional[List[GetVisitPageList]] = Field(None, description="数据列表")


class GetDailySummaryRequest(BaseRequest):
    begin_date: CompactDateString = Field(description="开始日期。")
    end_date: Annotated[CompactDateString, date_span((0,))] = Field(
        description="结束日期，限定查询1天数据，允许设置的最大值为昨日。"
    )


class GetPerformanceDataRequest(BaseRequest):
    module: int = Field(description="查询数据的类型。")
    time: RequestObject[TimeFields] = Field(
        description="开始和结束日期的时间戳，时间跨度不能超过30天。"
    )
    params: List[RequestObject[ParamsFields]] = Field(
        description="查询条件，比如机型，网络类型等等。"
    )

    @model_validator(mode="after")
    def check_time(self):
        start = self.time.get("begin_timestamp")
        end = self.time.get("end_timestamp")
        if start is not None and end is not None:
            check_timestamp_span(start, end, 30 * 24 * 3600)
        return self


class GetUserPortraitRequest(BaseRequest):
    begin_date: CompactDateString = Field(description="开始日期。")
    end_date: Annotated[CompactDateString, date_span((0, 6, 29))] = Field(
        description="结束日期，开始日期与结束日期相差的天数限定为0/6/29，分别表示查询最近1/7/30天数据，允许设置的最大值为昨日。"
    )


class GetVisitDistributionRequest(BaseRequest):
    begin_date: CompactDateString = Field(description="开始日期。")
    end_date: Annotated[CompactDateString, date_span((0,))] = Field(
        description="结束日期，限定查询 1 天数据，允许设置的最大值为昨日。"
    )


class GetVisitPageRequest(BaseRequest):
    begin_date: CompactDateString = Field(description="开始日期。")
    end_date: Annotated[CompactDateString, date_span((0,))] = Field(
        description="结束日期，限定查询1天数据，允许设置的最大值为昨日。"
    )
