from typing import Optional, Union

from wechat_sdk.core.request import parse_query, validate_request
from wechat_sdk.core.responses import (
    AccountResponse,
    account_response_parser,
    media_response_parser,
)
from wechat_sdk.miniapp.base_api import MiniAppAPI
from wechat_sdk.miniapp.models.operation import (
    GetDomainInfoRequest,
    GetDomainInfoResponse,
    GetFeedbackMediaParams,
    GetFeedbackParams,
    GetFeedbackResponse,
    GetGrayReleasePlanResponse,
    GetJsErrDetailRequest,
    GetJsErrDetailResponse,
    GetJsErrListRequest,
    GetJsErrListResponse,
    GetPerformanceRequest,
    GetPerformanceResponse,
    GetSceneListResponse,
    GetVersionListResponse,
    RealTimeLogSearchParams,
    RealTimeLogSearchResponse,
    StatusResponse,
)


class OperationAPI(MiniAppAPI):
    @validate_request
    def getdomaininfo(
        self, *, action: Optional[str] = None
    ) -> AccountResponse[GetDomainInfoResponse]:
        """接口英文名：getDomainInfo

        该接口用于查询域名配置。

        :param action: 查询配置域名的类型, 可选值如下： 1. getbizdomain 返回业务域名 2. getserverdomain 返回服务器域名 3. 不指明返回全部。
        :type action: Optional[str]
        :returns: GetDomainInfoResponse 对象，包含 requestdomain、wsrequestdomain、uploaddomain、downloaddomain 等字段。仅返回操作状态时为 StatusResponse。
        :rtype: AccountResponse[GetDomainInfoResponse]

        适用账号：小程序、小游戏。
        调用凭据：authorizer_access_token。
        支持服务通信二次加密与签名。
        官方页面：https://developers.weixin.qq.com/miniprogram/dev/server/API/operation/api_getdomaininfo.html
        Markdown：https://developers.weixin.qq.com/miniprogram/dev/server/API/operation/api_getdomaininfo.md
        """
        return self._encryptable_request(
            "POST",
            "/wxa/getwxadevinfo",
            json=GetDomainInfoRequest(action=action).to_payload(),
            result_processor=account_response_parser(GetDomainInfoResponse),
        )

    @validate_request
    def getfeedback(
        self,
        page: int,
        num: int,
        *,
        type: Optional[int] = None,
    ) -> AccountResponse[GetFeedbackResponse]:
        """接口英文名：getFeedback

        该接口用于获取用户反馈列表。

        :param page: 分页的页数，从1开始。
        :type page: int
        :param num: 分页拉取的数据数量。
        :type num: int
        :param type: 反馈类型，默认拉取全部类型，详细定义见下面。
        :type type: Optional[int]
        :returns: GetFeedbackResponse 对象，包含 list、total_num。仅返回操作状态时为 StatusResponse。
        :rtype: AccountResponse[GetFeedbackResponse]

        适用账号：小程序、小游戏。
        调用凭据：access_token 或 authorizer_access_token。
        官方页面：https://developers.weixin.qq.com/miniprogram/dev/server/API/operation/api_getfeedback.html
        Markdown：https://developers.weixin.qq.com/miniprogram/dev/server/API/operation/api_getfeedback.md
        """
        return self._request(
            "GET",
            "/wxaapi/feedback/list",
            params=parse_query(
                GetFeedbackParams, {"type": type, "page": page, "num": num}
            ),
            result_processor=account_response_parser(GetFeedbackResponse),
        )

    @validate_request
    def getfeedbackmedia(
        self, record_id: int, media_id: str
    ) -> Union[bytes, StatusResponse]:
        """接口英文名：getFeedbackmedia

        该接口用于获取mediaId图片。

        :param record_id: 用户反馈信息的 record_id, 可通过 getFeedback 获取。
        :type record_id: int
        :param media_id: 图片的 mediaId。
        :type media_id: str
        :returns: 成功下载时返回文件字节。若微信返回 JSON，则返回通过错误码校验的 StatusResponse 对象。
        :rtype: Union[bytes, StatusResponse]

        适用账号：小程序、小游戏。
        调用凭据：access_token 或 authorizer_access_token。
        官方页面：https://developers.weixin.qq.com/miniprogram/dev/server/API/operation/api_getfeedbackmedia.html
        Markdown：https://developers.weixin.qq.com/miniprogram/dev/server/API/operation/api_getfeedbackmedia.md
        """
        return self._request(
            "GET",
            "/cgi-bin/media/getfeedbackmedia",
            params=parse_query(
                GetFeedbackMediaParams, {"record_id": record_id, "media_id": media_id}
            ),
            response_decoder=self.client.response_decoder.media,
            result_processor=media_response_parser(StatusResponse),
        )

    @validate_request
    def getgrayreleaseplan(self) -> AccountResponse[GetGrayReleasePlanResponse]:
        """接口英文名：getGrayReleasePlan

        该接口用于获取分阶段发布详情。

        :returns: GetGrayReleasePlanResponse 对象中的 gray_release_plan 表示分阶段发布计划详情。仅返回操作状态时为 StatusResponse。
        :rtype: AccountResponse[GetGrayReleasePlanResponse]

        适用账号：获得授权的第三方平台。
        调用凭据：authorizer_access_token。
        官方页面：https://developers.weixin.qq.com/miniprogram/dev/server/API/operation/api_getgrayreleaseplan.html
        Markdown：https://developers.weixin.qq.com/miniprogram/dev/server/API/operation/api_getgrayreleaseplan.md
        """
        return self._request(
            "GET",
            "/wxa/getgrayreleaseplan",
            result_processor=account_response_parser(GetGrayReleasePlanResponse),
        )

    @validate_request
    def getjserrdetail(
        self,
        startTime: str,
        endTime: str,
        errorMsgMd5: str,
        errorStackMd5: str,
        appVersion: str,
        sdkVersion: str,
        osName: str,
        clientVersion: str,
        openid: str,
        offset: int,
        limit: int,
        desc: str,
    ) -> AccountResponse[GetJsErrDetailResponse]:
        """接口英文名：getJsErrDetail

        该接口用于查询js错误详情。

        :param startTime: 开始时间， 格式 "xxxx-xx-xx"。
        :type startTime: str
        :param endTime: 结束时间，格式 “xxxx-xx-xx”。
        :type endTime: str
        :param errorMsgMd5: 错误信息的md5。
        :type errorMsgMd5: str
        :param errorStackMd5: errorStack的Md5信息。
        :type errorStackMd5: str
        :param appVersion: 小程序版本 "0"代表全部， 例如：“2.0.18”。
        :type appVersion: str
        :param sdkVersion: 基础库版本 "0"表示所有版本，例如 "2.14.1"。
        :type sdkVersion: str
        :param osName: 系统类型 "0"【全部】，"1" 【安卓】，"2" 【IOS】，"3"【其他】。
        :type osName: str
        :param clientVersion: 客户端版本 "0"表示所有版本， 例如 "7.0.22"。
        :type clientVersion: str
        :param openid: 发生错误的用户 openId。
        :type openid: str
        :param offset: 分页起始值。
        :type offset: int
        :param limit: 一次拉取最大值。
        :type limit: int
        :param desc: 排序规则 "0" 升序, "1" 降序。
        :type desc: str
        :returns: GetJsErrDetailResponse 对象，包含 data、totalCount。仅返回操作状态时为 StatusResponse。
        :rtype: AccountResponse[GetJsErrDetailResponse]

        适用账号：小程序、小游戏。
        调用凭据：access_token 或 authorizer_access_token。
        支持服务通信二次加密与签名。
        官方页面：https://developers.weixin.qq.com/miniprogram/dev/server/API/operation/api_getjserrdetail.html
        Markdown：https://developers.weixin.qq.com/miniprogram/dev/server/API/operation/api_getjserrdetail.md
        """
        return self._encryptable_request(
            "POST",
            "/wxaapi/log/jserr_detail",
            json=GetJsErrDetailRequest(
                startTime=startTime,
                endTime=endTime,
                errorMsgMd5=errorMsgMd5,
                errorStackMd5=errorStackMd5,
                appVersion=appVersion,
                sdkVersion=sdkVersion,
                osName=osName,
                clientVersion=clientVersion,
                openid=openid,
                offset=offset,
                limit=limit,
                desc=desc,
            ).to_payload(),
            result_processor=account_response_parser(GetJsErrDetailResponse),
        )

    @validate_request
    def getjserrlist(
        self,
        appVersion: str,
        errType: str,
        startTime: str,
        endTime: str,
        keyword: str,
        openid: str,
        orderby: str,
        desc: str,
        offset: int,
        limit: int,
    ) -> AccountResponse[GetJsErrListResponse]:
        """接口英文名：getJsErrList

        该接口用于查询错误列表。

        :param appVersion: 小程序版本 "0"代表全部， 例如：“2.0.18”。
        :type appVersion: str
        :param errType: 错误类型 "0"【全部】，"1"【业务代码错误】，"2"【插件错误】，"3"【系统框架错误】。
        :type errType: str
        :param startTime: 开始时间， 格式 "xxxx-xx-xx"。
        :type startTime: str
        :param endTime: 结束时间，格式 “xxxx-xx-xx”。
        :type endTime: str
        :param keyword: 从错误中搜索关键词，关键词过滤。
        :type keyword: str
        :param openid: 发生错误的用户 openId。
        :type openid: str
        :param orderby: 排序字段 "uv", "pv" 二选一。
        :type orderby: str
        :param desc: 排序规则 "1" orderby字段降序，"2" orderby字段升序。
        :type desc: str
        :param offset: 分页起始值。
        :type offset: int
        :param limit: 一次拉取最大值， 最大 30。
        :type limit: int
        :returns: GetJsErrListResponse 对象，包含 data、totalCount。仅返回操作状态时为 StatusResponse。
        :rtype: AccountResponse[GetJsErrListResponse]

        适用账号：小程序、小游戏。
        调用凭据：access_token 或 authorizer_access_token。
        支持服务通信二次加密与签名。
        官方页面：https://developers.weixin.qq.com/miniprogram/dev/server/API/operation/api_getjserrlist.html
        Markdown：https://developers.weixin.qq.com/miniprogram/dev/server/API/operation/api_getjserrlist.md
        """
        return self._encryptable_request(
            "POST",
            "/wxaapi/log/jserr_list",
            json=GetJsErrListRequest(
                appVersion=appVersion,
                errType=errType,
                startTime=startTime,
                endTime=endTime,
                keyword=keyword,
                openid=openid,
                orderby=orderby,
                desc=desc,
                offset=offset,
                limit=limit,
            ).to_payload(),
            result_processor=account_response_parser(GetJsErrListResponse),
        )

    @validate_request
    def getperformance(
        self,
        cost_time_type: int,
        default_start_time: int,
        default_end_time: int,
        device: str,
        is_download_code: str,
        scene: str,
        networktype: str,
    ) -> AccountResponse[GetPerformanceResponse]:
        """接口英文名：getPerformance

        该接口用于获取性能数据。

        :param cost_time_type: 可选值 1（启动总耗时）， 2（下载耗时），3（初次渲染耗时）。
        :type cost_time_type: int
        :param default_start_time: 查询开始时间。
        :type default_start_time: int
        :param default_end_time: 查询结束时间。
        :type default_end_time: int
        :param device: 系统平台，可选值 "@_all:"（全部），1（IOS）， 2（android）。
        :type device: str
        :param is_download_code: 是否下载代码包，当 type 为 1 的时候才生效，可选值 "@_all:"（全部），1（是）， 2（否）。
        :type is_download_code: str
        :param scene: 访问来源，当 type 为 1 或者 2 的时候才生效，通过 getSceneList 接口获取。
        :type scene: str
        :param networktype: 网络环境, 当 type 为 2 的时候才生效，可选值 "@_all:"，wifi, 4g, 3g, 2g。
        :type networktype: str
        :returns: GetPerformanceResponse 对象，包含 default_time_data、compare_time_data。仅返回操作状态时为 StatusResponse。
        :rtype: AccountResponse[GetPerformanceResponse]

        适用账号：小程序、小游戏。
        调用凭据：access_token 或 authorizer_access_token。
        支持服务通信二次加密与签名。
        官方页面：https://developers.weixin.qq.com/miniprogram/dev/server/API/operation/api_getperformance.html
        Markdown：https://developers.weixin.qq.com/miniprogram/dev/server/API/operation/api_getperformance.md
        """
        return self._encryptable_request(
            "POST",
            "/wxaapi/log/get_performance",
            json=GetPerformanceRequest(
                cost_time_type=cost_time_type,
                default_start_time=default_start_time,
                default_end_time=default_end_time,
                device=device,
                is_download_code=is_download_code,
                scene=scene,
                networktype=networktype,
            ).to_payload(),
            result_processor=account_response_parser(GetPerformanceResponse),
        )

    @validate_request
    def getscenelist(self) -> AccountResponse[GetSceneListResponse]:
        """接口英文名：getSceneList

        该接口用于获取访问来源。

        :returns: GetSceneListResponse 对象中的 scene 表示访问来源。仅返回操作状态时为 StatusResponse。
        :rtype: AccountResponse[GetSceneListResponse]

        适用账号：小程序、小游戏。
        调用凭据：access_token 或 authorizer_access_token。
        官方页面：https://developers.weixin.qq.com/miniprogram/dev/server/API/operation/api_getscenelist.html
        Markdown：https://developers.weixin.qq.com/miniprogram/dev/server/API/operation/api_getscenelist.md
        """
        return self._request(
            "GET",
            "/wxaapi/log/get_scene",
            result_processor=account_response_parser(GetSceneListResponse),
        )

    @validate_request
    def getversionlist(self) -> AccountResponse[GetVersionListResponse]:
        """接口英文名：getVersionList

        该接口用于获取客户端版本。

        :returns: GetVersionListResponse 对象中的 cvlist 表示版本列表。仅返回操作状态时为 StatusResponse。
        :rtype: AccountResponse[GetVersionListResponse]

        适用账号：小程序、小游戏。
        调用凭据：access_token 或 authorizer_access_token。
        官方页面：https://developers.weixin.qq.com/miniprogram/dev/server/API/operation/api_getversionlist.html
        Markdown：https://developers.weixin.qq.com/miniprogram/dev/server/API/operation/api_getversionlist.md
        """
        return self._request(
            "GET",
            "/wxaapi/log/get_client_version",
            result_processor=account_response_parser(GetVersionListResponse),
        )

    @validate_request
    def realtimelogsearch(
        self,
        date: str,
        begintime: int,
        endtime: int,
        *,
        start: Optional[int] = 0,
        limit: Optional[int] = 20,
        traceId: Optional[str] = None,
        url: Optional[str] = None,
        id: Optional[str] = None,
        filterMsg: Optional[str] = None,
        level: Optional[int] = None,
    ) -> AccountResponse[RealTimeLogSearchResponse]:
        """接口英文名：realtimelogSearch

        该接口用于查询实时日志。

        :param date: YYYYMMDD格式的日期，仅支持最近7天。
        :type date: str
        :param begintime: 开始时间，必须是 date 指定日期的时间。
        :type begintime: int
        :param endtime: 结束时间，必须是 date 指定日期的时间。
        :type endtime: int
        :param start: 开始返回的数据下标，用作分页，默认为0。
        :type start: Optional[int]
        :param limit: 返回的数据条数，用作分页，默认为20。
        :type limit: Optional[int]
        :param traceId: 小程序启动的唯一ID，按 TraceId 查询会展示该次小程序启动过程的所有页面的日志。
        :type traceId: Optional[str]
        :param url: 小程序页面路径，例如pages/index/index。
        :type url: Optional[str]
        :param id: 用户微信号或者OpenId。
        :type id: Optional[str]
        :param filterMsg: 开发者通过setFileterMsg/addFilterMsg指定的 filterMsg 字段。
        :type filterMsg: Optional[str]
        :param level: 日志等级。
        :type level: Optional[int]
        :returns: RealTimeLogSearchResponse 对象，业务结果位于 data，其中的字段有 list、total。仅返回操作状态时为 StatusResponse。
        :rtype: AccountResponse[RealTimeLogSearchResponse]

        适用账号：小程序、小游戏。
        调用凭据：access_token 或 authorizer_access_token。
        官方页面：https://developers.weixin.qq.com/miniprogram/dev/server/API/operation/api_realtimelogsearch.html
        Markdown：https://developers.weixin.qq.com/miniprogram/dev/server/API/operation/api_realtimelogsearch.md
        """
        return self._request(
            "GET",
            "/wxaapi/userlog/userlog_search",
            params=parse_query(
                RealTimeLogSearchParams,
                {
                    "date": date,
                    "begintime": begintime,
                    "endtime": endtime,
                    "start": start,
                    "limit": limit,
                    "traceId": traceId,
                    "url": url,
                    "id": id,
                    "filterMsg": filterMsg,
                    "level": level,
                },
            ),
            result_processor=account_response_parser(RealTimeLogSearchResponse),
        )
