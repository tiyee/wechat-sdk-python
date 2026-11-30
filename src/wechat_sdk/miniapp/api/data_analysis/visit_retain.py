from wechat_sdk.core.request import validate_request
from wechat_sdk.core.responses import (
    AccountResponse,
    account_response_parser,
)
from wechat_sdk.miniapp.base_api import MiniAppAPI
from wechat_sdk.miniapp.models.data_analysis.visit_retain import (
    GetDailyRetainRequest,
    GetDailyRetainResponse,
    GetMonthlyRetainRequest,
    GetMonthlyRetainResponse,
    GetWeeklyRetainRequest,
    GetWeeklyRetainResponse,
)


class VisitRetainAPI(MiniAppAPI):
    @validate_request
    def getdailyretain(
        self, begin_date: str, end_date: str
    ) -> AccountResponse[GetDailyRetainResponse]:
        """接口英文名：getDailyRetain

        该接口用于获取用户访问小程序日留存。

        :param begin_date: 开始日期。
        :type begin_date: str
        :param end_date: 结束日期，限定查询1天数据，允许设置的最大值为昨日。
        :type end_date: str
        :returns: GetDailyRetainResponse 对象，包含 ref_date、visit_uv_new、visit_uv。仅返回操作状态时为 StatusResponse。
        :rtype: AccountResponse[GetDailyRetainResponse]

        适用账号：小程序、小游戏。
        调用凭据：access_token 或 authorizer_access_token。
        支持服务通信二次加密与签名。
        官方页面：https://developers.weixin.qq.com/miniprogram/dev/server/API/data-analysis/visit-retain/api_getdailyretain.html
        Markdown：https://developers.weixin.qq.com/miniprogram/dev/server/API/data-analysis/visit-retain/api_getdailyretain.md
        """
        return self._encryptable_request(
            "POST",
            "/datacube/getweanalysisappiddailyretaininfo",
            json=GetDailyRetainRequest(
                begin_date=begin_date, end_date=end_date
            ).to_payload(),
            result_processor=account_response_parser(GetDailyRetainResponse),
        )

    @validate_request
    def getmonthlyretain(
        self, begin_date: str, end_date: str
    ) -> AccountResponse[GetMonthlyRetainResponse]:
        """接口英文名：getMonthlyRetain

        该接口用于获取用户访问小程序月留存。

        :param begin_date: 开始日期，为自然月第一天。
        :type begin_date: str
        :param end_date: 结束日期，为自然月最后一天，限定查询一个月数据。
        :type end_date: str
        :returns: GetMonthlyRetainResponse 对象，包含 ref_date、visit_uv_new、visit_uv。仅返回操作状态时为 StatusResponse。
        :rtype: AccountResponse[GetMonthlyRetainResponse]

        适用账号：小程序、小游戏。
        调用凭据：access_token 或 authorizer_access_token。
        支持服务通信二次加密与签名。
        官方页面：https://developers.weixin.qq.com/miniprogram/dev/server/API/data-analysis/visit-retain/api_getmonthlyretain.html
        Markdown：https://developers.weixin.qq.com/miniprogram/dev/server/API/data-analysis/visit-retain/api_getmonthlyretain.md
        """
        return self._encryptable_request(
            "POST",
            "/datacube/getweanalysisappidmonthlyretaininfo",
            json=GetMonthlyRetainRequest(
                begin_date=begin_date, end_date=end_date
            ).to_payload(),
            result_processor=account_response_parser(GetMonthlyRetainResponse),
        )

    @validate_request
    def getweeklyretain(
        self, begin_date: str, end_date: str
    ) -> AccountResponse[GetWeeklyRetainResponse]:
        """接口英文名：getWeeklyRetain

        该接口用于获取用户访问小程序周留存。

        :param begin_date: 开始日期，为周一日期。
        :type begin_date: str
        :param end_date: 结束日期，为周日日期，限定查询一周数据。
        :type end_date: str
        :returns: GetWeeklyRetainResponse 对象，包含 ref_date、visit_uv_new、visit_uv。仅返回操作状态时为 StatusResponse。
        :rtype: AccountResponse[GetWeeklyRetainResponse]

        适用账号：小程序、小游戏。
        调用凭据：access_token 或 authorizer_access_token。
        支持服务通信二次加密与签名。
        官方页面：https://developers.weixin.qq.com/miniprogram/dev/server/API/data-analysis/visit-retain/api_getweeklyretain.html
        Markdown：https://developers.weixin.qq.com/miniprogram/dev/server/API/data-analysis/visit-retain/api_getweeklyretain.md
        """
        return self._encryptable_request(
            "POST",
            "/datacube/getweanalysisappidweeklyretaininfo",
            json=GetWeeklyRetainRequest(
                begin_date=begin_date, end_date=end_date
            ).to_payload(),
            result_processor=account_response_parser(GetWeeklyRetainResponse),
        )
