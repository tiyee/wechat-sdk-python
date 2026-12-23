# Generated from src/miniapp/api/charge.py by tools/generate_aio_api.py.
"""小程序付费能力用量接口."""

from ...core.request import (
    parse_query,
    renamed_keywords,
    validate_request,
)
from ...core.responses import response_parser
from ..models.charge import (
    GetRecentAverageUsageParams,
    GetRecentAverageUsageResponse,
    GetUsageDetailParams,
    GetUsageDetailResponse,
)
from ._base import MiniAppAPI


class ChargeAPI(MiniAppAPI):
    """小程序付费能力用量接口."""

    @renamed_keywords(spuId="spu_id")
    @validate_request
    async def get_recent_average_usage(
        self, spu_id: str
    ) -> GetRecentAverageUsageResponse:
        """接口英文名：getRecentAverageUsage.

        该接口用于获取小程序某个付费能力的最近用量数据。

        Args:
            spu_id (str): 商品SPU ID。

        Returns:
            GetRecentAverageUsageResponse: average_data 表示最近月平均用量，经模糊化处理，非精确值。

        Notes:
            适用账号：小程序。
            调用凭据：access_token 或 authorizer_access_token。
            官方页面：https://developers.weixin.qq.com/miniprogram/dev/server/API/charge/api_getrecentaverageusage.html
            Markdown：https://developers.weixin.qq.com/miniprogram/dev/server/API/charge/api_getrecentaverageusage.md
        """
        return await self._arequest(
            "GET",
            "/wxa/charge/usage/get_recent_average",
            params=parse_query(GetRecentAverageUsageParams, {"spuId": spu_id}),
            result_processor=response_parser(GetRecentAverageUsageResponse),
        )

    @renamed_keywords(spuId="spu_id")
    @validate_request
    async def get_usage_detail(
        self, spu_id: str, offset: int, limit: int
    ) -> GetUsageDetailResponse:
        """接口英文名：getUsageDetail.

        该接口用于查询购买资源包的用量情况。

        Args:
            spu_id (str): 商品SPU ID。
            offset (int): 分页偏移量，从0开始。
            limit (int): 每页个数，最大20。

        Returns:
            GetUsageDetailResponse: 包含 effective_use、effective_all、all、start_service_time 等字段。

        Notes:
            适用账号：小程序。
            调用凭据：access_token 或 authorizer_access_token。
            官方页面：https://developers.weixin.qq.com/miniprogram/dev/server/API/charge/api_getusagedetail.html
            Markdown：https://developers.weixin.qq.com/miniprogram/dev/server/API/charge/api_getusagedetail.md
        """
        return await self._arequest(
            "GET",
            "/wxa/charge/usage/get",
            params=parse_query(
                GetUsageDetailParams,
                {"spuId": spu_id, "offset": offset, "limit": limit},
            ),
            result_processor=response_parser(GetUsageDetailResponse),
        )
