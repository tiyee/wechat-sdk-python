from wechat_sdk.core.request import parse_query, validate_request
from wechat_sdk.core.responses import (
    AccountResponse,
    account_response_parser,
)
from wechat_sdk.miniapp.base_api import MiniAppAPI
from wechat_sdk.miniapp.models.charge import (
    GetRecentAverageUsageParams,
    GetRecentAverageUsageResponse,
    GetUsageDetailParams,
    GetUsageDetailResponse,
)


class ChargeAPI(MiniAppAPI):
    @validate_request
    def getrecentaverageusage(
        self, spuId: str
    ) -> AccountResponse[GetRecentAverageUsageResponse]:
        """接口英文名：getRecentAverageUsage

        该接口用于获取小程序某个付费能力的最近用量数据。

        :param spuId: 商品SPU ID。
        :type spuId: str
        :returns: GetRecentAverageUsageResponse 对象中的 averageData 表示最近月平均用量，经模糊化处理，非精确值。仅返回操作状态时为 StatusResponse。
        :rtype: AccountResponse[GetRecentAverageUsageResponse]

        适用账号：小程序。
        调用凭据：access_token 或 authorizer_access_token。
        官方页面：https://developers.weixin.qq.com/miniprogram/dev/server/API/charge/api_getrecentaverageusage.html
        Markdown：https://developers.weixin.qq.com/miniprogram/dev/server/API/charge/api_getrecentaverageusage.md
        """
        return self._request(
            "GET",
            "/wxa/charge/usage/get_recent_average",
            params=parse_query(GetRecentAverageUsageParams, {"spuId": spuId}),
            result_processor=account_response_parser(GetRecentAverageUsageResponse),
        )

    @validate_request
    def getusagedetail(
        self, spuId: str, offset: int, limit: int
    ) -> AccountResponse[GetUsageDetailResponse]:
        """接口英文名：getUsageDetail

        该接口用于查询购买资源包的用量情况。

        :param spuId: 商品SPU ID。
        :type spuId: str
        :param offset: 分页偏移量，从0开始。
        :type offset: int
        :param limit: 每页个数，最大20。
        :type limit: int
        :returns: GetUsageDetailResponse 对象，包含 effectiveUse、effectiveAll、all、startServiceTime 等字段。仅返回操作状态时为 StatusResponse。
        :rtype: AccountResponse[GetUsageDetailResponse]

        适用账号：小程序。
        调用凭据：access_token 或 authorizer_access_token。
        官方页面：https://developers.weixin.qq.com/miniprogram/dev/server/API/charge/api_getusagedetail.html
        Markdown：https://developers.weixin.qq.com/miniprogram/dev/server/API/charge/api_getusagedetail.md
        """
        return self._request(
            "GET",
            "/wxa/charge/usage/get",
            params=parse_query(
                GetUsageDetailParams, {"spuId": spuId, "offset": offset, "limit": limit}
            ),
            result_processor=account_response_parser(GetUsageDetailResponse),
        )
