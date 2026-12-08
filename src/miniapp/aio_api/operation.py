# Generated from src/miniapp/api/operation.py by tools/generate_aio_api.py.
from typing import Optional

from ...core.request import (
    parse_query,
    renamed_keywords,
    validate_request,
)
from ...core.responses import response_parser
from ..models.operation import (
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
)
from ._base import MiniAppAPI


class OperationAPI(MiniAppAPI):
    @validate_request
    async def get_domain_info(
        self, *, action: Optional[str] = None
    ) -> GetDomainInfoResponse:
        """接口英文名：getDomainInfo

        该接口用于查询域名配置。

        :param action: 查询配置域名的类型, 可选值如下： 1. getbizdomain 返回业务域名 2. getserverdomain 返回服务器域名 3. 不指明返回全部。
        :type action: Optional[str]
        :returns: GetDomainInfoResponse 对象，包含 request_domain、ws_request_domain、upload_domain、download_domain 等字段。
        :rtype: GetDomainInfoResponse

        适用账号：小程序、小游戏。
        调用凭据：authorizer_access_token。
        支持服务通信二次加密与签名。
        官方页面：https://developers.weixin.qq.com/miniprogram/dev/server/API/operation/api_getdomaininfo.html
        Markdown：https://developers.weixin.qq.com/miniprogram/dev/server/API/operation/api_getdomaininfo.md
        """
        return await self._encryptable_request(
            "POST",
            "/wxa/getwxadevinfo",
            json=GetDomainInfoRequest(action=action).to_payload(),
            result_processor=response_parser(GetDomainInfoResponse),
        )

    @renamed_keywords(type="feedback_type")
    @validate_request
    async def get_feedback(
        self,
        page: int,
        num: int,
        *,
        feedback_type: Optional[int] = None,
    ) -> GetFeedbackResponse:
        """接口英文名：getFeedback

        该接口用于获取用户反馈列表。

        :param page: 分页的页数，从1开始。
        :type page: int
        :param num: 分页拉取的数据数量。
        :type num: int
        :param feedback_type: 反馈类型，默认拉取全部类型，详细定义见下面。
        :type feedback_type: Optional[int]
        :returns: GetFeedbackResponse 对象，包含 list、total_num。
        :rtype: GetFeedbackResponse

        适用账号：小程序、小游戏。
        调用凭据：access_token 或 authorizer_access_token。
        官方页面：https://developers.weixin.qq.com/miniprogram/dev/server/API/operation/api_getfeedback.html
        Markdown：https://developers.weixin.qq.com/miniprogram/dev/server/API/operation/api_getfeedback.md
        """
        return await self._arequest(
            "GET",
            "/wxaapi/feedback/list",
            params=parse_query(
                GetFeedbackParams, {"type": feedback_type, "page": page, "num": num}
            ),
            result_processor=response_parser(GetFeedbackResponse),
        )

    @validate_request
    async def get_feedback_media(self, record_id: int, media_id: str) -> bytes:
        """接口英文名：getFeedbackmedia

        该接口用于获取mediaId图片。

        :param record_id: 用户反馈信息的 record_id, 可通过 getFeedback 获取。
        :type record_id: int
        :param media_id: 图片的 mediaId。
        :type media_id: str
        :returns: 返回下载文件的原始字节。
        :rtype: bytes

        适用账号：小程序、小游戏。
        调用凭据：access_token 或 authorizer_access_token。
        官方页面：https://developers.weixin.qq.com/miniprogram/dev/server/API/operation/api_getfeedbackmedia.html
        Markdown：https://developers.weixin.qq.com/miniprogram/dev/server/API/operation/api_getfeedbackmedia.md
        """
        return await self._arequest(
            "GET",
            "/cgi-bin/media/getfeedbackmedia",
            params=parse_query(
                GetFeedbackMediaParams, {"record_id": record_id, "media_id": media_id}
            ),
            response_decoder=self.client.response_decoder.media,
            result_processor=self.client.result_processor.binary,
        )

    @validate_request
    async def get_gray_release_plan(self) -> GetGrayReleasePlanResponse:
        """接口英文名：getGrayReleasePlan

        该接口用于获取分阶段发布详情。

        :returns: GetGrayReleasePlanResponse 对象中的 gray_release_plan 表示分阶段发布计划详情。
        :rtype: GetGrayReleasePlanResponse

        适用账号：获得授权的第三方平台。
        调用凭据：authorizer_access_token。
        官方页面：https://developers.weixin.qq.com/miniprogram/dev/server/API/operation/api_getgrayreleaseplan.html
        Markdown：https://developers.weixin.qq.com/miniprogram/dev/server/API/operation/api_getgrayreleaseplan.md
        """
        return await self._arequest(
            "GET",
            "/wxa/getgrayreleaseplan",
            result_processor=response_parser(GetGrayReleasePlanResponse),
        )

    @renamed_keywords(
        startTime="start_time",
        endTime="end_time",
        errorMsgMd5="error_msg_md5",
        errorStackMd5="error_stack_md5",
        appVersion="app_version",
        sdkVersion="sdk_version",
        osName="os_name",
        clientVersion="client_version",
        openid="open_id",
    )
    @validate_request
    async def get_js_err_detail(
        self,
        start_time: str,
        end_time: str,
        error_msg_md5: str,
        error_stack_md5: str,
        app_version: str,
        sdk_version: str,
        os_name: str,
        client_version: str,
        open_id: str,
        offset: int,
        limit: int,
        desc: str,
    ) -> GetJsErrDetailResponse:
        """接口英文名：getJsErrDetail

        该接口用于查询js错误详情。

        :param start_time: 开始时间， 格式 "xxxx-xx-xx"。
        :type start_time: str
        :param end_time: 结束时间，格式 “xxxx-xx-xx”。
        :type end_time: str
        :param error_msg_md5: 错误信息的md5。
        :type error_msg_md5: str
        :param error_stack_md5: errorStack的Md5信息。
        :type error_stack_md5: str
        :param app_version: 小程序版本 "0"代表全部， 例如：“2.0.18”。
        :type app_version: str
        :param sdk_version: 基础库版本 "0"表示所有版本，例如 "2.14.1"。
        :type sdk_version: str
        :param os_name: 系统类型 "0"【全部】，"1" 【安卓】，"2" 【IOS】，"3"【其他】。
        :type os_name: str
        :param client_version: 客户端版本 "0"表示所有版本， 例如 "7.0.22"。
        :type client_version: str
        :param open_id: 发生错误的用户 openId。
        :type open_id: str
        :param offset: 分页起始值。
        :type offset: int
        :param limit: 一次拉取最大值。
        :type limit: int
        :param desc: 排序规则 "0" 升序, "1" 降序。
        :type desc: str
        :returns: GetJsErrDetailResponse 对象，包含 data、total_count。
        :rtype: GetJsErrDetailResponse

        适用账号：小程序、小游戏。
        调用凭据：access_token 或 authorizer_access_token。
        支持服务通信二次加密与签名。
        官方页面：https://developers.weixin.qq.com/miniprogram/dev/server/API/operation/api_getjserrdetail.html
        Markdown：https://developers.weixin.qq.com/miniprogram/dev/server/API/operation/api_getjserrdetail.md
        """
        return await self._encryptable_request(
            "POST",
            "/wxaapi/log/jserr_detail",
            json=GetJsErrDetailRequest(
                startTime=start_time,
                endTime=end_time,
                errorMsgMd5=error_msg_md5,
                errorStackMd5=error_stack_md5,
                appVersion=app_version,
                sdkVersion=sdk_version,
                osName=os_name,
                clientVersion=client_version,
                openid=open_id,
                offset=offset,
                limit=limit,
                desc=desc,
            ).to_payload(),
            result_processor=response_parser(GetJsErrDetailResponse),
        )

    @renamed_keywords(
        appVersion="app_version",
        errType="err_type",
        startTime="start_time",
        endTime="end_time",
        openid="open_id",
        orderby="order_by",
    )
    @validate_request
    async def get_js_err_list(
        self,
        app_version: str,
        err_type: str,
        start_time: str,
        end_time: str,
        keyword: str,
        open_id: str,
        order_by: str,
        desc: str,
        offset: int,
        limit: int,
    ) -> GetJsErrListResponse:
        """接口英文名：getJsErrList

        该接口用于查询错误列表。

        :param app_version: 小程序版本 "0"代表全部， 例如：“2.0.18”。
        :type app_version: str
        :param err_type: 错误类型 "0"【全部】，"1"【业务代码错误】，"2"【插件错误】，"3"【系统框架错误】。
        :type err_type: str
        :param start_time: 开始时间， 格式 "xxxx-xx-xx"。
        :type start_time: str
        :param end_time: 结束时间，格式 “xxxx-xx-xx”。
        :type end_time: str
        :param keyword: 从错误中搜索关键词，关键词过滤。
        :type keyword: str
        :param open_id: 发生错误的用户 openId。
        :type open_id: str
        :param order_by: 排序字段 "uv", "pv" 二选一。
        :type order_by: str
        :param desc: 排序规则 "1" orderby字段降序，"2" orderby字段升序。
        :type desc: str
        :param offset: 分页起始值。
        :type offset: int
        :param limit: 一次拉取最大值， 最大 30。
        :type limit: int
        :returns: GetJsErrListResponse 对象，包含 data、total_count。
        :rtype: GetJsErrListResponse

        适用账号：小程序、小游戏。
        调用凭据：access_token 或 authorizer_access_token。
        支持服务通信二次加密与签名。
        官方页面：https://developers.weixin.qq.com/miniprogram/dev/server/API/operation/api_getjserrlist.html
        Markdown：https://developers.weixin.qq.com/miniprogram/dev/server/API/operation/api_getjserrlist.md
        """
        return await self._encryptable_request(
            "POST",
            "/wxaapi/log/jserr_list",
            json=GetJsErrListRequest(
                appVersion=app_version,
                errType=err_type,
                startTime=start_time,
                endTime=end_time,
                keyword=keyword,
                openid=open_id,
                orderby=order_by,
                desc=desc,
                offset=offset,
                limit=limit,
            ).to_payload(),
            result_processor=response_parser(GetJsErrListResponse),
        )

    @renamed_keywords(networktype="network_type")
    @validate_request
    async def get_performance(
        self,
        cost_time_type: int,
        default_start_time: int,
        default_end_time: int,
        device: str,
        is_download_code: str,
        scene: str,
        network_type: str,
    ) -> GetPerformanceResponse:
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
        :param network_type: 网络环境, 当 type 为 2 的时候才生效，可选值 "@_all:"，wifi, 4g, 3g, 2g。
        :type network_type: str
        :returns: GetPerformanceResponse 对象，包含 default_time_data、compare_time_data。
        :rtype: GetPerformanceResponse

        适用账号：小程序、小游戏。
        调用凭据：access_token 或 authorizer_access_token。
        支持服务通信二次加密与签名。
        官方页面：https://developers.weixin.qq.com/miniprogram/dev/server/API/operation/api_getperformance.html
        Markdown：https://developers.weixin.qq.com/miniprogram/dev/server/API/operation/api_getperformance.md
        """
        return await self._encryptable_request(
            "POST",
            "/wxaapi/log/get_performance",
            json=GetPerformanceRequest(
                cost_time_type=cost_time_type,
                default_start_time=default_start_time,
                default_end_time=default_end_time,
                device=device,
                is_download_code=is_download_code,
                scene=scene,
                networktype=network_type,
            ).to_payload(),
            result_processor=response_parser(GetPerformanceResponse),
        )

    @validate_request
    async def get_scene_list(self) -> GetSceneListResponse:
        """接口英文名：getSceneList

        该接口用于获取访问来源。

        :returns: GetSceneListResponse 对象中的 scene 表示访问来源。
        :rtype: GetSceneListResponse

        适用账号：小程序、小游戏。
        调用凭据：access_token 或 authorizer_access_token。
        官方页面：https://developers.weixin.qq.com/miniprogram/dev/server/API/operation/api_getscenelist.html
        Markdown：https://developers.weixin.qq.com/miniprogram/dev/server/API/operation/api_getscenelist.md
        """
        return await self._arequest(
            "GET",
            "/wxaapi/log/get_scene",
            result_processor=response_parser(GetSceneListResponse),
        )

    @validate_request
    async def get_version_list(self) -> GetVersionListResponse:
        """接口英文名：getVersionList

        该接口用于获取客户端版本。

        :returns: GetVersionListResponse 对象中的 cv_list 表示版本列表。
        :rtype: GetVersionListResponse

        适用账号：小程序、小游戏。
        调用凭据：access_token 或 authorizer_access_token。
        官方页面：https://developers.weixin.qq.com/miniprogram/dev/server/API/operation/api_getversionlist.html
        Markdown：https://developers.weixin.qq.com/miniprogram/dev/server/API/operation/api_getversionlist.md
        """
        return await self._arequest(
            "GET",
            "/wxaapi/log/get_client_version",
            result_processor=response_parser(GetVersionListResponse),
        )

    @renamed_keywords(
        id="user_id",
        traceId="trace_id",
        filterMsg="filter_msg",
        begintime="begin_time",
        endtime="end_time",
    )
    @validate_request
    async def real_time_log_search(
        self,
        date: str,
        begin_time: int,
        end_time: int,
        *,
        start: Optional[int] = 0,
        limit: Optional[int] = 20,
        trace_id: Optional[str] = None,
        url: Optional[str] = None,
        user_id: Optional[str] = None,
        filter_msg: Optional[str] = None,
        level: Optional[int] = None,
    ) -> RealTimeLogSearchResponse:
        """接口英文名：realtimelogSearch

        该接口用于查询实时日志。

        :param date: YYYYMMDD格式的日期，仅支持最近7天。
        :type date: str
        :param begin_time: 开始时间，必须是 date 指定日期的时间。
        :type begin_time: int
        :param end_time: 结束时间，必须是 date 指定日期的时间。
        :type end_time: int
        :param start: 开始返回的数据下标，用作分页，默认为0。
        :type start: Optional[int]
        :param limit: 返回的数据条数，用作分页，默认为20。
        :type limit: Optional[int]
        :param trace_id: 小程序启动的唯一ID，按 TraceId 查询会展示该次小程序启动过程的所有页面的日志。
        :type trace_id: Optional[str]
        :param url: 小程序页面路径，例如pages/index/index。
        :type url: Optional[str]
        :param user_id: 用户微信号或者OpenId。
        :type user_id: Optional[str]
        :param filter_msg: 开发者通过setFileterMsg/addFilterMsg指定的 filterMsg 字段。
        :type filter_msg: Optional[str]
        :param level: 日志等级。
        :type level: Optional[int]
        :returns: RealTimeLogSearchResponse 对象，业务结果位于 data，其中的字段有 list、total。
        :rtype: RealTimeLogSearchResponse

        适用账号：小程序、小游戏。
        调用凭据：access_token 或 authorizer_access_token。
        官方页面：https://developers.weixin.qq.com/miniprogram/dev/server/API/operation/api_realtimelogsearch.html
        Markdown：https://developers.weixin.qq.com/miniprogram/dev/server/API/operation/api_realtimelogsearch.md
        """
        return await self._arequest(
            "GET",
            "/wxaapi/userlog/userlog_search",
            params=parse_query(
                RealTimeLogSearchParams,
                {
                    "date": date,
                    "begintime": begin_time,
                    "endtime": end_time,
                    "start": start,
                    "limit": limit,
                    "traceId": trace_id,
                    "url": url,
                    "id": user_id,
                    "filterMsg": filter_msg,
                    "level": level,
                },
            ),
            result_processor=response_parser(RealTimeLogSearchResponse),
        )
