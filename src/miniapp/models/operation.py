from typing import List, Literal, Optional, Union

from pydantic import Field

from wechat_sdk.core.models import (
    BaseRequest,
    BaseResponse,
    CompactDateString,
    JSONNumber,
    JSONValue,
)
from wechat_sdk.core.models import StatusResponse as StatusResponse


class GetFeedbackParams(BaseRequest):
    type: Optional[int] = Field(
        None, description="反馈类型，默认拉取全部类型，详细定义见下面"
    )
    page: int = Field(ge=1, description="分页的页数，从1开始")
    num: int = Field(ge=0, description="分页拉取的数据数量")


class GetFeedbackMediaParams(BaseRequest):
    record_id: int = Field(
        description="用户反馈信息的 record_id, 可通过 getFeedback 获取"
    )
    media_id: str = Field(min_length=1, description="图片的 mediaId")


class RealTimeLogSearchParams(BaseRequest):
    date: CompactDateString = Field(description="YYYYMMDD格式的日期，仅支持最近7天")
    begintime: int = Field(ge=0, description="开始时间，必须是 date 指定日期的时间")
    endtime: int = Field(ge=0, description="结束时间，必须是 date 指定日期的时间")
    start: Optional[int] = Field(
        0, ge=0, description="开始返回的数据下标，用作分页，默认为0"
    )
    limit: Optional[int] = Field(
        20, ge=0, description="返回的数据条数，用作分页，默认为20"
    )
    traceId: Optional[str] = Field(
        None,
        description="小程序启动的唯一ID，按 TraceId 查询会展示该次小程序启动过程的所有页面的日志",
    )
    url: Optional[str] = Field(
        None, description="小程序页面路径，例如pages/index/index"
    )
    id: Optional[str] = Field(None, description="用户微信号或者OpenId")
    filterMsg: Optional[str] = Field(
        None, description="开发者通过setFileterMsg/addFilterMsg指定的 filterMsg 字段"
    )
    level: Optional[Literal[2, 4, 8]] = Field(
        None, description="最低日志等级，2 表示 Info，4 表示 Warn，8 表示 Error"
    )


class GetDomainInfoResponse(BaseResponse):
    requestdomain: Optional[list[str]] = Field(None, description="request合法域名列表")
    wsrequestdomain: Optional[list[str]] = Field(None, description="socket合法域名列表")
    uploaddomain: Optional[list[JSONValue]] = Field(
        None, description="uploadFile合法域名列表"
    )
    downloaddomain: Optional[list[str]] = Field(
        None, description="downloadFile合法域名列表"
    )
    udpdomain: Optional[list[str]] = Field(None, description="udp合法域名列表")
    bizdomain: Optional[list[JSONValue]] = Field(None, description="业务域名列表")


class GetFeedbackList(BaseResponse):
    record_id: Optional[int] = Field(None, description="反馈记录编号")
    create_time: Optional[int] = Field(None, description="创建时间")
    content: Optional[str] = Field(None, description="用户反馈内容")
    phone: Optional[Union[str, int]] = Field(None, description="联系方式：手机或邮箱")
    openid: Optional[str] = Field(None, description="用户在当前应用的 OpenID")
    nickname: Optional[str] = Field(None, description="反馈用户昵称")
    head_url: Optional[str] = Field(None, description="反馈用户头像")
    type: Optional[int] = Field(None, description="业务类型")
    mediaIds: Optional[list[JSONValue]] = Field(None, description="图片实体id")
    systemInfo: Optional[str] = Field(None, description="系统信息")


class GetFeedbackResponse(BaseResponse):
    list: Optional[List[GetFeedbackList]] = Field(None, description="反馈列表")
    total_num: Optional[int] = Field(None, ge=0, description="总条数")


class GetGrayReleasePlanGrayReleasePlan(BaseResponse):
    status: Optional[int] = Field(
        None, description="0:初始状态 1:执行中 2:暂停中 3:执行完毕 4:被删除"
    )
    create_timestamp: Optional[int] = Field(
        None, description="分阶段发布计划的创建时间"
    )
    gray_percentage: Optional[JSONNumber] = Field(None, description="当前的灰度比例")
    support_debuger_first: Optional[bool] = Field(
        None, description="true表示支持按项目成员灰度"
    )
    support_experiencer_first: Optional[bool] = Field(
        None, description="true表示支持按体验成员灰度"
    )


class GetGrayReleasePlanResponse(BaseResponse):
    gray_release_plan: Optional[GetGrayReleasePlanGrayReleasePlan] = Field(
        None, description="分阶段发布计划详情"
    )


class GetJsErrDetailData(BaseResponse):
    Count: Optional[str] = Field(None, description="数量")
    sdkVersion: Optional[str] = Field(None, description="基础库版本")
    ClientVersion: Optional[str] = Field(None, description="客户端版本")
    errorStackMd5: Optional[str] = Field(None, description="错误堆栈的 MD5 摘要")
    TimeStamp: Optional[str] = Field(None, description="时间戳")
    appVersion: Optional[str] = Field(None, description="应用版本")
    errorMsgMd5: Optional[str] = Field(None, description="错误消息的 MD5 摘要")
    errorMsg: Optional[str] = Field(None, description="错误消息")
    errorStack: Optional[str] = Field(None, description="错误堆栈")
    Ds: Optional[str] = Field(None, description="日期")
    OsName: Optional[str] = Field(None, description="操作系统名称")
    openId: Optional[str] = Field(None, description="用户的 OpenID")
    pluginversion: Optional[str] = Field(None, description="插件版本")
    appId: Optional[str] = Field(None, description="应用的 AppID")
    DeviceModel: Optional[str] = Field(None, description="设备型号")
    source: Optional[str] = Field(None, description="错误来源")
    route: Optional[str] = Field(None, description="发生错误的页面路径")
    nickname: Optional[str] = Field(None, description="昵称")


class GetJsErrDetailResponse(BaseResponse):
    data: Optional[list[GetJsErrDetailData]] = Field(None, description="错误列表")
    totalCount: Optional[JSONNumber] = Field(None, ge=0, description="总条数")
    success: Optional[bool] = Field(None, description="是否成功")
    openid: Optional[str] = Field(None, description="用户在当前应用的 OpenID")


class GetJsErrListData(BaseResponse):
    errorMsgMd5: Optional[str] = Field(None, description="错误消息的 MD5 摘要")
    errorMsg: Optional[str] = Field(None, description="错误消息")
    uv: Optional[JSONNumber] = Field(None, ge=0, description="独立访问用户数")
    pv: Optional[JSONNumber] = Field(None, ge=0, description="访问次数")
    errorStackMd5: Optional[str] = Field(None, description="错误堆栈的 MD5 摘要")
    errorStack: Optional[str] = Field(None, description="错误堆栈")
    pvPercent: Optional[str] = Field(None, description="访问次数占比")
    uvPercent: Optional[str] = Field(None, description="访问用户数占比")


class GetJsErrListResponse(BaseResponse):
    data: Optional[list[GetJsErrListData]] = Field(None, description="错误列表")
    totalCount: Optional[JSONNumber] = Field(None, ge=0, description="总条数")
    success: Optional[bool] = Field(None, description="是否成功")
    openid: Optional[str] = Field(None, description="用户在当前应用的 OpenID")


class GetPerformanceResponse(BaseResponse):
    default_time_data: Optional[str] = Field(
        None, description="错误查询数据(json字符串，结构如下所述的 strbody)"
    )
    compare_time_data: Optional[str] = Field(None, description="比较数据")


class GetSceneListScene(BaseResponse):
    name: Optional[str] = Field(None, description="来源中文名")
    value: Optional[Union[str, int]] = Field(None, description="配置值")


class GetSceneListResponse(BaseResponse):
    scene: Optional[list[GetSceneListScene]] = Field(None, description="访问来源")


class GetVersionListCvList(BaseResponse):
    type: Optional[int] = Field(
        None, description="查询类型 1 代表客户端，2 代表服务直达"
    )
    client_version_list: Optional[list[JSONValue]] = Field(None, description="版本列表")


class GetVersionListResponse(BaseResponse):
    cvlist: Optional[list[GetVersionListCvList]] = Field(None, description="版本列表")


class RealTimeLogSearchDataListMsg(BaseResponse):
    time: Optional[int] = Field(None, description="log.info调用的时间")
    msg: Optional[list[str]] = Field(
        None, description="log.info调用的内容，每个参数分别是数组的一项"
    )
    level: Optional[JSONNumber] = Field(None, description="log.info调用的日志等级")


class RealTimeLogSearchDataList(BaseResponse):
    level: Optional[JSONNumber] = Field(
        None, description="日志等级，是 msg 数组里面的所有 level 字段的或操作得到的结果"
    )
    libraryVersion: Optional[str] = Field(None, description="基础库版本")
    clientVersion: Optional[str] = Field(None, description="客户端版本")
    id: Optional[str] = Field(None, description="微信用户OpenID")
    timestamp: Optional[int] = Field(None, description="打日志的 Unix 时间戳")
    platform: Optional[JSONNumber] = Field(None, description="1 安卓 2 IOS")
    url: Optional[str] = Field(None, description="小程序页面链接")
    msg: Optional[list[RealTimeLogSearchDataListMsg]] = Field(
        None, description="日志内容数组，log.info等的内容存在这里"
    )
    traceid: Optional[str] = Field(
        None,
        description="小程序启动的唯一ID，按 TraceId 查询会展示该次小程序启动过程的所有页面的日志",
    )
    filterMsg: Optional[str] = Field(None, description="日志过滤消息")


class RealTimeLogSearchData(BaseResponse):
    list: Optional[List[RealTimeLogSearchDataList]] = Field(
        None, description="返回的日志数据列表"
    )
    total: Optional[int] = Field(None, description="日志条数总量")


class RealTimeLogSearchResponse(BaseResponse):
    data: Optional[RealTimeLogSearchData] = Field(
        None, description="返回的日志数据和日志条数总量"
    )


class GetDomainInfoRequest(BaseRequest):
    action: Optional[str] = Field(
        None,
        description="查询配置域名的类型, 可选值如下： 1. getbizdomain 返回业务域名 2. getserverdomain 返回服务器域名 3. 不指明返回全部。",
    )


class GetJsErrDetailRequest(BaseRequest):
    startTime: str = Field(description='开始时间， 格式 "xxxx-xx-xx"。')
    endTime: str = Field(description="结束时间，格式 “xxxx-xx-xx”。")
    errorMsgMd5: str = Field(description="错误信息的md5。")
    errorStackMd5: str = Field(description="errorStack的Md5信息。")
    appVersion: str = Field(description='小程序版本 "0"代表全部， 例如：“2.0.18”。')
    sdkVersion: str = Field(description='基础库版本 "0"表示所有版本，例如 "2.14.1"。')
    osName: str = Field(
        description='系统类型 "0"【全部】，"1" 【安卓】，"2" 【IOS】，"3"【其他】。'
    )
    clientVersion: str = Field(
        description='客户端版本 "0"表示所有版本， 例如 "7.0.22"。'
    )
    openid: str = Field(description="发生错误的用户 openId。")
    offset: int = Field(description="分页起始值。")
    limit: int = Field(description="一次拉取最大值。")
    desc: str = Field(description='排序规则 "0" 升序, "1" 降序。')


class GetJsErrListRequest(BaseRequest):
    appVersion: str = Field(description='小程序版本 "0"代表全部， 例如：“2.0.18”。')
    errType: str = Field(
        description='错误类型 "0"【全部】，"1"【业务代码错误】，"2"【插件错误】，"3"【系统框架错误】。'
    )
    startTime: str = Field(description='开始时间， 格式 "xxxx-xx-xx"。')
    endTime: str = Field(description="结束时间，格式 “xxxx-xx-xx”。")
    keyword: str = Field(description="从错误中搜索关键词，关键词过滤。")
    openid: str = Field(description="发生错误的用户 openId。")
    orderby: str = Field(description='排序字段 "uv", "pv" 二选一。')
    desc: str = Field(description='排序规则 "1" orderby字段降序，"2" orderby字段升序。')
    offset: int = Field(description="分页起始值。")
    limit: int = Field(le=30, description="一次拉取最大值， 最大 30。")


class GetPerformanceRequest(BaseRequest):
    cost_time_type: int = Field(
        description="可选值 1（启动总耗时）， 2（下载耗时），3（初次渲染耗时）。"
    )
    default_start_time: int = Field(description="查询开始时间。")
    default_end_time: int = Field(description="查询结束时间。")
    device: str = Field(
        description='系统平台，可选值 "@_all:"（全部），1（IOS）， 2（android）。'
    )
    is_download_code: str = Field(
        description='是否下载代码包，当 type 为 1 的时候才生效，可选值 "@_all:"（全部），1（是）， 2（否）。'
    )
    scene: str = Field(
        description="访问来源，当 type 为 1 或者 2 的时候才生效，通过 getSceneList 接口获取。"
    )
    networktype: str = Field(
        description='网络环境, 当 type 为 2 的时候才生效，可选值 "@_all:"，wifi, 4g, 3g, 2g。'
    )
