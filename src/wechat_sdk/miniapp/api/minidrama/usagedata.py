from typing import Optional

from wechat_sdk.core.request import validate_request
from wechat_sdk.core.responses import (
    AccountResponse,
    account_response_parser,
)
from wechat_sdk.miniapp.base_api import MiniAppAPI
from wechat_sdk.miniapp.models.minidrama.usagedata import (
    GetCdnLogsRequest,
    GetCdnLogsResponse,
    GetCdnUsageDataRequest,
    GetCdnUsageDataResponse,
    ListPackagesRequest,
    ListPackagesResponse,
)


class UsagedataAPI(MiniAppAPI):
    DOWNLOAD_HOSTS = ("log-download.cdn.qcloud.com",)

    @validate_request
    def getcdnlogs(
        self,
        start_time: int,
        end_time: int,
        *,
        limit: Optional[int] = None,
        offset: Optional[int] = None,
        query_type: Optional[int] = 0,
    ) -> AccountResponse[GetCdnLogsResponse]:
        """接口英文名：getCdnLogs

        该接口用于查询CDN日志下载链接列表。

        :param start_time: 起始时间戳。
        :type start_time: int
        :param end_time: 结束时间戳，必须大于起始时间，起始到结束时间的跨度不要超过48小时（end_time-start_time<=48h）。
        :type end_time: int
        :param limit: 每次请求的记录数上限。
        :type limit: Optional[int]
        :param offset: 从首条记录起计算的分页偏移量。
        :type offset: Optional[int]
        :param query_type: 查询类型，0：通用播放流量和短剧播放器定向流量；1：短剧播放器定向流量；2：通用播放流量。默认值为0。
        :type query_type: Optional[int]
        :returns: GetCdnLogsResponse 对象，包含 total_count、domestic_cdn_logs。仅返回操作状态时为 StatusResponse。
        :rtype: AccountResponse[GetCdnLogsResponse]

        适用账号：以微信实际开通的业务权限为准。
        调用凭据：access_token 或 authorizer_access_token。
        官方页面：https://developers.weixin.qq.com/miniprogram/dev/server/API/minidrama/usagedata/api_getcdnlogs.html
        Markdown：https://developers.weixin.qq.com/miniprogram/dev/server/API/minidrama/usagedata/api_getcdnlogs.md
        """
        return self._request(
            "POST",
            "/wxa/sec/vod/getcdnlogs",
            json=GetCdnLogsRequest(
                start_time=start_time,
                end_time=end_time,
                limit=limit,
                offset=offset,
                query_type=query_type,
            ).to_payload(),
            result_processor=self._with_download_urls(
                account_response_parser(GetCdnLogsResponse), "domestic_cdn_logs.url"
            ),
        )

    @validate_request
    def getcdnusagedata(
        self,
        start_time: int,
        end_time: int,
        data_interval: str,
        *,
        query_type: Optional[int] = 0,
    ) -> AccountResponse[GetCdnUsageDataResponse]:
        """接口英文名：getCdnUsageData

        该接口用于查询CDN用量数据。

        :param start_time: 起始时间戳。
        :type start_time: int
        :param end_time: 截止时间戳。
        :type end_time: int
        :param data_interval: 用量数据的时间粒度，单位：分钟，取值有：5：5 分钟粒度，返回指定查询时间内5分钟粒度的明细数据。
        :type data_interval: str
        :param query_type: 查询类型，0：通用播放流量和短剧播放器定向流量；1：短剧播放器定向流量；2：通用播放流量。默认值为0。
        :type query_type: Optional[int]
        :returns: GetCdnUsageDataResponse 对象，包含 data_interval、item_list。仅返回操作状态时为 StatusResponse。
        :rtype: AccountResponse[GetCdnUsageDataResponse]

        适用账号：以微信实际开通的业务权限为准。
        调用凭据：access_token 或 authorizer_access_token。
        官方页面：https://developers.weixin.qq.com/miniprogram/dev/server/API/minidrama/usagedata/api_getcdnusagedata.html
        Markdown：https://developers.weixin.qq.com/miniprogram/dev/server/API/minidrama/usagedata/api_getcdnusagedata.md
        """
        return self._request(
            "POST",
            "/wxa/sec/vod/getcdnusagedata",
            json=GetCdnUsageDataRequest(
                start_time=start_time,
                end_time=end_time,
                data_interval=data_interval,
                query_type=query_type,
            ).to_payload(),
            result_processor=account_response_parser(GetCdnUsageDataResponse),
        )

    @validate_request
    def listpackages(
        self,
        status: int,
        offset: int,
        limit: int,
        *,
        query_type: Optional[int] = 0,
    ) -> AccountResponse[ListPackagesResponse]:
        """接口英文名：listPackages

        该接口用于查询流量包详情。

        :param status: 按流量包状态过滤，取值有：0-不过滤，1-有效的，2-无效的，3-过期的。
        :type status: int
        :param offset: 偏移值，分页请求用。
        :type offset: int
        :param limit: 分页大小，最大值为100。
        :type limit: int
        :param query_type: 查询类型，0：通用流量；1：定向流量。默认值为0。
        :type query_type: Optional[int]
        :returns: ListPackagesResponse 对象，包含 total_count、package_list。仅返回操作状态时为 StatusResponse。
        :rtype: AccountResponse[ListPackagesResponse]

        适用账号：以微信实际开通的业务权限为准。
        调用凭据：access_token 或 authorizer_access_token。
        官方页面：https://developers.weixin.qq.com/miniprogram/dev/server/API/minidrama/usagedata/api_listpackages.html
        Markdown：https://developers.weixin.qq.com/miniprogram/dev/server/API/minidrama/usagedata/api_listpackages.md
        """
        return self._request(
            "POST",
            "/wxa/sec/vod/listpackages",
            json=ListPackagesRequest(
                status=status, offset=offset, limit=limit, query_type=query_type
            ).to_payload(),
            result_processor=account_response_parser(ListPackagesResponse),
        )
