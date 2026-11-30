from wechat_sdk.core.request import validate_request
from wechat_sdk.core.responses import (
    AccountResponse,
    account_response_parser,
)
from wechat_sdk.store.api._api import StoreAPI
from wechat_sdk.store.models.leagueheadsupplier.category import (
    GetAllCategoryFromLeagueResponse,
)


class CategoryAPI(StoreAPI):
    @validate_request
    def getallcategoryfromleague(
        self,
    ) -> AccountResponse[GetAllCategoryFromLeagueResponse]:
        """接口英文名：getallcategoryfromleague

        该接口用于获取所有类目。

        :returns: GetAllCategoryFromLeagueResponse 对象，包含 cats、cats_v2。仅返回操作状态时为 StatusResponse。
        :rtype: AccountResponse[GetAllCategoryFromLeagueResponse]

        https://developers.weixin.qq.com/doc/store/leagueheadsupplier/api/category/api_getallcategoryfromleague.md
        """
        return self._request(
            "GET",
            "/channels/ec/category/league/all",
            result_processor=account_response_parser(GetAllCategoryFromLeagueResponse),
        )
