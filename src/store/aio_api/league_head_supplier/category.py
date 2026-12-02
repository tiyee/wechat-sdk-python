# Generated from src/store/api/league_head_supplier/category.py by tools/generate_aio_api.py.
from wechat_sdk.core.request import validate_request
from wechat_sdk.core.responses import response_parser
from wechat_sdk.store.aio_api._api import StoreAPI
from wechat_sdk.store.models.league_head_supplier.category import (
    GetAllCategoryFromLeagueResponse,
)


class CategoryAPI(StoreAPI):
    @validate_request
    async def get_all_category_from_league(
        self,
    ) -> GetAllCategoryFromLeagueResponse:
        """接口英文名：getallcategoryfromleague

        该接口用于获取所有类目。

        :returns: GetAllCategoryFromLeagueResponse 对象，包含 cats、cats_v2。
        :rtype: GetAllCategoryFromLeagueResponse

        https://developers.weixin.qq.com/doc/store/leagueheadsupplier/api/category/api_getallcategoryfromleague.md
        """
        return await self._arequest(
            "GET",
            "/channels/ec/category/league/all",
            result_processor=response_parser(GetAllCategoryFromLeagueResponse),
        )
