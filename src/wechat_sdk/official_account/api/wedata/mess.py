"""微信公众号 wedata/mess 接口。"""

from wechat_sdk.core.request import validate_request
from wechat_sdk.core.responses import (
    AccountResponse,
    account_response_parser,
)
from wechat_sdk.official_account.models.wedata.mess import (
    GetUpstreammsgdistmonthRequest,
    GetUpstreammsgdistmonthResponse,
    GetUpstreammsgdistRequest,
    GetUpstreammsgdistResponse,
    GetUpstreammsgdistweekRequest,
    GetUpstreammsgdistweekResponse,
    GetUpstreammsghourRequest,
    GetUpstreammsghourResponse,
    GetUpstreammsgmonthRequest,
    GetUpstreammsgmonthResponse,
    GetUpstreammsgRequest,
    GetUpstreammsgResponse,
    GetUpstreammsgweekRequest,
    GetUpstreammsgweekResponse,
)

from ...base_api import OfficialAccountAPI


class MessAPI(OfficialAccountAPI):
    @validate_request
    def getupstreammsg(
        self, begin_date: str, end_date: str
    ) -> AccountResponse[GetUpstreammsgResponse]:
        """接口英文名：getupstreammsg

        该接口用于按天查询用户向账号发送的消息数量和发送人数。

        :param begin_date: 起始日期(格式: yyyy-MM-dd)，与end_date差值小于7天。
        :type begin_date: str
        :param end_date: 结束日期(最大值为昨日)。
        :type end_date: str
        :returns: GetUpstreammsgResponse 对象。list 属性可为 GetUpstreammsgList 对象的列表，缺省为 None。仅返回操作状态时为 StatusResponse。
            每项可读取 ref_date（数据的日期，需在begin_date和end_date之间）、msg_type、msg_user（上行发送了（向公众号发送了）消息的用户数）、msg_count（上行发送了消息的消息总数）。
        :rtype: AccountResponse[GetUpstreammsgResponse]

        适用账号：公众号（仅认证）、服务号（仅认证）。
        官方页面：https://developers.weixin.qq.com/doc/subscription/api/wedata/mess/api_getupstreammsg.html
        Markdown：https://developers.weixin.qq.com/doc/subscription/api/wedata/mess/api_getupstreammsg.md
        服务号页面：https://developers.weixin.qq.com/doc/service/api/wedata/mess/api_getupstreammsg.html
        服务号 Markdown：https://developers.weixin.qq.com/doc/service/api/wedata/mess/api_getupstreammsg.md
        """
        return self._request(
            "POST",
            "/datacube/getupstreammsg",
            json=GetUpstreammsgRequest(
                begin_date=begin_date, end_date=end_date
            ).to_payload(),
            result_processor=account_response_parser(GetUpstreammsgResponse),
        )

    @validate_request
    def getupstreammsgdist(
        self, begin_date: str, end_date: str
    ) -> AccountResponse[GetUpstreammsgdistResponse]:
        """接口英文名：getupstreammsgdist

        该接口用于按用户每日发送消息的次数区间统计人数分布。

        :param begin_date: 起始日期(格式: yyyy-MM-dd)，跨度不超过15天。
        :type begin_date: str
        :param end_date: 结束日期。
        :type end_date: str
        :returns: GetUpstreammsgdistResponse 对象。list 属性可为 GetUpstreammsgdistList 对象或其列表，缺省为 None。仅返回操作状态时为 StatusResponse。
            每项可读取 ref_date（数据的日期，需在begin_date和end_date之间）、count_interval、msg_user（上行发送了（向公众号发送了）消息的用户数）。
        :rtype: AccountResponse[GetUpstreammsgdistResponse]

        适用账号：公众号（仅认证）、服务号（仅认证）。
        官方页面：https://developers.weixin.qq.com/doc/subscription/api/wedata/mess/api_getupstreammsgdist.html
        Markdown：https://developers.weixin.qq.com/doc/subscription/api/wedata/mess/api_getupstreammsgdist.md
        服务号页面：https://developers.weixin.qq.com/doc/service/api/wedata/mess/api_getupstreammsgdist.html
        服务号 Markdown：https://developers.weixin.qq.com/doc/service/api/wedata/mess/api_getupstreammsgdist.md
        """
        return self._request(
            "POST",
            "/datacube/getupstreammsgdist",
            json=GetUpstreammsgdistRequest(
                begin_date=begin_date, end_date=end_date
            ).to_payload(),
            result_processor=account_response_parser(GetUpstreammsgdistResponse),
        )

    @validate_request
    def getupstreammsgdistmonth(
        self, begin_date: str, end_date: str
    ) -> AccountResponse[GetUpstreammsgdistmonthResponse]:
        """接口英文名：getupstreammsgdistmonth

        该接口用于查询按月统计的用户消息发送次数分布。

        :param begin_date: 起始日期(格式: yyyy-MM-dd)，跨度不超过15天。
        :type begin_date: str
        :param end_date: 结束日期。
        :type end_date: str
        :returns: GetUpstreammsgdistmonthResponse 对象。list 属性可为 GetUpstreammsgdistList 对象或其列表，缺省为 None。仅返回操作状态时为 StatusResponse。
            每项可读取 ref_date（数据的日期，需在begin_date和end_date之间）、count_interval、msg_user（上行发送了（向公众号发送了）消息的用户数）。
        :rtype: AccountResponse[GetUpstreammsgdistmonthResponse]

        适用账号：公众号（仅认证）、服务号（仅认证）。
        官方页面：https://developers.weixin.qq.com/doc/subscription/api/wedata/mess/api_getupstreammsgdistmonth.html
        Markdown：https://developers.weixin.qq.com/doc/subscription/api/wedata/mess/api_getupstreammsgdistmonth.md
        服务号页面：https://developers.weixin.qq.com/doc/service/api/wedata/mess/api_getupstreammsgdistmonth.html
        服务号 Markdown：https://developers.weixin.qq.com/doc/service/api/wedata/mess/api_getupstreammsgdistmonth.md
        """
        return self._request(
            "POST",
            "/datacube/getupstreammsgdistmonth",
            json=GetUpstreammsgdistmonthRequest(
                begin_date=begin_date, end_date=end_date
            ).to_payload(),
            result_processor=account_response_parser(GetUpstreammsgdistmonthResponse),
        )

    @validate_request
    def getupstreammsgdistweek(
        self, begin_date: str, end_date: str
    ) -> AccountResponse[GetUpstreammsgdistweekResponse]:
        """接口英文名：getupstreammsgdistweek

        该接口用于查询按周统计的用户消息发送次数分布。

        :param begin_date: 起始日期(格式: yyyy-MM-dd)，跨度不超过15天。
        :type begin_date: str
        :param end_date: 结束日期。
        :type end_date: str
        :returns: GetUpstreammsgdistweekResponse 对象。list 属性可为 GetUpstreammsgdistList 对象或其列表，缺省为 None。仅返回操作状态时为 StatusResponse。
            每项可读取 ref_date（数据的日期，需在begin_date和end_date之间）、count_interval、msg_user（上行发送了（向公众号发送了）消息的用户数）。
        :rtype: AccountResponse[GetUpstreammsgdistweekResponse]

        适用账号：公众号（仅认证）、服务号（仅认证）。
        官方页面：https://developers.weixin.qq.com/doc/subscription/api/wedata/mess/api_getupstreammsgdistweek.html
        Markdown：https://developers.weixin.qq.com/doc/subscription/api/wedata/mess/api_getupstreammsgdistweek.md
        服务号页面：https://developers.weixin.qq.com/doc/service/api/wedata/mess/api_getupstreammsgdistweek.html
        服务号 Markdown：https://developers.weixin.qq.com/doc/service/api/wedata/mess/api_getupstreammsgdistweek.md
        """
        return self._request(
            "POST",
            "/datacube/getupstreammsgdistweek",
            json=GetUpstreammsgdistweekRequest(
                begin_date=begin_date, end_date=end_date
            ).to_payload(),
            result_processor=account_response_parser(GetUpstreammsgdistweekResponse),
        )

    @validate_request
    def getupstreammsghour(
        self, begin_date: str, end_date: str
    ) -> AccountResponse[GetUpstreammsghourResponse]:
        """接口英文名：getupstreammsghour

        该接口用于按小时查询用户向账号发送的消息数量和发送人数。

        :param begin_date: 起始日期(格式: yyyy-MM-dd)。
        :type begin_date: str
        :param end_date: 结束日期(必须为同一天)。
        :type end_date: str
        :returns: GetUpstreammsghourResponse 对象。list 属性可为 GetUpstreammsghourList 对象的列表，缺省为 None。仅返回操作状态时为 StatusResponse。
            每项可读取 ref_date（数据的日期，需在begin_date和end_date之间）、msg_type、msg_user（上行发送了（向公众号发送了）消息的用户数）、msg_count（上行发送了消息的消息总数）。
        :rtype: AccountResponse[GetUpstreammsghourResponse]

        适用账号：公众号（仅认证）、服务号（仅认证）。
        官方页面：https://developers.weixin.qq.com/doc/subscription/api/wedata/mess/api_getupstreammsghour.html
        Markdown：https://developers.weixin.qq.com/doc/subscription/api/wedata/mess/api_getupstreammsghour.md
        服务号页面：https://developers.weixin.qq.com/doc/service/api/wedata/mess/api_getupstreammsghour.html
        服务号 Markdown：https://developers.weixin.qq.com/doc/service/api/wedata/mess/api_getupstreammsghour.md
        """
        return self._request(
            "POST",
            "/datacube/getupstreammsghour",
            json=GetUpstreammsghourRequest(
                begin_date=begin_date, end_date=end_date
            ).to_payload(),
            result_processor=account_response_parser(GetUpstreammsghourResponse),
        )

    @validate_request
    def getupstreammsgmonth(
        self, begin_date: str, end_date: str
    ) -> AccountResponse[GetUpstreammsgmonthResponse]:
        """接口英文名：getupstreammsgmonth

        该接口用于按月查询用户向账号发送的消息数量和发送人数。

        :param begin_date: 起始日期(格式: yyyy-MM-dd)。
        :type begin_date: str
        :param end_date: 结束日期(必须为同一天)。
        :type end_date: str
        :returns: GetUpstreammsgmonthResponse 对象。list 属性可为 GetUpstreammsgList 对象的列表，缺省为 None。仅返回操作状态时为 StatusResponse。
            每项可读取 ref_date（数据的日期，需在begin_date和end_date之间）、msg_type、msg_user（上行发送了（向公众号发送了）消息的用户数）、msg_count（上行发送了消息的消息总数）。
        :rtype: AccountResponse[GetUpstreammsgmonthResponse]

        适用账号：公众号（仅认证）、服务号（仅认证）。
        官方页面：https://developers.weixin.qq.com/doc/subscription/api/wedata/mess/api_getupstreammsgmonth.html
        Markdown：https://developers.weixin.qq.com/doc/subscription/api/wedata/mess/api_getupstreammsgmonth.md
        服务号页面：https://developers.weixin.qq.com/doc/service/api/wedata/mess/api_getupstreammsgmonth.html
        服务号 Markdown：https://developers.weixin.qq.com/doc/service/api/wedata/mess/api_getupstreammsgmonth.md
        """
        return self._request(
            "POST",
            "/datacube/getupstreammsgmonth",
            json=GetUpstreammsgmonthRequest(
                begin_date=begin_date, end_date=end_date
            ).to_payload(),
            result_processor=account_response_parser(GetUpstreammsgmonthResponse),
        )

    @validate_request
    def getupstreammsgweek(
        self, begin_date: str, end_date: str
    ) -> AccountResponse[GetUpstreammsgweekResponse]:
        """接口英文名：getupstreammsgweek

        该接口用于按周查询用户向账号发送的消息数量和发送人数。

        :param begin_date: 起始日期(格式: yyyy-MM-dd)。
        :type begin_date: str
        :param end_date: 结束日期(必须为同一天)。
        :type end_date: str
        :returns: GetUpstreammsgweekResponse 对象。list 属性可为 GetUpstreammsgList 对象的列表，缺省为 None。仅返回操作状态时为 StatusResponse。
            每项可读取 ref_date（数据的日期，需在begin_date和end_date之间）、msg_type、msg_user（上行发送了（向公众号发送了）消息的用户数）、msg_count（上行发送了消息的消息总数）。
        :rtype: AccountResponse[GetUpstreammsgweekResponse]

        适用账号：公众号（仅认证）、服务号（仅认证）。
        官方页面：https://developers.weixin.qq.com/doc/subscription/api/wedata/mess/api_getupstreammsgweek.html
        Markdown：https://developers.weixin.qq.com/doc/subscription/api/wedata/mess/api_getupstreammsgweek.md
        服务号页面：https://developers.weixin.qq.com/doc/service/api/wedata/mess/api_getupstreammsgweek.html
        服务号 Markdown：https://developers.weixin.qq.com/doc/service/api/wedata/mess/api_getupstreammsgweek.md
        """
        return self._request(
            "POST",
            "/datacube/getupstreammsgweek",
            json=GetUpstreammsgweekRequest(
                begin_date=begin_date, end_date=end_date
            ).to_payload(),
            result_processor=account_response_parser(GetUpstreammsgweekResponse),
        )
