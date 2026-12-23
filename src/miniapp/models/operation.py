"""小程序运维的数据模型."""

from typing import List, Literal, Optional, Union

from pydantic import Field

from ...core.models import (
    BaseRequest,
    BaseResponse,
    CompactDateString,
    JSONNumber,
    JSONValue,
)
from ...core.models import StatusResponse as StatusResponse


class GetFeedbackParams(BaseRequest):
    """获取用户反馈列表的查询参数.

    Attributes:
        type: 反馈类型，默认拉取全部类型，详细定义见下面。
        page: 分页的页数，从1开始。
        num: 分页拉取的数据数量。
    """

    type: Optional[int] = Field(
        None, description="反馈类型，默认拉取全部类型，详细定义见下面"
    )
    page: int = Field(ge=1, description="分页的页数，从1开始")
    num: int = Field(ge=0, description="分页拉取的数据数量")


class GetFeedbackMediaParams(BaseRequest):
    """获取mediaId图片的查询参数.

    Attributes:
        record_id: 用户反馈信息的 record_id, 可通过 getFeedback 获取。
        media_id: 图片的 mediaId。
    """

    record_id: int = Field(
        description="用户反馈信息的 record_id, 可通过 getFeedback 获取"
    )
    media_id: str = Field(min_length=1, description="图片的 mediaId")


class RealTimeLogSearchParams(BaseRequest):
    """查询实时日志的查询参数.

    Attributes:
        date: YYYYMMDD格式的日期，仅支持最近7天。
        begin_time: 开始时间，必须是 date 指定日期的时间。协议字段为 begintime。
        end_time: 结束时间，必须是 date 指定日期的时间。协议字段为 endtime。
        start: 开始返回的数据下标，用作分页，默认为0。
        limit: 返回的数据条数，用作分页，默认为20。
        trace_id: 小程序启动的唯一ID，按 TraceId 查询会展示该次小程序启动过程的所有页面的日志。协议字段为 traceId。
        url: 小程序页面路径，例如pages/index/index。
        id: 用户微信号或者OpenId。
        filter_msg: 开发者通过setFileterMsg/addFilterMsg指定的 filterMsg 字段。
        level: 最低日志等级，2 表示 Info，4 表示 Warn，8 表示 Error。
    """

    date: CompactDateString = Field(description="YYYYMMDD格式的日期，仅支持最近7天")
    begin_time: int = Field(
        alias="begintime", ge=0, description="开始时间，必须是 date 指定日期的时间"
    )
    end_time: int = Field(
        alias="endtime", ge=0, description="结束时间，必须是 date 指定日期的时间"
    )
    start: Optional[int] = Field(
        0, ge=0, description="开始返回的数据下标，用作分页，默认为0"
    )
    limit: Optional[int] = Field(
        20, ge=0, description="返回的数据条数，用作分页，默认为20"
    )
    trace_id: Optional[str] = Field(
        None,
        alias="traceId",
        description="小程序启动的唯一ID，按 TraceId 查询会展示该次小程序启动过程的所有页面的日志",
    )
    url: Optional[str] = Field(
        None, description="小程序页面路径，例如pages/index/index"
    )
    id: Optional[str] = Field(None, description="用户微信号或者OpenId")
    filter_msg: Optional[str] = Field(
        None,
        alias="filterMsg",
        description="开发者通过setFileterMsg/addFilterMsg指定的 filterMsg 字段",
    )
    level: Optional[Literal[2, 4, 8]] = Field(
        None, description="最低日志等级，2 表示 Info，4 表示 Warn，8 表示 Error"
    )


class GetDomainInfoResponse(BaseResponse):
    """查询域名配置的响应数据.

    Attributes:
        request_domain: request合法域名列表。协议字段为 requestdomain。
        ws_request_domain: socket合法域名列表。协议字段为 wsrequestdomain。
        upload_domain: uploadFile合法域名列表。协议字段为 uploaddomain。
        download_domain: downloadFile合法域名列表。协议字段为 downloaddomain。
        udp_domain: udp合法域名列表。协议字段为 udpdomain。
        biz_domain: 业务域名列表。协议字段为 bizdomain。
    """

    request_domain: Optional[list[str]] = Field(
        None, alias="requestdomain", description="request合法域名列表"
    )
    ws_request_domain: Optional[list[str]] = Field(
        None, alias="wsrequestdomain", description="socket合法域名列表"
    )
    upload_domain: Optional[list[JSONValue]] = Field(
        None, alias="uploaddomain", description="uploadFile合法域名列表"
    )
    download_domain: Optional[list[str]] = Field(
        None, alias="downloaddomain", description="downloadFile合法域名列表"
    )
    udp_domain: Optional[list[str]] = Field(
        None, alias="udpdomain", description="udp合法域名列表"
    )
    biz_domain: Optional[list[JSONValue]] = Field(
        None, alias="bizdomain", description="业务域名列表"
    )


class GetFeedbackList(BaseResponse):
    """反馈条目.

    Attributes:
        record_id: 反馈记录编号。
        create_time: 创建时间。
        content: 用户反馈内容。
        phone: 联系方式：手机或邮箱。
        open_id: 用户在当前应用的 OpenID。协议字段为 openid。
        nickname: 反馈用户昵称。
        head_url: 反馈用户头像。
        type: 业务类型。
        media_ids: 图片实体id。协议字段为 mediaIds。
        system_info: 系统信息。协议字段为 systemInfo。
    """

    record_id: Optional[int] = Field(None, description="反馈记录编号")
    create_time: Optional[int] = Field(None, description="创建时间")
    content: Optional[str] = Field(None, description="用户反馈内容")
    phone: Optional[Union[str, int]] = Field(None, description="联系方式：手机或邮箱")
    open_id: Optional[str] = Field(
        None, alias="openid", description="用户在当前应用的 OpenID"
    )
    nickname: Optional[str] = Field(None, description="反馈用户昵称")
    head_url: Optional[str] = Field(None, description="反馈用户头像")
    type: Optional[int] = Field(None, description="业务类型")
    media_ids: Optional[list[JSONValue]] = Field(
        None, alias="mediaIds", description="图片实体id"
    )
    system_info: Optional[str] = Field(None, alias="systemInfo", description="系统信息")


class GetFeedbackResponse(BaseResponse):
    """获取用户反馈列表的响应数据.

    Attributes:
        list: 反馈列表。
        total_num: 总条数。
    """

    list: Optional[List[GetFeedbackList]] = Field(None, description="反馈列表")
    total_num: Optional[int] = Field(None, ge=0, description="总条数")


class GetGrayReleasePlanGrayReleasePlan(BaseResponse):
    """分阶段发布计划详情.

    Attributes:
        status: 0:初始状态 1:执行中 2:暂停中 3:执行完毕 4:被删除。
        create_timestamp: 分阶段发布计划的创建时间。
        gray_percentage: 当前的灰度比例。
        support_debuger_first: true表示支持按项目成员灰度。
        support_experiencer_first: true表示支持按体验成员灰度。
    """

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
    """获取分阶段发布详情的响应数据.

    Attributes:
        gray_release_plan: 分阶段发布计划详情。
    """

    gray_release_plan: Optional[GetGrayReleasePlanGrayReleasePlan] = Field(
        None, description="分阶段发布计划详情"
    )


class GetJsErrDetailData(BaseResponse):
    """错误条目.

    Attributes:
        count: 数量。协议字段为 Count。
        sdk_version: 基础库版本。协议字段为 sdkVersion。
        client_version: 客户端版本。协议字段为 ClientVersion。
        error_stack_md5: 错误堆栈的 MD5 摘要。协议字段为 errorStackMd5。
        time_stamp: 时间戳。协议字段为 TimeStamp。
        app_version: 应用版本。协议字段为 appVersion。
        error_msg_md5: 错误消息的 MD5 摘要。协议字段为 errorMsgMd5。
        error_msg: 错误消息。协议字段为 errorMsg。
        error_stack: 错误堆栈。协议字段为 errorStack。
        ds: 日期。协议字段为 Ds。
        os_name: 操作系统名称。协议字段为 OsName。
        open_id: 用户的 OpenID。协议字段为 openId。
        plugin_version: 插件版本。协议字段为 pluginversion。
        app_id: 应用的 AppID。协议字段为 appId。
        device_model: 设备型号。协议字段为 DeviceModel。
        source: 错误来源。
        route: 发生错误的页面路径。
        nickname: 昵称。
    """

    count: Optional[str] = Field(None, alias="Count", description="数量")
    sdk_version: Optional[str] = Field(
        None, alias="sdkVersion", description="基础库版本"
    )
    client_version: Optional[str] = Field(
        None, alias="ClientVersion", description="客户端版本"
    )
    error_stack_md5: Optional[str] = Field(
        None, alias="errorStackMd5", description="错误堆栈的 MD5 摘要"
    )
    time_stamp: Optional[str] = Field(None, alias="TimeStamp", description="时间戳")
    app_version: Optional[str] = Field(None, alias="appVersion", description="应用版本")
    error_msg_md5: Optional[str] = Field(
        None, alias="errorMsgMd5", description="错误消息的 MD5 摘要"
    )
    error_msg: Optional[str] = Field(None, alias="errorMsg", description="错误消息")
    error_stack: Optional[str] = Field(None, alias="errorStack", description="错误堆栈")
    ds: Optional[str] = Field(None, alias="Ds", description="日期")
    os_name: Optional[str] = Field(None, alias="OsName", description="操作系统名称")
    open_id: Optional[str] = Field(None, alias="openId", description="用户的 OpenID")
    plugin_version: Optional[str] = Field(
        None, alias="pluginversion", description="插件版本"
    )
    app_id: Optional[str] = Field(None, alias="appId", description="应用的 AppID")
    device_model: Optional[str] = Field(
        None, alias="DeviceModel", description="设备型号"
    )
    source: Optional[str] = Field(None, description="错误来源")
    route: Optional[str] = Field(None, description="发生错误的页面路径")
    nickname: Optional[str] = Field(None, description="昵称")


class GetJsErrDetailResponse(BaseResponse):
    """查询js错误详情的响应数据.

    Attributes:
        data: 错误列表。
        total_count: 总条数。协议字段为 totalCount。
        success: 是否成功。
        open_id: 用户在当前应用的 OpenID。协议字段为 openid。
    """

    data: Optional[list[GetJsErrDetailData]] = Field(None, description="错误列表")
    total_count: Optional[JSONNumber] = Field(
        None, alias="totalCount", ge=0, description="总条数"
    )
    success: Optional[bool] = Field(None, description="是否成功")
    open_id: Optional[str] = Field(
        None, alias="openid", description="用户在当前应用的 OpenID"
    )


class GetJsErrListData(BaseResponse):
    """错误条目.

    Attributes:
        error_msg_md5: 错误消息的 MD5 摘要。协议字段为 errorMsgMd5。
        error_msg: 错误消息。协议字段为 errorMsg。
        uv: 独立访问用户数。
        pv: 访问次数。
        error_stack_md5: 错误堆栈的 MD5 摘要。协议字段为 errorStackMd5。
        error_stack: 错误堆栈。协议字段为 errorStack。
        pv_percent: 访问次数占比。协议字段为 pvPercent。
        uv_percent: 访问用户数占比。协议字段为 uvPercent。
    """

    error_msg_md5: Optional[str] = Field(
        None, alias="errorMsgMd5", description="错误消息的 MD5 摘要"
    )
    error_msg: Optional[str] = Field(None, alias="errorMsg", description="错误消息")
    uv: Optional[JSONNumber] = Field(None, ge=0, description="独立访问用户数")
    pv: Optional[JSONNumber] = Field(None, ge=0, description="访问次数")
    error_stack_md5: Optional[str] = Field(
        None, alias="errorStackMd5", description="错误堆栈的 MD5 摘要"
    )
    error_stack: Optional[str] = Field(None, alias="errorStack", description="错误堆栈")
    pv_percent: Optional[str] = Field(
        None, alias="pvPercent", description="访问次数占比"
    )
    uv_percent: Optional[str] = Field(
        None, alias="uvPercent", description="访问用户数占比"
    )


class GetJsErrListResponse(BaseResponse):
    """查询错误列表的响应数据.

    Attributes:
        data: 错误列表。
        total_count: 总条数。协议字段为 totalCount。
        success: 是否成功。
        open_id: 用户在当前应用的 OpenID。协议字段为 openid。
    """

    data: Optional[list[GetJsErrListData]] = Field(None, description="错误列表")
    total_count: Optional[JSONNumber] = Field(
        None, alias="totalCount", ge=0, description="总条数"
    )
    success: Optional[bool] = Field(None, description="是否成功")
    open_id: Optional[str] = Field(
        None, alias="openid", description="用户在当前应用的 OpenID"
    )


class GetPerformanceResponse(BaseResponse):
    """获取性能数据的响应数据.

    Attributes:
        default_time_data: 错误查询数据(json字符串，结构如下所述的 strbody)。
        compare_time_data: 比较数据。
    """

    default_time_data: Optional[str] = Field(
        None, description="错误查询数据(json字符串，结构如下所述的 strbody)"
    )
    compare_time_data: Optional[str] = Field(None, description="比较数据")


class GetSceneListScene(BaseResponse):
    """访问来源条目.

    Attributes:
        name: 来源中文名。
        value: 配置值。
    """

    name: Optional[str] = Field(None, description="来源中文名")
    value: Optional[Union[str, int]] = Field(None, description="配置值")


class GetSceneListResponse(BaseResponse):
    """获取访问来源的响应数据.

    Attributes:
        scene: 访问来源。
    """

    scene: Optional[list[GetSceneListScene]] = Field(None, description="访问来源")


class GetVersionListCvList(BaseResponse):
    """版本条目.

    Attributes:
        type: 查询类型 1 代表客户端，2 代表服务直达。
        client_version_list: 版本列表。
    """

    type: Optional[int] = Field(
        None, description="查询类型 1 代表客户端，2 代表服务直达"
    )
    client_version_list: Optional[list[JSONValue]] = Field(None, description="版本列表")


class GetVersionListResponse(BaseResponse):
    """获取客户端版本的响应数据.

    Attributes:
        cv_list: 版本列表。协议字段为 cvlist。
    """

    cv_list: Optional[list[GetVersionListCvList]] = Field(
        None, alias="cvlist", description="版本列表"
    )


class RealTimeLogSearchDataListMsg(BaseResponse):
    """日志内容数组条目.

    Attributes:
        time: log.info调用的时间。
        msg: log.info调用的内容，每个参数分别是数组的一项。
        level: log.info调用的日志等级。
    """

    time: Optional[int] = Field(None, description="log.info调用的时间")
    msg: Optional[list[str]] = Field(
        None, description="log.info调用的内容，每个参数分别是数组的一项"
    )
    level: Optional[JSONNumber] = Field(None, description="log.info调用的日志等级")


class RealTimeLogSearchDataList(BaseResponse):
    """实时日志查询记录.

    Attributes:
        level: 日志等级，是 msg 数组里面的所有 level 字段的或操作得到的结果。
        library_version: 基础库版本。协议字段为 libraryVersion。
        client_version: 客户端版本。协议字段为 clientVersion。
        id: 微信用户OpenID。
        timestamp: 打日志的 Unix 时间戳。
        platform: 1 安卓 2 IOS。
        url: 小程序页面链接。
        msg: 日志内容数组，log.info等的内容存在这里。
        trace_id: 小程序启动的唯一ID，按 TraceId 查询会展示该次小程序启动过程的所有页面的日志。协议字段为 traceid。
        filter_msg: 日志过滤消息。协议字段为 filterMsg。
    """

    level: Optional[JSONNumber] = Field(
        None, description="日志等级，是 msg 数组里面的所有 level 字段的或操作得到的结果"
    )
    library_version: Optional[str] = Field(
        None, alias="libraryVersion", description="基础库版本"
    )
    client_version: Optional[str] = Field(
        None, alias="clientVersion", description="客户端版本"
    )
    id: Optional[str] = Field(None, description="微信用户OpenID")
    timestamp: Optional[int] = Field(None, description="打日志的 Unix 时间戳")
    platform: Optional[JSONNumber] = Field(None, description="1 安卓 2 IOS")
    url: Optional[str] = Field(None, description="小程序页面链接")
    msg: Optional[list[RealTimeLogSearchDataListMsg]] = Field(
        None, description="日志内容数组，log.info等的内容存在这里"
    )
    trace_id: Optional[str] = Field(
        None,
        alias="traceid",
        description="小程序启动的唯一ID，按 TraceId 查询会展示该次小程序启动过程的所有页面的日志",
    )
    filter_msg: Optional[str] = Field(
        None, alias="filterMsg", description="日志过滤消息"
    )


class RealTimeLogSearchData(BaseResponse):
    """实时日志的查询结果.

    Attributes:
        list: 返回的日志数据列表。
        total: 日志条数总量。
    """

    list: Optional[List[RealTimeLogSearchDataList]] = Field(
        None, description="返回的日志数据列表"
    )
    total: Optional[int] = Field(None, description="日志条数总量")


class RealTimeLogSearchResponse(BaseResponse):
    """查询实时日志的响应数据.

    Attributes:
        data: 返回的日志数据和日志条数总量。
    """

    data: Optional[RealTimeLogSearchData] = Field(
        None, description="返回的日志数据和日志条数总量"
    )


class GetDomainInfoRequest(BaseRequest):
    """查询域名配置的请求参数.

    Attributes:
        action: 查询配置域名的类型, 可选值如下： 1. getbizdomain 返回业务域名 2. getserverdomain 返回服务器域名 3. 不指明返回全部。
    """

    action: Optional[str] = Field(
        None,
        description="查询配置域名的类型, 可选值如下： 1. getbizdomain 返回业务域名 2. getserverdomain 返回服务器域名 3. 不指明返回全部。",
    )


class GetJsErrDetailRequest(BaseRequest):
    """查询js错误详情的请求参数.

    Attributes:
        start_time: 开始时间， 格式 "xxxx-xx-xx"。协议字段为 startTime。
        end_time: 结束时间，格式 “xxxx-xx-xx”。协议字段为 endTime。
        error_msg_md5: 错误信息的md5。协议字段为 errorMsgMd5。
        error_stack_md5: errorStack的Md5信息。协议字段为 errorStackMd5。
        app_version: 小程序版本 "0"代表全部， 例如：“2.0.18”。协议字段为 appVersion。
        sdk_version: 基础库版本 "0"表示所有版本，例如 "2.14.1"。协议字段为 sdkVersion。
        os_name: 系统类型 "0"【全部】，"1" 【安卓】，"2" 【IOS】，"3"【其他】。协议字段为 osName。
        client_version: 客户端版本 "0"表示所有版本， 例如 "7.0.22"。协议字段为 clientVersion。
        open_id: 发生错误的用户 openId。协议字段为 openid。
        offset: 分页起始值。
        limit: 一次拉取最大值。
        desc: 排序规则 "0" 升序, "1" 降序。
    """

    start_time: str = Field(
        alias="startTime", description='开始时间， 格式 "xxxx-xx-xx"。'
    )
    end_time: str = Field(alias="endTime", description="结束时间，格式 “xxxx-xx-xx”。")
    error_msg_md5: str = Field(alias="errorMsgMd5", description="错误信息的md5。")
    error_stack_md5: str = Field(
        alias="errorStackMd5", description="errorStack的Md5信息。"
    )
    app_version: str = Field(
        alias="appVersion", description='小程序版本 "0"代表全部， 例如：“2.0.18”。'
    )
    sdk_version: str = Field(
        alias="sdkVersion", description='基础库版本 "0"表示所有版本，例如 "2.14.1"。'
    )
    os_name: str = Field(
        alias="osName",
        description='系统类型 "0"【全部】，"1" 【安卓】，"2" 【IOS】，"3"【其他】。',
    )
    client_version: str = Field(
        alias="clientVersion",
        description='客户端版本 "0"表示所有版本， 例如 "7.0.22"。',
    )
    open_id: str = Field(alias="openid", description="发生错误的用户 openId。")
    offset: int = Field(description="分页起始值。")
    limit: int = Field(description="一次拉取最大值。")
    desc: str = Field(description='排序规则 "0" 升序, "1" 降序。')


class GetJsErrListRequest(BaseRequest):
    """查询错误列表的请求参数.

    Attributes:
        app_version: 小程序版本 "0"代表全部， 例如：“2.0.18”。协议字段为 appVersion。
        err_type: 错误类型 "0"【全部】，"1"【业务代码错误】，"2"【插件错误】，"3"【系统框架错误】。协议字段为 errType。
        start_time: 开始时间， 格式 "xxxx-xx-xx"。协议字段为 startTime。
        end_time: 结束时间，格式 “xxxx-xx-xx”。协议字段为 endTime。
        keyword: 从错误中搜索关键词，关键词过滤。
        open_id: 发生错误的用户 openId。协议字段为 openid。
        order_by: 排序字段 "uv", "pv" 二选一。协议字段为 orderby。
        desc: 排序规则 "1" orderby字段降序，"2" orderby字段升序。
        offset: 分页起始值。
        limit: 一次拉取最大值， 最大 30。
    """

    app_version: str = Field(
        alias="appVersion", description='小程序版本 "0"代表全部， 例如：“2.0.18”。'
    )
    err_type: str = Field(
        alias="errType",
        description='错误类型 "0"【全部】，"1"【业务代码错误】，"2"【插件错误】，"3"【系统框架错误】。',
    )
    start_time: str = Field(
        alias="startTime", description='开始时间， 格式 "xxxx-xx-xx"。'
    )
    end_time: str = Field(alias="endTime", description="结束时间，格式 “xxxx-xx-xx”。")
    keyword: str = Field(description="从错误中搜索关键词，关键词过滤。")
    open_id: str = Field(alias="openid", description="发生错误的用户 openId。")
    order_by: str = Field(alias="orderby", description='排序字段 "uv", "pv" 二选一。')
    desc: str = Field(description='排序规则 "1" orderby字段降序，"2" orderby字段升序。')
    offset: int = Field(description="分页起始值。")
    limit: int = Field(le=30, description="一次拉取最大值， 最大 30。")


class GetPerformanceRequest(BaseRequest):
    """获取性能数据的请求参数.

    Attributes:
        cost_time_type: 可选值 1（启动总耗时）， 2（下载耗时），3（初次渲染耗时）。
        default_start_time: 查询开始时间。
        default_end_time: 查询结束时间。
        device: 系统平台，可选值 "@_all:"（全部），1（IOS）， 2（android）。
        is_download_code: 是否下载代码包，当 type 为 1 的时候才生效，可选值 "@_all:"（全部），1（是）， 2（否）。
        scene: 访问来源，当 type 为 1 或者 2 的时候才生效，通过 getSceneList 接口获取。
        network_type: 网络环境, 当 type 为 2 的时候才生效，可选值 "@_all:"，wifi, 4g, 3g, 2g。协议字段为 networktype。
    """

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
    network_type: str = Field(
        alias="networktype",
        description='网络环境, 当 type 为 2 的时候才生效，可选值 "@_all:"，wifi, 4g, 3g, 2g。',
    )
