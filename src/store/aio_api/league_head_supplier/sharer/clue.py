# Generated from src/store/api/league_head_supplier/sharer/clue.py by tools/generate_aio_api.py.
"""微信小店分享员线索接口."""

from typing import Optional

from .....core.request import JSON, renamed_keywords, validate_request
from .....core.responses import response_parser
from ....models.league_head_supplier.sharer.clue import (
    GetClueListRequest,
    GetClueListResponse,
    GetClueRequest,
    GetClueResponse,
)
from ..._api import StoreAPI


class ClueAPI(StoreAPI):
    """微信小店分享员线索接口."""

    @validate_request
    async def get_clue(self, *, order_id: str, sku_id: str) -> GetClueResponse:
        """接口英文名：getclue.

        该接口用于推客机构获取内容推广的自营商品订单详情。

        Args:
            order_id (str): 订单号，可从推客机构获取内容推广的自营商品订单列表获得。
            sku_id (str): 商品skuid，可从推客机构获取内容推广的自营商品订单列表获得。

        Returns:
            GetClueResponse: commssion_clue 表示线索订单结构。

        Notes:
            https://developers.weixin.qq.com/doc/store/leagueheadsupplier/api/sharer/clue/api_getclue.md
        """
        return await self._arequest(
            "POST",
            "/channels/ec/league/headsupplier/clue/get",
            json=GetClueRequest(order_id=order_id, sku_id=sku_id).to_payload(),
            result_processor=response_parser(GetClueResponse),
        )

    @renamed_keywords(appid="app_id", sharer_appid="sharer_app_id")
    @validate_request
    async def get_clue_list(
        self,
        *,
        create_time_range: JSON,
        page_size: int,
        app_id: Optional[str] = None,
        sharer_app_id: Optional[str] = None,
        next_key: Optional[str] = None,
    ) -> GetClueListResponse:
        """接口英文名：getcluelist.

        该接口用于推客机构获取内容推广的自营商品订单列表。

        Args:
            create_time_range (JSON): 佣金单创建时间范围。

                - start_time（数值，开始时间，秒级时间戳）
                - end_time（数值，结束时间，秒级时间戳）
            page_size (int): 单页数量（不超过100）。
            app_id (Optional[str]): 线索订单所属小店appid。
            sharer_app_id (Optional[str]): 用于查询推客，或者达人平台产生的订单数据。
            next_key (Optional[str]): 由上次请求返回，顺序翻页时需要传入, 会从上次返回的结果往后翻一页。

        Returns:
            GetClueListResponse: 包含 list、next_key、has_more。

        Notes:
            https://developers.weixin.qq.com/doc/store/leagueheadsupplier/api/sharer/clue/api_getcluelist.md
        """
        return await self._arequest(
            "POST",
            "/channels/ec/league/headsupplier/clue/list/get",
            json=GetClueListRequest(
                appid=app_id,
                sharer_appid=sharer_app_id,
                create_time_range=create_time_range,
                page_size=page_size,
                next_key=next_key,
            ).to_payload(),
            result_processor=response_parser(GetClueListResponse),
        )
