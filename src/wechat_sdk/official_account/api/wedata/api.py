"""微信公众号 wedata/api 接口。"""

from wechat_sdk.core.request import validate_request
from wechat_sdk.core.responses import (
    AccountResponse,
    account_response_parser,
)
from wechat_sdk.official_account.models.wedata.api import (
    GetInterfaceSummaryHourRequest,
    GetInterfaceSummaryHourResponse,
    GetInterfaceSummaryRequest,
    GetInterfaceSummaryResponse,
)

from ...base_api import OfficialAccountAPI


class InterfaceDataAPI(OfficialAccountAPI):
    @validate_request
    def getinterfacesummary(
        self, begin_date: str, end_date: str
    ) -> AccountResponse[GetInterfaceSummaryResponse]:
        """接口英文名：getinterfacesummary

        该接口用于查询指定日期内被动回复接口的调用次数、失败次数和耗时。

        :param begin_date: 起始日期(YYYY-MM-DD格式)。
        :type begin_date: str
        :param end_date: 结束日期(最大时间跨度30天)。
        :type end_date: str
        :returns: GetInterfaceSummaryResponse 对象。list 属性可为 GetInterfaceSummaryList 对象或其列表，缺省为 None。仅返回操作状态时为 StatusResponse。
            每项可读取 ref_date（数据的日期）、callback_count（通过服务器配置地址获得消息后，被动回复用户消息的次数）、fail_count（上述动作的失败次数）、total_time_cost（总耗时，除以callback_count即为平均耗时）。
        :rtype: AccountResponse[GetInterfaceSummaryResponse]

        适用账号：公众号（仅认证）、服务号（仅认证）。
        官方页面：https://developers.weixin.qq.com/doc/subscription/api/wedata/api/api_getinterfacesummary.html
        Markdown：https://developers.weixin.qq.com/doc/subscription/api/wedata/api/api_getinterfacesummary.md
        服务号页面：https://developers.weixin.qq.com/doc/service/api/wedata/api/api_getinterfacesummary.html
        服务号 Markdown：https://developers.weixin.qq.com/doc/service/api/wedata/api/api_getinterfacesummary.md
        """
        return self._request(
            "POST",
            "/datacube/getinterfacesummary",
            json=GetInterfaceSummaryRequest(
                begin_date=begin_date, end_date=end_date
            ).to_payload(),
            result_processor=account_response_parser(GetInterfaceSummaryResponse),
        )

    @validate_request
    def getinterfacesummaryhour(
        self, begin_date: str, end_date: str
    ) -> AccountResponse[GetInterfaceSummaryHourResponse]:
        """接口英文名：getinterfacesummaryhour

        该接口用于按小时查询被动回复接口的调用次数、失败次数和耗时。

        :param begin_date: 查询起始日期。
        :type begin_date: str
        :param end_date: 查询结束日期。
        :type end_date: str
        :returns: GetInterfaceSummaryHourResponse 对象。list 属性可为 GetInterfaceSummaryHourList 对象或其列表，缺省为 None。仅返回操作状态时为 StatusResponse。
            每项可读取 ref_date（数据的日期）、ref_hour（数据的小时）、callback_count（通过服务器配置地址获得消息后，被动回复用户消息的次数）、fail_count（上述动作的失败次数）。
        :rtype: AccountResponse[GetInterfaceSummaryHourResponse]

        适用账号：公众号（仅认证）、服务号（仅认证）。
        按官方请求示例发送起止日期。
        官方页面：https://developers.weixin.qq.com/doc/subscription/api/wedata/api/api_getinterfacesummaryhour.html
        Markdown：https://developers.weixin.qq.com/doc/subscription/api/wedata/api/api_getinterfacesummaryhour.md
        服务号页面：https://developers.weixin.qq.com/doc/service/api/wedata/api/api_getinterfacesummaryhour.html
        服务号 Markdown：https://developers.weixin.qq.com/doc/service/api/wedata/api/api_getinterfacesummaryhour.md
        """
        return self._request(
            "POST",
            "/datacube/getinterfacesummaryhour",
            json=GetInterfaceSummaryHourRequest(
                begin_date=begin_date, end_date=end_date
            ).to_payload(),
            result_processor=account_response_parser(GetInterfaceSummaryHourResponse),
        )
