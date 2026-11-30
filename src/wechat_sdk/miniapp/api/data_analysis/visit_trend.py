from wechat_sdk.core.request import validate_request
from wechat_sdk.core.responses import (
    AccountResponse,
    account_response_parser,
)
from wechat_sdk.miniapp.base_api import MiniAppAPI
from wechat_sdk.miniapp.models.data_analysis.visit_trend import (
    GetDailyVisitTrendRequest,
    GetDailyVisitTrendResponse,
    GetMonthlyVisitTrendRequest,
    GetMonthlyVisitTrendResponse,
    GetWeeklyVisitTrendRequest,
    GetWeeklyVisitTrendResponse,
)


class VisitTrendAPI(MiniAppAPI):
    @validate_request
    def getdailyvisittrend(
        self, begin_date: str, end_date: str
    ) -> AccountResponse[GetDailyVisitTrendResponse]:
        """接口英文名：getDailyVisitTrend

        该接口用于获取用户访问小程序数据日趋势。

        :param begin_date: 开始日期。
        :type begin_date: str
        :param end_date: 结束日期，限定查询1天数据，允许设置的最大值为昨日。
        :type end_date: str
        :returns: GetDailyVisitTrendResponse 对象。list 属性可为 GetDailyVisitTrendList 对象的列表，缺省为 None。仅返回操作状态时为 StatusResponse。
            每项可读取 ref_date（日期，格式为 yyyymmdd）、session_cnt（打开次数）、visit_pv（访问次数）、visit_uv（访问人数）。
        :rtype: AccountResponse[GetDailyVisitTrendResponse]

        适用账号：小程序、小游戏。
        调用凭据：access_token 或 authorizer_access_token。
        支持服务通信二次加密与签名。
        官方页面：https://developers.weixin.qq.com/miniprogram/dev/server/API/data-analysis/visit-trend/api_getdailyvisittrend.html
        Markdown：https://developers.weixin.qq.com/miniprogram/dev/server/API/data-analysis/visit-trend/api_getdailyvisittrend.md
        """
        return self._encryptable_request(
            "POST",
            "/datacube/getweanalysisappiddailyvisittrend",
            json=GetDailyVisitTrendRequest(
                begin_date=begin_date, end_date=end_date
            ).to_payload(),
            result_processor=account_response_parser(GetDailyVisitTrendResponse),
        )

    @validate_request
    def getmonthlyvisittrend(
        self, begin_date: str, end_date: str
    ) -> AccountResponse[GetMonthlyVisitTrendResponse]:
        """接口英文名：getMonthlyVisitTrend

        该接口用于获取用户访问小程序数据月趋势。

        :param begin_date: 开始日期，为自然月第一天。
        :type begin_date: str
        :param end_date: 结束日期，为自然月最后一天，限定查询一个月的数据。
        :type end_date: str
        :returns: GetMonthlyVisitTrendResponse 对象。list 属性可为 GetDailyVisitTrendList 对象的列表，缺省为 None。仅返回操作状态时为 StatusResponse。
            每项可读取 ref_date（日期，格式为 yyyymmdd）、session_cnt（打开次数）、visit_pv（访问次数）、visit_uv（访问人数）。
        :rtype: AccountResponse[GetMonthlyVisitTrendResponse]

        适用账号：小程序、小游戏。
        调用凭据：access_token 或 authorizer_access_token。
        支持服务通信二次加密与签名。
        官方页面：https://developers.weixin.qq.com/miniprogram/dev/server/API/data-analysis/visit-trend/api_getmonthlyvisittrend.html
        Markdown：https://developers.weixin.qq.com/miniprogram/dev/server/API/data-analysis/visit-trend/api_getmonthlyvisittrend.md
        """
        return self._encryptable_request(
            "POST",
            "/datacube/getweanalysisappidmonthlyvisittrend",
            json=GetMonthlyVisitTrendRequest(
                begin_date=begin_date, end_date=end_date
            ).to_payload(),
            result_processor=account_response_parser(GetMonthlyVisitTrendResponse),
        )

    @validate_request
    def getweeklyvisittrend(
        self, begin_date: str, end_date: str
    ) -> AccountResponse[GetWeeklyVisitTrendResponse]:
        """接口英文名：getWeeklyVisitTrend

        该接口用于获取用户访问小程序数据周趋势。

        :param begin_date: 开始日期，为周一日期。
        :type begin_date: str
        :param end_date: 结束日期，为周日日期，限定查询一周数据。
        :type end_date: str
        :returns: GetWeeklyVisitTrendResponse 对象。list 属性可为 GetDailyVisitTrendList 对象的列表，缺省为 None。仅返回操作状态时为 StatusResponse。
            每项可读取 ref_date（日期，格式为 yyyymmdd）、session_cnt（打开次数）、visit_pv（访问次数）、visit_uv（访问人数）。
        :rtype: AccountResponse[GetWeeklyVisitTrendResponse]

        适用账号：小程序、小游戏。
        调用凭据：access_token 或 authorizer_access_token。
        支持服务通信二次加密与签名。
        官方页面：https://developers.weixin.qq.com/miniprogram/dev/server/API/data-analysis/visit-trend/api_getweeklyvisittrend.html
        Markdown：https://developers.weixin.qq.com/miniprogram/dev/server/API/data-analysis/visit-trend/api_getweeklyvisittrend.md
        """
        return self._encryptable_request(
            "POST",
            "/datacube/getweanalysisappidweeklyvisittrend",
            json=GetWeeklyVisitTrendRequest(
                begin_date=begin_date, end_date=end_date
            ).to_payload(),
            result_processor=account_response_parser(GetWeeklyVisitTrendResponse),
        )
