from ....core.request import validate_request
from ....core.responses import response_parser
from ...models.league_head_supplier.category import (
    GetAllCategoryFromLeagueResponse,
)
from .._api import StoreAPI


class CategoryAPI(StoreAPI):
    @validate_request
    def get_all_category_from_league(
        self,
    ) -> GetAllCategoryFromLeagueResponse:
        """接口英文名：getallcategoryfromleague

        该接口用于获取所有类目。

        :returns: GetAllCategoryFromLeagueResponse 对象，包含 cats、cats_v2。
        :rtype: GetAllCategoryFromLeagueResponse

        https://developers.weixin.qq.com/doc/store/leagueheadsupplier/api/category/api_getallcategoryfromleague.md
        """
        return self._request(
            "GET",
            "/channels/ec/category/league/all",
            result_processor=response_parser(GetAllCategoryFromLeagueResponse),
        )
