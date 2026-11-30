"""微信公众号 wedata/user 接口。"""

from wechat_sdk.core.request import validate_request
from wechat_sdk.core.responses import (
    AccountResponse,
    account_response_parser,
)
from wechat_sdk.official_account.models.wedata.user import (
    GetUsercumulateRequest,
    GetUsercumulateResponse,
    GetUserSummaryRequest,
    GetUserSummaryResponse,
)

from ...base_api import OfficialAccountAPI


class UserAPI(OfficialAccountAPI):
    @validate_request
    def getusercumulate(
        self, begin_date: str, end_date: str
    ) -> AccountResponse[GetUsercumulateResponse]:
        """接口英文名：getusercumulate

        该接口用于按日期查询账号累计关注人数。

        :param begin_date: 起始日期(格式yyyy-MM-dd)。
        :type begin_date: str
        :param end_date: 结束日期(最大跨度7天)。
        :type end_date: str
        :returns: GetUsercumulateResponse 对象。list 属性可为 GetUsercumulateList 对象或其列表，缺省为 None。仅返回操作状态时为 StatusResponse。
            每项可读取 ref_date（数据的日期）、cumulate_user（总用户量）。
        :rtype: AccountResponse[GetUsercumulateResponse]

        适用账号：公众号（仅认证）、服务号（仅认证）。
        官方页面：https://developers.weixin.qq.com/doc/subscription/api/wedata/user/api_getusercumulate.html
        Markdown：https://developers.weixin.qq.com/doc/subscription/api/wedata/user/api_getusercumulate.md
        服务号页面：https://developers.weixin.qq.com/doc/service/api/wedata/user/api_getusercumulate.html
        服务号 Markdown：https://developers.weixin.qq.com/doc/service/api/wedata/user/api_getusercumulate.md
        """
        return self._request(
            "POST",
            "/datacube/getusercumulate",
            json=GetUsercumulateRequest(
                begin_date=begin_date, end_date=end_date
            ).to_payload(),
            result_processor=account_response_parser(GetUsercumulateResponse),
        )

    @validate_request
    def getusersummary(
        self, begin_date: str, end_date: str
    ) -> AccountResponse[GetUserSummaryResponse]:
        """接口英文名：getusersummary

        该接口用于按日期查询账号新增关注和取消关注的人数。

        :param begin_date: 起始日期(格式yyyy-MM-dd)。
        :type begin_date: str
        :param end_date: 结束日期(最大跨度7天)。
        :type end_date: str
        :returns: GetUserSummaryResponse 对象。list 属性可为 GetUserSummaryList 对象的列表，缺省为 None。仅返回操作状态时为 StatusResponse。
            每项可读取 ref_date（数据的日期）、user_source（用户的渠道）、new_user（新增的用户数量）、cancel_user。
        :rtype: AccountResponse[GetUserSummaryResponse]

        适用账号：公众号（仅认证）、服务号（仅认证）。
        官方页面：https://developers.weixin.qq.com/doc/subscription/api/wedata/user/api_getusersummary.html
        Markdown：https://developers.weixin.qq.com/doc/subscription/api/wedata/user/api_getusersummary.md
        服务号页面：https://developers.weixin.qq.com/doc/service/api/wedata/user/api_getusersummary.html
        服务号 Markdown：https://developers.weixin.qq.com/doc/service/api/wedata/user/api_getusersummary.md
        """
        return self._request(
            "POST",
            "/datacube/getusersummary",
            json=GetUserSummaryRequest(
                begin_date=begin_date, end_date=end_date
            ).to_payload(),
            result_processor=account_response_parser(GetUserSummaryResponse),
        )
