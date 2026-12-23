# Generated from src/store/api/league_head_supplier/category.py by tools/generate_aio_api.py.
"""微信小店团长与供货商类目接口."""

from ....core.request import validate_request
from ....core.responses import response_parser
from ...models.league_head_supplier.category import (
    GetAllCategoryFromLeagueResponse,
)
from .._api import StoreAPI


class CategoryAPI(StoreAPI):
    """微信小店团长与供货商类目接口."""

    @validate_request
    async def get_all_category_from_league(
        self,
    ) -> GetAllCategoryFromLeagueResponse:
        """接口英文名：getallcategoryfromleague.

        该接口用于获取所有类目。

        Returns:
            GetAllCategoryFromLeagueResponse: 包含 cats、cats_v2。

        Notes:
            https://developers.weixin.qq.com/doc/store/leagueheadsupplier/api/category/api_getallcategoryfromleague.md
        """
        return await self._arequest(
            "GET",
            "/channels/ec/category/league/all",
            result_processor=response_parser(GetAllCategoryFromLeagueResponse),
        )
