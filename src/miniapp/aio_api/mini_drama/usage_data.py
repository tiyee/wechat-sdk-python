# Generated from src/miniapp/api/mini_drama/usage_data.py by tools/generate_aio_api.py.
"""小程序短剧用量统计接口."""

from typing import Optional

from ....core.request import validate_request
from ....core.responses import response_parser
from ...models.mini_drama.usage_data import (
    GetCdnLogsRequest,
    GetCdnLogsResponse,
    GetCdnUsageDataRequest,
    GetCdnUsageDataResponse,
    ListPackagesRequest,
    ListPackagesResponse,
)
from .._base import MiniAppAPI


class UsageDataAPI(MiniAppAPI):
    """小程序短剧用量统计接口.

    Attributes:
        DOWNLOAD_HOSTS: 允许下载的主机名。
    """

    DOWNLOAD_HOSTS = ("log-download.cdn.qcloud.com",)

    @validate_request
    async def get_cdn_logs(
        self,
        start_time: int,
        end_time: int,
        *,
        limit: Optional[int] = None,
        offset: Optional[int] = None,
        query_type: Optional[int] = 0,
    ) -> GetCdnLogsResponse:
        """接口英文名：getCdnLogs.

        该接口用于查询CDN日志下载链接列表。

        Args:
            start_time (int): 起始时间戳。
            end_time (int): 结束时间戳，必须大于起始时间，起始到结束时间的跨度不要超过48小时（end_time-start_time<=48h）。
            limit (Optional[int]): 每次请求的记录数上限。
            offset (Optional[int]): 从首条记录起计算的分页偏移量。
            query_type (Optional[int]): 查询类型，0：通用播放流量和短剧播放器定向流量；1：短剧播放器定向流量；2：通用播放流量。默认值为0。

        Returns:
            GetCdnLogsResponse: 包含 total_count、domestic_cdn_logs。

        Notes:
            适用账号：以微信实际开通的业务权限为准。
            调用凭据：access_token 或 authorizer_access_token。
            官方页面：https://developers.weixin.qq.com/miniprogram/dev/server/API/minidrama/usagedata/api_getcdnlogs.html
            Markdown：https://developers.weixin.qq.com/miniprogram/dev/server/API/minidrama/usagedata/api_getcdnlogs.md
        """
        return await self._arequest(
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
                response_parser(GetCdnLogsResponse), "domestic_cdn_logs.url"
            ),
        )

    @validate_request
    async def get_cdn_usage_data(
        self,
        start_time: int,
        end_time: int,
        data_interval: str,
        *,
        query_type: Optional[int] = 0,
    ) -> GetCdnUsageDataResponse:
        """接口英文名：getCdnUsageData.

        该接口用于查询CDN用量数据。

        Args:
            start_time (int): 起始时间戳。
            end_time (int): 截止时间戳。
            data_interval (str): 用量数据的时间粒度，单位：分钟，取值有：5：5 分钟粒度，返回指定查询时间内5分钟粒度的明细数据。
            query_type (Optional[int]): 查询类型，0：通用播放流量和短剧播放器定向流量；1：短剧播放器定向流量；2：通用播放流量。默认值为0。

        Returns:
            GetCdnUsageDataResponse: 包含 data_interval、item_list。

        Notes:
            适用账号：以微信实际开通的业务权限为准。
            调用凭据：access_token 或 authorizer_access_token。
            官方页面：https://developers.weixin.qq.com/miniprogram/dev/server/API/minidrama/usagedata/api_getcdnusagedata.html
            Markdown：https://developers.weixin.qq.com/miniprogram/dev/server/API/minidrama/usagedata/api_getcdnusagedata.md
        """
        return await self._arequest(
            "POST",
            "/wxa/sec/vod/getcdnusagedata",
            json=GetCdnUsageDataRequest(
                start_time=start_time,
                end_time=end_time,
                data_interval=data_interval,
                query_type=query_type,
            ).to_payload(),
            result_processor=response_parser(GetCdnUsageDataResponse),
        )

    @validate_request
    async def list_packages(
        self,
        status: int,
        offset: int,
        limit: int,
        *,
        query_type: Optional[int] = 0,
    ) -> ListPackagesResponse:
        """接口英文名：listPackages.

        该接口用于查询流量包详情。

        Args:
            status (int): 按流量包状态过滤，取值有：0-不过滤，1-有效的，2-无效的，3-过期的。
            offset (int): 偏移值，分页请求用。
            limit (int): 分页大小，最大值为100。
            query_type (Optional[int]): 查询类型，0：通用流量；1：定向流量。默认值为0。

        Returns:
            ListPackagesResponse: 包含 total_count、package_list。

        Notes:
            适用账号：以微信实际开通的业务权限为准。
            调用凭据：access_token 或 authorizer_access_token。
            官方页面：https://developers.weixin.qq.com/miniprogram/dev/server/API/minidrama/usagedata/api_listpackages.html
            Markdown：https://developers.weixin.qq.com/miniprogram/dev/server/API/minidrama/usagedata/api_listpackages.md
        """
        return await self._arequest(
            "POST",
            "/wxa/sec/vod/listpackages",
            json=ListPackagesRequest(
                status=status, offset=offset, limit=limit, query_type=query_type
            ).to_payload(),
            result_processor=response_parser(ListPackagesResponse),
        )
