# Generated from src/official_account/api/we_data/mess.py by tools/generate_aio_api.py.
"""微信公众号 we_data/mess 接口。"""

from wechat_sdk.core.request import validate_request
from wechat_sdk.core.responses import response_parser
from wechat_sdk.official_account.aio_api._base import OfficialAccountAPI
from wechat_sdk.official_account.models.we_data.mess import (
    GetUpstreamMsgDistMonthRequest,
    GetUpstreamMsgDistMonthResponse,
    GetUpstreamMsgDistRequest,
    GetUpstreamMsgDistResponse,
    GetUpstreamMsgDistWeekRequest,
    GetUpstreamMsgDistWeekResponse,
    GetUpstreamMsgHourRequest,
    GetUpstreamMsgHourResponse,
    GetUpstreamMsgMonthRequest,
    GetUpstreamMsgMonthResponse,
    GetUpstreamMsgRequest,
    GetUpstreamMsgResponse,
    GetUpstreamMsgWeekRequest,
    GetUpstreamMsgWeekResponse,
)


class MessAPI(OfficialAccountAPI):
    @validate_request
    async def get_upstream_msg(
        self, begin_date: str, end_date: str
    ) -> GetUpstreamMsgResponse:
        """接口英文名：getupstreammsg

        该接口用于按天查询用户向账号发送的消息数量和发送人数。

        :param begin_date: 起始日期(格式: yyyy-MM-dd)，与end_date差值小于7天。
        :type begin_date: str
        :param end_date: 结束日期(最大值为昨日)。
        :type end_date: str
        :returns: GetUpstreamMsgResponse 对象。list 属性可为 GetUpstreamMsgList 对象的列表，缺省为 None。
            每项可读取 ref_date（数据的日期，需在begin_date和end_date之间）、msg_type、msg_user（上行发送了（向公众号发送了）消息的用户数）、msg_count（上行发送了消息的消息总数）。
        :rtype: GetUpstreamMsgResponse

        适用账号：公众号（仅认证）、服务号（仅认证）。
        官方页面：https://developers.weixin.qq.com/doc/subscription/api/wedata/mess/api_getupstreammsg.html
        Markdown：https://developers.weixin.qq.com/doc/subscription/api/wedata/mess/api_getupstreammsg.md
        服务号页面：https://developers.weixin.qq.com/doc/service/api/wedata/mess/api_getupstreammsg.html
        服务号 Markdown：https://developers.weixin.qq.com/doc/service/api/wedata/mess/api_getupstreammsg.md
        """
        return await self._arequest(
            "POST",
            "/datacube/getupstreammsg",
            json=GetUpstreamMsgRequest(
                begin_date=begin_date, end_date=end_date
            ).to_payload(),
            result_processor=response_parser(GetUpstreamMsgResponse),
        )

    @validate_request
    async def get_upstream_msg_dist(
        self, begin_date: str, end_date: str
    ) -> GetUpstreamMsgDistResponse:
        """接口英文名：getupstreammsgdist

        该接口用于按用户每日发送消息的次数区间统计人数分布。

        :param begin_date: 起始日期(格式: yyyy-MM-dd)，跨度不超过15天。
        :type begin_date: str
        :param end_date: 结束日期。
        :type end_date: str
        :returns: GetUpstreamMsgDistResponse 对象。list 属性可为 GetUpstreamMsgDistList 对象或其列表，缺省为 None。
            每项可读取 ref_date（数据的日期，需在begin_date和end_date之间）、count_interval、msg_user（上行发送了（向公众号发送了）消息的用户数）。
        :rtype: GetUpstreamMsgDistResponse

        适用账号：公众号（仅认证）、服务号（仅认证）。
        官方页面：https://developers.weixin.qq.com/doc/subscription/api/wedata/mess/api_getupstreammsgdist.html
        Markdown：https://developers.weixin.qq.com/doc/subscription/api/wedata/mess/api_getupstreammsgdist.md
        服务号页面：https://developers.weixin.qq.com/doc/service/api/wedata/mess/api_getupstreammsgdist.html
        服务号 Markdown：https://developers.weixin.qq.com/doc/service/api/wedata/mess/api_getupstreammsgdist.md
        """
        return await self._arequest(
            "POST",
            "/datacube/getupstreammsgdist",
            json=GetUpstreamMsgDistRequest(
                begin_date=begin_date, end_date=end_date
            ).to_payload(),
            result_processor=response_parser(GetUpstreamMsgDistResponse),
        )

    @validate_request
    async def get_upstream_msg_dist_month(
        self, begin_date: str, end_date: str
    ) -> GetUpstreamMsgDistMonthResponse:
        """接口英文名：getupstreammsgdistmonth

        该接口用于查询按月统计的用户消息发送次数分布。

        :param begin_date: 起始日期(格式: yyyy-MM-dd)，跨度不超过15天。
        :type begin_date: str
        :param end_date: 结束日期。
        :type end_date: str
        :returns: GetUpstreamMsgDistMonthResponse 对象。list 属性可为 GetUpstreamMsgDistList 对象或其列表，缺省为 None。
            每项可读取 ref_date（数据的日期，需在begin_date和end_date之间）、count_interval、msg_user（上行发送了（向公众号发送了）消息的用户数）。
        :rtype: GetUpstreamMsgDistMonthResponse

        适用账号：公众号（仅认证）、服务号（仅认证）。
        官方页面：https://developers.weixin.qq.com/doc/subscription/api/wedata/mess/api_getupstreammsgdistmonth.html
        Markdown：https://developers.weixin.qq.com/doc/subscription/api/wedata/mess/api_getupstreammsgdistmonth.md
        服务号页面：https://developers.weixin.qq.com/doc/service/api/wedata/mess/api_getupstreammsgdistmonth.html
        服务号 Markdown：https://developers.weixin.qq.com/doc/service/api/wedata/mess/api_getupstreammsgdistmonth.md
        """
        return await self._arequest(
            "POST",
            "/datacube/getupstreammsgdistmonth",
            json=GetUpstreamMsgDistMonthRequest(
                begin_date=begin_date, end_date=end_date
            ).to_payload(),
            result_processor=response_parser(GetUpstreamMsgDistMonthResponse),
        )

    @validate_request
    async def get_upstream_msg_dist_week(
        self, begin_date: str, end_date: str
    ) -> GetUpstreamMsgDistWeekResponse:
        """接口英文名：getupstreammsgdistweek

        该接口用于查询按周统计的用户消息发送次数分布。

        :param begin_date: 起始日期(格式: yyyy-MM-dd)，跨度不超过15天。
        :type begin_date: str
        :param end_date: 结束日期。
        :type end_date: str
        :returns: GetUpstreamMsgDistWeekResponse 对象。list 属性可为 GetUpstreamMsgDistList 对象或其列表，缺省为 None。
            每项可读取 ref_date（数据的日期，需在begin_date和end_date之间）、count_interval、msg_user（上行发送了（向公众号发送了）消息的用户数）。
        :rtype: GetUpstreamMsgDistWeekResponse

        适用账号：公众号（仅认证）、服务号（仅认证）。
        官方页面：https://developers.weixin.qq.com/doc/subscription/api/wedata/mess/api_getupstreammsgdistweek.html
        Markdown：https://developers.weixin.qq.com/doc/subscription/api/wedata/mess/api_getupstreammsgdistweek.md
        服务号页面：https://developers.weixin.qq.com/doc/service/api/wedata/mess/api_getupstreammsgdistweek.html
        服务号 Markdown：https://developers.weixin.qq.com/doc/service/api/wedata/mess/api_getupstreammsgdistweek.md
        """
        return await self._arequest(
            "POST",
            "/datacube/getupstreammsgdistweek",
            json=GetUpstreamMsgDistWeekRequest(
                begin_date=begin_date, end_date=end_date
            ).to_payload(),
            result_processor=response_parser(GetUpstreamMsgDistWeekResponse),
        )

    @validate_request
    async def get_upstream_msg_hour(
        self, begin_date: str, end_date: str
    ) -> GetUpstreamMsgHourResponse:
        """接口英文名：getupstreammsghour

        该接口用于按小时查询用户向账号发送的消息数量和发送人数。

        :param begin_date: 起始日期(格式: yyyy-MM-dd)。
        :type begin_date: str
        :param end_date: 结束日期(必须为同一天)。
        :type end_date: str
        :returns: GetUpstreamMsgHourResponse 对象。list 属性可为 GetUpstreamMsgHourList 对象的列表，缺省为 None。
            每项可读取 ref_date（数据的日期，需在begin_date和end_date之间）、msg_type、msg_user（上行发送了（向公众号发送了）消息的用户数）、msg_count（上行发送了消息的消息总数）。
        :rtype: GetUpstreamMsgHourResponse

        适用账号：公众号（仅认证）、服务号（仅认证）。
        官方页面：https://developers.weixin.qq.com/doc/subscription/api/wedata/mess/api_getupstreammsghour.html
        Markdown：https://developers.weixin.qq.com/doc/subscription/api/wedata/mess/api_getupstreammsghour.md
        服务号页面：https://developers.weixin.qq.com/doc/service/api/wedata/mess/api_getupstreammsghour.html
        服务号 Markdown：https://developers.weixin.qq.com/doc/service/api/wedata/mess/api_getupstreammsghour.md
        """
        return await self._arequest(
            "POST",
            "/datacube/getupstreammsghour",
            json=GetUpstreamMsgHourRequest(
                begin_date=begin_date, end_date=end_date
            ).to_payload(),
            result_processor=response_parser(GetUpstreamMsgHourResponse),
        )

    @validate_request
    async def get_upstream_msg_month(
        self, begin_date: str, end_date: str
    ) -> GetUpstreamMsgMonthResponse:
        """接口英文名：getupstreammsgmonth

        该接口用于按月查询用户向账号发送的消息数量和发送人数。

        :param begin_date: 起始日期(格式: yyyy-MM-dd)。
        :type begin_date: str
        :param end_date: 结束日期(必须为同一天)。
        :type end_date: str
        :returns: GetUpstreamMsgMonthResponse 对象。list 属性可为 GetUpstreamMsgList 对象的列表，缺省为 None。
            每项可读取 ref_date（数据的日期，需在begin_date和end_date之间）、msg_type、msg_user（上行发送了（向公众号发送了）消息的用户数）、msg_count（上行发送了消息的消息总数）。
        :rtype: GetUpstreamMsgMonthResponse

        适用账号：公众号（仅认证）、服务号（仅认证）。
        官方页面：https://developers.weixin.qq.com/doc/subscription/api/wedata/mess/api_getupstreammsgmonth.html
        Markdown：https://developers.weixin.qq.com/doc/subscription/api/wedata/mess/api_getupstreammsgmonth.md
        服务号页面：https://developers.weixin.qq.com/doc/service/api/wedata/mess/api_getupstreammsgmonth.html
        服务号 Markdown：https://developers.weixin.qq.com/doc/service/api/wedata/mess/api_getupstreammsgmonth.md
        """
        return await self._arequest(
            "POST",
            "/datacube/getupstreammsgmonth",
            json=GetUpstreamMsgMonthRequest(
                begin_date=begin_date, end_date=end_date
            ).to_payload(),
            result_processor=response_parser(GetUpstreamMsgMonthResponse),
        )

    @validate_request
    async def get_upstream_msg_week(
        self, begin_date: str, end_date: str
    ) -> GetUpstreamMsgWeekResponse:
        """接口英文名：getupstreammsgweek

        该接口用于按周查询用户向账号发送的消息数量和发送人数。

        :param begin_date: 起始日期(格式: yyyy-MM-dd)。
        :type begin_date: str
        :param end_date: 结束日期(必须为同一天)。
        :type end_date: str
        :returns: GetUpstreamMsgWeekResponse 对象。list 属性可为 GetUpstreamMsgList 对象的列表，缺省为 None。
            每项可读取 ref_date（数据的日期，需在begin_date和end_date之间）、msg_type、msg_user（上行发送了（向公众号发送了）消息的用户数）、msg_count（上行发送了消息的消息总数）。
        :rtype: GetUpstreamMsgWeekResponse

        适用账号：公众号（仅认证）、服务号（仅认证）。
        官方页面：https://developers.weixin.qq.com/doc/subscription/api/wedata/mess/api_getupstreammsgweek.html
        Markdown：https://developers.weixin.qq.com/doc/subscription/api/wedata/mess/api_getupstreammsgweek.md
        服务号页面：https://developers.weixin.qq.com/doc/service/api/wedata/mess/api_getupstreammsgweek.html
        服务号 Markdown：https://developers.weixin.qq.com/doc/service/api/wedata/mess/api_getupstreammsgweek.md
        """
        return await self._arequest(
            "POST",
            "/datacube/getupstreammsgweek",
            json=GetUpstreamMsgWeekRequest(
                begin_date=begin_date, end_date=end_date
            ).to_payload(),
            result_processor=response_parser(GetUpstreamMsgWeekResponse),
        )
