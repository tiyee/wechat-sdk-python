from wechat_sdk.core.request import parse_query, validate_request
from wechat_sdk.core.responses import (
    AccountResponse,
    account_response_parser,
)
from wechat_sdk.miniapp.base_api import MiniAppAPI
from wechat_sdk.miniapp.models.transaction_guarantee.basic import (
    GetGuaranteeStatusResponse,
    GetPenaltyListParams,
    GetPenaltyListResponse,
)


class BasicAPI(MiniAppAPI):
    @validate_request
    def getguaranteestatus(self) -> AccountResponse[GetGuaranteeStatusResponse]:
        """接口英文名：GetGuaranteeStatus

        该接口用于获取交易保障标状态。

        :returns: GetGuaranteeStatusResponse 对象，包含 isActived、msg、reasons。仅返回操作状态时为 StatusResponse。
        :rtype: AccountResponse[GetGuaranteeStatusResponse]

        适用账号：小程序。
        调用凭据：access_token 或 authorizer_access_token。
        官方页面：https://developers.weixin.qq.com/miniprogram/dev/server/API/transaction-guarantee/basic/api_getguaranteestatus.html
        Markdown：https://developers.weixin.qq.com/miniprogram/dev/server/API/transaction-guarantee/basic/api_getguaranteestatus.md
        """
        return self._request(
            "GET",
            "/wxaapi/wxamptrade/get_guarantee_status",
            result_processor=account_response_parser(GetGuaranteeStatusResponse),
        )

    @validate_request
    def getpenaltylist(
        self, offset: int, limit: int
    ) -> AccountResponse[GetPenaltyListResponse]:
        """接口英文名：GetPenaltyList

        该接口用于获取小程序交易体验分违规记录。

        :param offset: 获取从第offset条开始的limit条记录（序号从 0 开始），最大不超过总记录数。
        :type offset: int
        :param limit: 获取从第offset条开始的limit条记录（序号从 0 开始），最大不超过 100。
        :type limit: int
        :returns: GetPenaltyListResponse 对象，包含 appealList、currentScore、totalNum。仅返回操作状态时为 StatusResponse。
        :rtype: AccountResponse[GetPenaltyListResponse]

        适用账号：小程序。
        调用凭据：access_token 或 authorizer_access_token。
        官方页面：https://developers.weixin.qq.com/miniprogram/dev/server/API/transaction-guarantee/basic/api_getpenaltylist.html
        Markdown：https://developers.weixin.qq.com/miniprogram/dev/server/API/transaction-guarantee/basic/api_getpenaltylist.md
        """
        return self._request(
            "GET",
            "/wxaapi/wxamptrade/get_penalty_list",
            params=parse_query(
                GetPenaltyListParams, {"offset": offset, "limit": limit}
            ),
            result_processor=account_response_parser(GetPenaltyListResponse),
        )
