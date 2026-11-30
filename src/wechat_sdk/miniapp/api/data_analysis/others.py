from typing import List

from wechat_sdk.core.request import JSON, validate_request
from wechat_sdk.core.responses import (
    AccountResponse,
    account_response_parser,
)
from wechat_sdk.miniapp.base_api import MiniAppAPI
from wechat_sdk.miniapp.models.data_analysis.others import (
    GetDailySummaryRequest,
    GetDailySummaryResponse,
    GetPerformanceDataRequest,
    GetPerformanceDataResponse,
    GetUserPortraitRequest,
    GetUserPortraitResponse,
    GetVisitDistributionRequest,
    GetVisitDistributionResponse,
    GetVisitPageRequest,
    GetVisitPageResponse,
)


class OthersAPI(MiniAppAPI):
    @validate_request
    def getdailysummary(
        self, begin_date: str, end_date: str
    ) -> AccountResponse[GetDailySummaryResponse]:
        """接口英文名：getDailySummary

        该接口用于获取用户访问小程序数据概况。

        :param begin_date: 开始日期。
        :type begin_date: str
        :param end_date: 结束日期，限定查询1天数据，允许设置的最大值为昨日。
        :type end_date: str
        :returns: GetDailySummaryResponse 对象。list 属性可为 GetDailySummaryList 对象的列表，缺省为 None。仅返回操作状态时为 StatusResponse。
            每项可读取 ref_date（日期，格式为 yyyymmdd）、visit_total（累计用户数）、share_pv（转发次数）、share_uv（转发人数）。
        :rtype: AccountResponse[GetDailySummaryResponse]

        适用账号：小程序、小游戏。
        调用凭据：access_token 或 authorizer_access_token。
        支持服务通信二次加密与签名。
        官方页面：https://developers.weixin.qq.com/miniprogram/dev/server/API/data-analysis/others/api_getdailysummary.html
        Markdown：https://developers.weixin.qq.com/miniprogram/dev/server/API/data-analysis/others/api_getdailysummary.md
        """
        return self._encryptable_request(
            "POST",
            "/datacube/getweanalysisappiddailysummarytrend",
            json=GetDailySummaryRequest(
                begin_date=begin_date, end_date=end_date
            ).to_payload(),
            result_processor=account_response_parser(GetDailySummaryResponse),
        )

    @validate_request
    def getperformancedata(
        self, module: int, time: JSON, params: List[JSON]
    ) -> AccountResponse[GetPerformanceDataResponse]:
        """接口英文名：getPerformanceData

        该接口用于获取小程序性能数据。

        :param module: 查询数据的类型。
        :type module: int
        :param time: 开始和结束日期的时间戳，时间跨度不能超过30天。

            - begin_timestamp（数值，开始日期时间戳）
            - end_timestamp（数值，结束日期时间戳）

        :type time: JSON
        :param params: 查询条件，比如机型，网络类型等等。
            每个元素使用以下字段。

            - field（str，查询条件）
            - value（str，查询条件值）

        :type params: List[JSON]
        :returns: GetPerformanceDataResponse 对象，业务结果位于 data，其中的字段有 body。仅返回操作状态时为 StatusResponse。
        :rtype: AccountResponse[GetPerformanceDataResponse]

        适用账号：小程序、小游戏。
        调用凭据：access_token 或 authorizer_access_token。
        支持服务通信二次加密与签名。
        官方页面：https://developers.weixin.qq.com/miniprogram/dev/server/API/data-analysis/others/api_getperformancedata.html
        Markdown：https://developers.weixin.qq.com/miniprogram/dev/server/API/data-analysis/others/api_getperformancedata.md
        """
        return self._encryptable_request(
            "POST",
            "/wxa/business/performance/boot",
            json=GetPerformanceDataRequest(
                module=module, time=time, params=params
            ).to_payload(),
            result_processor=account_response_parser(GetPerformanceDataResponse),
        )

    @validate_request
    def getuserportrait(
        self, begin_date: str, end_date: str
    ) -> AccountResponse[GetUserPortraitResponse]:
        """接口英文名：getUserPortrait

        该接口用于获取小程序用户画像分布。

        :param begin_date: 开始日期。
        :type begin_date: str
        :param end_date: 结束日期，开始日期与结束日期相差的天数限定为0/6/29，分别表示查询最近1/7/30天数据，允许设置的最大值为昨日。
        :type end_date: str
        :returns: GetUserPortraitResponse 对象，包含 ref_date、visit_uv_new、visit_uv。仅返回操作状态时为 StatusResponse。
        :rtype: AccountResponse[GetUserPortraitResponse]

        适用账号：小程序、小游戏。
        调用凭据：access_token 或 authorizer_access_token。
        支持服务通信二次加密与签名。
        官方页面：https://developers.weixin.qq.com/miniprogram/dev/server/API/data-analysis/others/api_getuserportrait.html
        Markdown：https://developers.weixin.qq.com/miniprogram/dev/server/API/data-analysis/others/api_getuserportrait.md
        """
        return self._encryptable_request(
            "POST",
            "/datacube/getweanalysisappiduserportrait",
            json=GetUserPortraitRequest(
                begin_date=begin_date, end_date=end_date
            ).to_payload(),
            result_processor=account_response_parser(GetUserPortraitResponse),
        )

    @validate_request
    def getvisitdistribution(
        self, begin_date: str, end_date: str
    ) -> AccountResponse[GetVisitDistributionResponse]:
        """接口英文名：getVisitDistribution

        该接口用于获取用户小程序访问分布数据。

        :param begin_date: 开始日期。
        :type begin_date: str
        :param end_date: 结束日期，限定查询 1 天数据，允许设置的最大值为昨日。
        :type end_date: str
        :returns: GetVisitDistributionResponse 对象，包含 ref_date、list。仅返回操作状态时为 StatusResponse。
        :rtype: AccountResponse[GetVisitDistributionResponse]

        适用账号：小程序、小游戏。
        调用凭据：access_token 或 authorizer_access_token。
        支持服务通信二次加密与签名。
        官方页面：https://developers.weixin.qq.com/miniprogram/dev/server/API/data-analysis/others/api_getvisitdistribution.html
        Markdown：https://developers.weixin.qq.com/miniprogram/dev/server/API/data-analysis/others/api_getvisitdistribution.md
        """
        return self._encryptable_request(
            "POST",
            "/datacube/getweanalysisappidvisitdistribution",
            json=GetVisitDistributionRequest(
                begin_date=begin_date, end_date=end_date
            ).to_payload(),
            result_processor=account_response_parser(GetVisitDistributionResponse),
        )

    @validate_request
    def getvisitpage(
        self, begin_date: str, end_date: str
    ) -> AccountResponse[GetVisitPageResponse]:
        """接口英文名：getVisitPage

        该接口用于获取访问页面数据。

        :param begin_date: 开始日期。
        :type begin_date: str
        :param end_date: 结束日期，限定查询1天数据，允许设置的最大值为昨日。
        :type end_date: str
        :returns: GetVisitPageResponse 对象，包含 ref_date、list。仅返回操作状态时为 StatusResponse。
        :rtype: AccountResponse[GetVisitPageResponse]

        适用账号：小程序、小游戏。
        调用凭据：access_token 或 authorizer_access_token。
        支持服务通信二次加密与签名。
        官方页面：https://developers.weixin.qq.com/miniprogram/dev/server/API/data-analysis/others/api_getvisitpage.html
        Markdown：https://developers.weixin.qq.com/miniprogram/dev/server/API/data-analysis/others/api_getvisitpage.md
        """
        return self._encryptable_request(
            "POST",
            "/datacube/getweanalysisappidvisitpage",
            json=GetVisitPageRequest(
                begin_date=begin_date, end_date=end_date
            ).to_payload(),
            result_processor=account_response_parser(GetVisitPageResponse),
        )
