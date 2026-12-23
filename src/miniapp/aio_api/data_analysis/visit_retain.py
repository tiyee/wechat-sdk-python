# Generated from src/miniapp/api/data_analysis/visit_retain.py by tools/generate_aio_api.py.
"""小程序数据分析访问留存接口."""

from ....core.request import validate_request
from ....core.responses import response_parser
from ...models.data_analysis.visit_retain import (
    GetDailyRetainRequest,
    GetDailyRetainResponse,
    GetMonthlyRetainRequest,
    GetMonthlyRetainResponse,
    GetWeeklyRetainRequest,
    GetWeeklyRetainResponse,
)
from .._base import MiniAppAPI


class VisitRetainAPI(MiniAppAPI):
    """小程序数据分析访问留存接口."""

    @validate_request
    async def get_daily_retain(
        self, begin_date: str, end_date: str
    ) -> GetDailyRetainResponse:
        """接口英文名：getDailyRetain.

        该接口用于获取用户访问小程序日留存。

        Args:
            begin_date (str): 开始日期。
            end_date (str): 结束日期，限定查询1天数据，允许设置的最大值为昨日。

        Returns:
            GetDailyRetainResponse: 包含 ref_date、visit_uv_new、visit_uv。

        Notes:
            适用账号：小程序、小游戏。
            调用凭据：access_token 或 authorizer_access_token。
            支持服务通信二次加密与签名。
            官方页面：https://developers.weixin.qq.com/miniprogram/dev/server/API/data-analysis/visit-retain/api_getdailyretain.html
            Markdown：https://developers.weixin.qq.com/miniprogram/dev/server/API/data-analysis/visit-retain/api_getdailyretain.md
        """
        return await self._encryptable_request(
            "POST",
            "/datacube/getweanalysisappiddailyretaininfo",
            json=GetDailyRetainRequest(
                begin_date=begin_date, end_date=end_date
            ).to_payload(),
            result_processor=response_parser(GetDailyRetainResponse),
        )

    @validate_request
    async def get_monthly_retain(
        self, begin_date: str, end_date: str
    ) -> GetMonthlyRetainResponse:
        """接口英文名：getMonthlyRetain.

        该接口用于获取用户访问小程序月留存。

        Args:
            begin_date (str): 开始日期，为自然月第一天。
            end_date (str): 结束日期，为自然月最后一天，限定查询一个月数据。

        Returns:
            GetMonthlyRetainResponse: 包含 ref_date、visit_uv_new、visit_uv。

        Notes:
            适用账号：小程序、小游戏。
            调用凭据：access_token 或 authorizer_access_token。
            支持服务通信二次加密与签名。
            官方页面：https://developers.weixin.qq.com/miniprogram/dev/server/API/data-analysis/visit-retain/api_getmonthlyretain.html
            Markdown：https://developers.weixin.qq.com/miniprogram/dev/server/API/data-analysis/visit-retain/api_getmonthlyretain.md
        """
        return await self._encryptable_request(
            "POST",
            "/datacube/getweanalysisappidmonthlyretaininfo",
            json=GetMonthlyRetainRequest(
                begin_date=begin_date, end_date=end_date
            ).to_payload(),
            result_processor=response_parser(GetMonthlyRetainResponse),
        )

    @validate_request
    async def get_weekly_retain(
        self, begin_date: str, end_date: str
    ) -> GetWeeklyRetainResponse:
        """接口英文名：getWeeklyRetain.

        该接口用于获取用户访问小程序周留存。

        Args:
            begin_date (str): 开始日期，为周一日期。
            end_date (str): 结束日期，为周日日期，限定查询一周数据。

        Returns:
            GetWeeklyRetainResponse: 包含 ref_date、visit_uv_new、visit_uv。

        Notes:
            适用账号：小程序、小游戏。
            调用凭据：access_token 或 authorizer_access_token。
            支持服务通信二次加密与签名。
            官方页面：https://developers.weixin.qq.com/miniprogram/dev/server/API/data-analysis/visit-retain/api_getweeklyretain.html
            Markdown：https://developers.weixin.qq.com/miniprogram/dev/server/API/data-analysis/visit-retain/api_getweeklyretain.md
        """
        return await self._encryptable_request(
            "POST",
            "/datacube/getweanalysisappidweeklyretaininfo",
            json=GetWeeklyRetainRequest(
                begin_date=begin_date, end_date=end_date
            ).to_payload(),
            result_processor=response_parser(GetWeeklyRetainResponse),
        )
