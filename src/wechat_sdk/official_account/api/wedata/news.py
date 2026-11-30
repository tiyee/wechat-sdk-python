"""微信公众号 wedata/news 接口。"""

from wechat_sdk.core.request import validate_request
from wechat_sdk.core.responses import (
    AccountResponse,
    account_response_parser,
)
from wechat_sdk.official_account.models.wedata.news import (
    GetArticlereadRequest,
    GetArticlereadResponse,
    GetArticleShareRequest,
    GetArticleShareResponse,
    GetArticleSummaryRequest,
    GetArticleSummaryResponse,
    GetArticleTotalDetailRequest,
    GetArticleTotalDetailResponse,
    GetArticleTotalRequest,
    GetArticleTotalResponse,
    GetBizSummaryRequest,
    GetBizSummaryResponse,
    GetUserreadhourRequest,
    GetUserreadhourResponse,
    GetUserreadRequest,
    GetUserreadResponse,
    GetUserShareHourRequest,
    GetUserShareHourResponse,
    GetUserShareRequest,
    GetUserShareResponse,
)

from ...base_api import OfficialAccountAPI


class NewsAPI(OfficialAccountAPI):
    @validate_request
    def getarticleread(
        self, begin_date: str, end_date: str
    ) -> AccountResponse[GetArticlereadResponse]:
        """接口英文名：getarticleread

        该接口用于获取指定日期内被阅读过的已发表内容的阅读指标。

        :param begin_date: 起始日期(YYYY-MM-DD)。
        :type begin_date: str
        :param end_date: 结束日期(最大值为昨日)。
        :type end_date: str
        :returns: GetArticlereadResponse 对象，包含 list、is_delay。仅返回操作状态时为 StatusResponse。
        :rtype: AccountResponse[GetArticlereadResponse]

        适用账号：公众号（仅认证）、服务号（仅认证）。
        官方页面：https://developers.weixin.qq.com/doc/subscription/api/wedata/news/api_getarticleread.html
        Markdown：https://developers.weixin.qq.com/doc/subscription/api/wedata/news/api_getarticleread.md
        服务号页面：https://developers.weixin.qq.com/doc/service/api/wedata/news/api_getarticleread.html
        服务号 Markdown：https://developers.weixin.qq.com/doc/service/api/wedata/news/api_getarticleread.md
        """
        return self._request(
            "POST",
            "/datacube/getarticleread",
            json=GetArticlereadRequest(
                begin_date=begin_date, end_date=end_date
            ).to_payload(),
            result_processor=account_response_parser(GetArticlereadResponse),
        )

    @validate_request
    def getarticleshare(
        self, begin_date: str, end_date: str
    ) -> AccountResponse[GetArticleShareResponse]:
        """接口英文名：getarticleshare

        该接口用于获取指定日期内被分享过的已发表内容的分享指标。

        :param begin_date: 起始日期(YYYY-MM-DD)。
        :type begin_date: str
        :param end_date: 结束日期(最大值为昨日)。
        :type end_date: str
        :returns: GetArticleShareResponse 对象，包含 list、is_delay。仅返回操作状态时为 StatusResponse。
        :rtype: AccountResponse[GetArticleShareResponse]

        适用账号：公众号（仅认证）、服务号（仅认证）。
        官方页面：https://developers.weixin.qq.com/doc/subscription/api/wedata/news/api_getarticleshare.html
        Markdown：https://developers.weixin.qq.com/doc/subscription/api/wedata/news/api_getarticleshare.md
        服务号页面：https://developers.weixin.qq.com/doc/service/api/wedata/news/api_getarticleshare.html
        服务号 Markdown：https://developers.weixin.qq.com/doc/service/api/wedata/news/api_getarticleshare.md
        """
        return self._request(
            "POST",
            "/datacube/getarticleshare",
            json=GetArticleShareRequest(
                begin_date=begin_date, end_date=end_date
            ).to_payload(),
            result_processor=account_response_parser(GetArticleShareResponse),
        )

    @validate_request
    def getarticlesummary(
        self, begin_date: str, end_date: str
    ) -> AccountResponse[GetArticleSummaryResponse]:
        """接口英文名：getarticlesummary

        该接口用于查询指定日期被阅读过的群发文章在当天的阅读数据。

        :param begin_date: 起始日期(YYYY-MM-DD)。
        :type begin_date: str
        :param end_date: 结束日期(最大值为昨日)。
        :type end_date: str
        :returns: GetArticleSummaryResponse 对象中的 list 表示该日期内所有被阅读过的文章（仅包括群发的文章）数据。仅返回操作状态时为 StatusResponse。
        :rtype: AccountResponse[GetArticleSummaryResponse]

        适用账号：公众号（仅认证）、服务号（仅认证）。
        已停止维护。对应指标请参考 getbizsummary。
        官方页面：https://developers.weixin.qq.com/doc/subscription/api/wedata/news/api_getarticlesummary.html
        Markdown：https://developers.weixin.qq.com/doc/subscription/api/wedata/news/api_getarticlesummary.md
        服务号页面：https://developers.weixin.qq.com/doc/service/api/wedata/news/api_getarticlesummary.html
        服务号 Markdown：https://developers.weixin.qq.com/doc/service/api/wedata/news/api_getarticlesummary.md
        """
        return self._request(
            "POST",
            "/datacube/getarticlesummary",
            json=GetArticleSummaryRequest(
                begin_date=begin_date, end_date=end_date
            ).to_payload(),
            result_processor=account_response_parser(GetArticleSummaryResponse),
        )

    @validate_request
    def getarticletotal(
        self, begin_date: str, end_date: str
    ) -> AccountResponse[GetArticleTotalResponse]:
        """接口英文名：getarticletotal

        该接口用于查询群发文章自群发之日起的累计统计数据。

        :param begin_date: 起始日期(YYYY-MM-DD)。
        :type begin_date: str
        :param end_date: 结束日期(最大值为昨日)。
        :type end_date: str
        :returns: GetArticleTotalResponse 对象。list 属性可为 GetArticleTotalList 对象的列表，缺省为 None。仅返回操作状态时为 StatusResponse。
            每项可读取 stat_date、target_user、int_page_read_user（图文页（点击群发图文卡片进入的页面）的阅读人数）、int_page_read_count（图文页的阅读次数）。
        :rtype: AccountResponse[GetArticleTotalResponse]

        适用账号：公众号（仅认证）、服务号（仅认证）。
        已停止维护。对应指标请参考 getarticletotaldetail。
        官方页面：https://developers.weixin.qq.com/doc/subscription/api/wedata/news/api_getarticletotal.html
        Markdown：https://developers.weixin.qq.com/doc/subscription/api/wedata/news/api_getarticletotal.md
        服务号页面：https://developers.weixin.qq.com/doc/service/api/wedata/news/api_getarticletotal.html
        服务号 Markdown：https://developers.weixin.qq.com/doc/service/api/wedata/news/api_getarticletotal.md
        """
        return self._request(
            "POST",
            "/datacube/getarticletotal",
            json=GetArticleTotalRequest(
                begin_date=begin_date, end_date=end_date
            ).to_payload(),
            result_processor=account_response_parser(GetArticleTotalResponse),
        )

    @validate_request
    def getarticletotaldetail(
        self, begin_date: str, end_date: str
    ) -> AccountResponse[GetArticleTotalDetailResponse]:
        """接口英文名：getarticletotaldetail

        该接口用于查询指定日期范围内发表的各篇内容的详细统计数据。

        :param begin_date: 起始日期(YYYY-MM-DD)。
        :type begin_date: str
        :param end_date: 结束日期(最大值为昨日)。
        :type end_date: str
        :returns: GetArticleTotalDetailResponse 对象，包含 list、is_delay。仅返回操作状态时为 StatusResponse。
        :rtype: AccountResponse[GetArticleTotalDetailResponse]

        适用账号：公众号（仅认证）、服务号（仅认证）。
        官方页面：https://developers.weixin.qq.com/doc/subscription/api/wedata/news/api_getarticletotaldetail.html
        Markdown：https://developers.weixin.qq.com/doc/subscription/api/wedata/news/api_getarticletotaldetail.md
        服务号页面：https://developers.weixin.qq.com/doc/service/api/wedata/news/api_getarticletotaldetail.html
        服务号 Markdown：https://developers.weixin.qq.com/doc/service/api/wedata/news/api_getarticletotaldetail.md
        """
        return self._request(
            "POST",
            "/datacube/getarticletotaldetail",
            json=GetArticleTotalDetailRequest(
                begin_date=begin_date, end_date=end_date
            ).to_payload(),
            result_processor=account_response_parser(GetArticleTotalDetailResponse),
        )

    @validate_request
    def getbizsummary(
        self, begin_date: str, end_date: str
    ) -> AccountResponse[GetBizSummaryResponse]:
        """接口英文名：getbizsummary

        该接口用于获取指定日期范围内账号发表内容的汇总指标。

        :param begin_date: 起始日期(YYYY-MM-DD)。
        :type begin_date: str
        :param end_date: 结束日期(最大值为昨日)。
        :type end_date: str
        :returns: GetBizSummaryResponse 对象，包含 list、is_delay。仅返回操作状态时为 StatusResponse。
        :rtype: AccountResponse[GetBizSummaryResponse]

        适用账号：公众号（仅认证）、服务号（仅认证）。
        官方页面：https://developers.weixin.qq.com/doc/subscription/api/wedata/news/api_getbizsummary.html
        Markdown：https://developers.weixin.qq.com/doc/subscription/api/wedata/news/api_getbizsummary.md
        服务号页面：https://developers.weixin.qq.com/doc/service/api/wedata/news/api_getbizsummary.html
        服务号 Markdown：https://developers.weixin.qq.com/doc/service/api/wedata/news/api_getbizsummary.md
        """
        return self._request(
            "POST",
            "/datacube/getbizsummary",
            json=GetBizSummaryRequest(
                begin_date=begin_date, end_date=end_date
            ).to_payload(),
            result_processor=account_response_parser(GetBizSummaryResponse),
        )

    @validate_request
    def getuserread(
        self, begin_date: str, end_date: str
    ) -> AccountResponse[GetUserreadResponse]:
        """接口英文名：getuserread

        该接口用于查询图文消息的阅读人数、次数等概况数据。

        :param begin_date: 起始日期(YYYY-MM-DD)。
        :type begin_date: str
        :param end_date: 结束日期(最大值为昨日)。
        :type end_date: str
        :returns: GetUserreadResponse 对象。list 属性可为 GetUserreadList 对象的列表，缺省为 None。仅返回操作状态时为 StatusResponse。
            每项可读取 ref_date（数据的日期，需在begin_date和end_date之间）、user_source（用户从哪里进入来阅读该图文）、int_page_read_user（图文页（点击群发图文卡片进入的页面）的阅读人数）、int_page_read_count（图文页的阅读次数）。
        :rtype: AccountResponse[GetUserreadResponse]

        适用账号：公众号（仅认证）、服务号（仅认证）。
        已停止维护。对应指标请参考 getarticleread。
        官方页面：https://developers.weixin.qq.com/doc/subscription/api/wedata/news/api_getuserread.html
        Markdown：https://developers.weixin.qq.com/doc/subscription/api/wedata/news/api_getuserread.md
        服务号页面：https://developers.weixin.qq.com/doc/service/api/wedata/news/api_getuserread.html
        服务号 Markdown：https://developers.weixin.qq.com/doc/service/api/wedata/news/api_getuserread.md
        """
        return self._request(
            "POST",
            "/datacube/getuserread",
            json=GetUserreadRequest(
                begin_date=begin_date, end_date=end_date
            ).to_payload(),
            result_processor=account_response_parser(GetUserreadResponse),
        )

    @validate_request
    def getuserreadhour(
        self, begin_date: str, end_date: str
    ) -> AccountResponse[GetUserreadhourResponse]:
        """接口英文名：getuserreadhour

        该接口用于按小时查询图文消息的阅读数据。

        :param begin_date: 起始日期(YYYY-MM-DD)。
        :type begin_date: str
        :param end_date: 结束日期(最大值为昨日)。
        :type end_date: str
        :returns: GetUserreadhourResponse 对象。list 属性可为 GetUserreadhourList 对象的列表，缺省为 None。仅返回操作状态时为 StatusResponse。
            每项可读取 ref_date（数据的日期，需在begin_date和end_date之间）、ref_hour（数据小时）、user_source（用户从哪里进入来阅读该图文）、int_page_read_user（图文页（点击群发图文卡片进入的页面）的阅读人数）。
        :rtype: AccountResponse[GetUserreadhourResponse]

        适用账号：公众号（仅认证）、服务号（仅认证）。
        已停止维护。对应指标请参考 getarticleread（新接口按日统计）。
        官方页面：https://developers.weixin.qq.com/doc/subscription/api/wedata/news/api_getuserreadhour.html
        Markdown：https://developers.weixin.qq.com/doc/subscription/api/wedata/news/api_getuserreadhour.md
        服务号页面：https://developers.weixin.qq.com/doc/service/api/wedata/news/api_getuserreadhour.html
        服务号 Markdown：https://developers.weixin.qq.com/doc/service/api/wedata/news/api_getuserreadhour.md
        """
        return self._request(
            "POST",
            "/datacube/getuserreadhour",
            json=GetUserreadhourRequest(
                begin_date=begin_date, end_date=end_date
            ).to_payload(),
            result_processor=account_response_parser(GetUserreadhourResponse),
        )

    @validate_request
    def getusershare(
        self, begin_date: str, end_date: str
    ) -> AccountResponse[GetUserShareResponse]:
        """接口英文名：getusershare

        该接口用于查询图文消息的分享人数、次数等概况数据。

        :param begin_date: 起始日期(YYYY-MM-DD)。
        :type begin_date: str
        :param end_date: 结束日期(最大值为昨日)。
        :type end_date: str
        :returns: GetUserShareResponse 对象。list 属性可为 GetUserShareList 对象的列表，缺省为 None。仅返回操作状态时为 StatusResponse。
            每项可读取 ref_date（数据的日期，需在begin_date和end_date之间）、share_user（分享的人数）、share_count（分享的次数）、share_scene（分享的场景 1代表好友转发 2代表朋友圈 255代表其他）。
        :rtype: AccountResponse[GetUserShareResponse]

        适用账号：公众号（仅认证）、服务号（仅认证）。
        已停止维护。对应指标请参考 getarticleshare。
        官方页面：https://developers.weixin.qq.com/doc/subscription/api/wedata/news/api_getusershare.html
        Markdown：https://developers.weixin.qq.com/doc/subscription/api/wedata/news/api_getusershare.md
        服务号页面：https://developers.weixin.qq.com/doc/service/api/wedata/news/api_getusershare.html
        服务号 Markdown：https://developers.weixin.qq.com/doc/service/api/wedata/news/api_getusershare.md
        """
        return self._request(
            "POST",
            "/datacube/getusershare",
            json=GetUserShareRequest(
                begin_date=begin_date, end_date=end_date
            ).to_payload(),
            result_processor=account_response_parser(GetUserShareResponse),
        )

    @validate_request
    def getusersharehour(
        self, begin_date: str, end_date: str
    ) -> AccountResponse[GetUserShareHourResponse]:
        """接口英文名：getusersharehour

        该接口用于按小时查询图文消息的分享转发数据。

        :param begin_date: 起始日期(YYYY-MM-DD)。
        :type begin_date: str
        :param end_date: 结束日期(最大值为昨日)。
        :type end_date: str
        :returns: GetUserShareHourResponse 对象。list 属性可为 GetUserShareHourList 对象的列表，缺省为 None。仅返回操作状态时为 StatusResponse。
            每项可读取 ref_date（数据的日期，需在begin_date和end_date之间）、ref_hour（数据小时）、share_user（分享的人数）、share_count（分享的次数）。
        :rtype: AccountResponse[GetUserShareHourResponse]

        适用账号：公众号（仅认证）、服务号（仅认证）。
        已停止维护。对应指标请参考 getarticleshare（新接口按日统计）。
        官方页面：https://developers.weixin.qq.com/doc/subscription/api/wedata/news/api_getusersharehour.html
        Markdown：https://developers.weixin.qq.com/doc/subscription/api/wedata/news/api_getusersharehour.md
        服务号页面：https://developers.weixin.qq.com/doc/service/api/wedata/news/api_getusersharehour.html
        服务号 Markdown：https://developers.weixin.qq.com/doc/service/api/wedata/news/api_getusersharehour.md
        """
        return self._request(
            "POST",
            "/datacube/getusersharehour",
            json=GetUserShareHourRequest(
                begin_date=begin_date, end_date=end_date
            ).to_payload(),
            result_processor=account_response_parser(GetUserShareHourResponse),
        )
