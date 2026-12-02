# Generated from src/store/api/league_head_supplier/sharer/clue.py by tools/generate_aio_api.py.
from typing import Optional

from wechat_sdk.core.request import JSON, renamed_keywords, validate_request
from wechat_sdk.core.responses import response_parser
from wechat_sdk.store.aio_api._api import StoreAPI
from wechat_sdk.store.models.league_head_supplier.sharer.clue import (
    GetClueListRequest,
    GetClueListResponse,
    GetClueRequest,
    GetClueResponse,
)


class ClueAPI(StoreAPI):
    @validate_request
    async def get_clue(self, *, order_id: str, sku_id: str) -> GetClueResponse:
        """接口英文名：getclue

        该接口用于推客机构获取内容推广的自营商品订单详情。

        :param order_id: 订单号，可从推客机构获取内容推广的自营商品订单列表获得。
        :type order_id: str
        :param sku_id: 商品skuid，可从推客机构获取内容推广的自营商品订单列表获得。
        :type sku_id: str
        :returns: GetClueResponse 对象中的 commssion_clue 表示线索订单结构。
        :rtype: GetClueResponse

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
        """接口英文名：getcluelist

        该接口用于推客机构获取内容推广的自营商品订单列表。

        :param create_time_range: 佣金单创建时间范围。

            - start_time（数值，开始时间，秒级时间戳）
            - end_time（数值，结束时间，秒级时间戳）

        :type create_time_range: JSON
        :param page_size: 单页数量（不超过100）。
        :type page_size: int
        :param app_id: 线索订单所属小店appid。
        :type app_id: Optional[str]
        :param sharer_app_id: 用于查询推客，或者达人平台产生的订单数据。
        :type sharer_app_id: Optional[str]
        :param next_key: 由上次请求返回，顺序翻页时需要传入, 会从上次返回的结果往后翻一页。
        :type next_key: Optional[str]
        :returns: GetClueListResponse 对象，包含 list、next_key、has_more。
        :rtype: GetClueListResponse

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
