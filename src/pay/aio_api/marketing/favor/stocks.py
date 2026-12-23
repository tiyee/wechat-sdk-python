# Generated from src/pay/api/marketing/favor/stocks.py by tools/generate_aio_api.py.
"""微信支付代金券批次接口."""

from typing import Optional

from .....core.request import (
    parse_query,
    renamed_keywords,
    validate_request,
)
from .....core.responses import response_parser
from ...._resource import PayResource, segment
from ....models.marketing.favor.stocks import (
    GetItemsResponse,
    GetMerchantsResponse,
    GetRefundFlowResponse,
    GetStockParams,
    GetStockResponse,
    GetStocksParams,
    GetStocksResponse,
    GetUseFlowResponse,
    PauseRequest,
    PauseResponse,
    RestartRequest,
    RestartResponse,
    StartRequest,
    StartResponse,
    StockItemPageParams,
    StockMerchantPageParams,
)


class StocksAPI(PayResource):
    """微信支付代金券批次接口."""

    @renamed_keywords(stock_creator_mchid="stock_creator_mch_id")
    @validate_request
    async def start(self, *, stock_id: str, stock_creator_mch_id: str) -> StartResponse:
        """接口英文名：POST /v3/marketing/favor/stocks/{stock_id}/start.

        该接口用于激活代金券批次。

        Args:
            stock_id (str): 批次号。
            stock_creator_mch_id (str): 创建批次的商户号。

        Returns:
            StartResponse: 包含 start_time、stock_id。

        Notes:
            https://pay.weixin.qq.com/doc/v3/merchant/4012460137.md
        """
        return await self._arequest(
            "POST",
            f"/v3/marketing/favor/stocks/{segment(stock_id)}/start",
            json=StartRequest(stock_creator_mchid=stock_creator_mch_id).to_payload(),
            result_processor=response_parser(StartResponse),
        )

    @renamed_keywords(stock_creator_mchid="stock_creator_mch_id")
    @validate_request
    async def pause(self, *, stock_id: str, stock_creator_mch_id: str) -> PauseResponse:
        """接口英文名：POST /v3/marketing/favor/stocks/{stock_id}/pause.

        该接口用于暂停代金券批次。

        Args:
            stock_id (str): 批次号。
            stock_creator_mch_id (str): 创建批次的商户号。

        Returns:
            PauseResponse: 包含 pause_time、stock_id。

        Notes:
            https://pay.weixin.qq.com/doc/v3/merchant/4012460305.md
        """
        return await self._arequest(
            "POST",
            f"/v3/marketing/favor/stocks/{segment(stock_id)}/pause",
            json=PauseRequest(stock_creator_mchid=stock_creator_mch_id).to_payload(),
            result_processor=response_parser(PauseResponse),
        )

    @renamed_keywords(stock_creator_mchid="stock_creator_mch_id")
    @validate_request
    async def restart(
        self, *, stock_id: str, stock_creator_mch_id: str
    ) -> RestartResponse:
        """接口英文名：POST /v3/marketing/favor/stocks/{stock_id}/restart.

        该接口用于重启代金券批次。

        Args:
            stock_id (str): 批次号。
            stock_creator_mch_id (str): 创建批次的商户号。

        Returns:
            RestartResponse: 包含 restart_time、stock_id。

        Notes:
            https://pay.weixin.qq.com/doc/v3/merchant/4012460411.md
        """
        return await self._arequest(
            "POST",
            f"/v3/marketing/favor/stocks/{segment(stock_id)}/restart",
            json=RestartRequest(stock_creator_mchid=stock_creator_mch_id).to_payload(),
            result_processor=response_parser(RestartResponse),
        )

    @renamed_keywords(stock_creator_mchid="stock_creator_mch_id")
    @validate_request
    async def get_stocks(
        self,
        *,
        offset: int,
        limit: int,
        stock_creator_mch_id: str,
        create_start_time: Optional[str] = None,
        create_end_time: Optional[str] = None,
        status: Optional[str] = None,
    ) -> GetStocksResponse:
        """接口英文名：GET /v3/marketing/favor/stocks.

        该接口用于条件查询批次列表。

        Args:
            offset (int): 分页页码。
            limit (int): 分页大小。
            stock_creator_mch_id (str): 创建批次的商户号。
            create_start_time (Optional[str]): 起始时间。
            create_end_time (Optional[str]): 终止时间。
            status (Optional[str]): 批次状态。

        Returns:
            GetStocksResponse: 包含 total_count、data、limit、offset。

        Notes:
            https://pay.weixin.qq.com/doc/v3/merchant/4012460489.md
        """
        return await self._arequest(
            "GET",
            "/v3/marketing/favor/stocks",
            params=parse_query(
                GetStocksParams,
                {
                    "offset": offset,
                    "limit": limit,
                    "stock_creator_mchid": stock_creator_mch_id,
                    "create_start_time": create_start_time,
                    "create_end_time": create_end_time,
                    "status": status,
                },
            ),
            result_processor=response_parser(GetStocksResponse),
        )

    @renamed_keywords(stock_creator_mchid="stock_creator_mch_id")
    @validate_request
    async def get_stock(
        self, *, stock_id: str, stock_creator_mch_id: str
    ) -> GetStockResponse:
        """接口英文名：GET /v3/marketing/favor/stocks/{stock_id}.

        该接口用于查询批次详情。

        Args:
            stock_id (str): 批次号。
            stock_creator_mch_id (str): 创建批次的商户号。

        Returns:
            GetStockResponse: 包含 stock_id、stock_creator_mch_id、stock_name、status 等字段。

        Notes:
            https://pay.weixin.qq.com/doc/v3/merchant/4012460564.md
        """
        return await self._arequest(
            "GET",
            f"/v3/marketing/favor/stocks/{segment(stock_id)}",
            params=parse_query(
                GetStockParams, {"stock_creator_mchid": stock_creator_mch_id}
            ),
            result_processor=response_parser(GetStockResponse),
        )

    @renamed_keywords(stock_creator_mchid="stock_creator_mch_id")
    @validate_request
    async def get_merchants(
        self, *, stock_id: str, offset: int, limit: int, stock_creator_mch_id: str
    ) -> GetMerchantsResponse:
        """接口英文名：GET /v3/marketing/favor/stocks/{stock_id}/merchants.

        该接口用于查询代金券可用商户。

        Args:
            stock_id (str): 批次号。
            offset (int): 分页页码。
            limit (int): 分页大小。
            stock_creator_mch_id (str): 创建批次的商户号。

        Returns:
            GetMerchantsResponse: 包含 total_count、data、offset、limit 等字段。

        Notes:
            https://pay.weixin.qq.com/doc/v3/merchant/4012463358.md
        """
        return await self._arequest(
            "GET",
            f"/v3/marketing/favor/stocks/{segment(stock_id)}/merchants",
            params=parse_query(
                StockMerchantPageParams,
                {
                    "offset": offset,
                    "limit": limit,
                    "stock_creator_mchid": stock_creator_mch_id,
                },
            ),
            result_processor=response_parser(GetMerchantsResponse),
        )

    @renamed_keywords(stock_creator_mchid="stock_creator_mch_id")
    @validate_request
    async def get_items(
        self, *, stock_id: str, offset: int, limit: int, stock_creator_mch_id: str
    ) -> GetItemsResponse:
        """接口英文名：GET /v3/marketing/favor/stocks/{stock_id}/items.

        该接口用于查询代金券可用单品。

        Args:
            stock_id (str): 批次号。
            offset (int): 分页页码。
            limit (int): 分页大小。
            stock_creator_mch_id (str): 创建批次的商户号。

        Returns:
            GetItemsResponse: 包含 total_count、data、offset、limit 等字段。

        Notes:
            https://pay.weixin.qq.com/doc/v3/merchant/4012463442.md
        """
        return await self._arequest(
            "GET",
            f"/v3/marketing/favor/stocks/{segment(stock_id)}/items",
            params=parse_query(
                StockItemPageParams,
                {
                    "offset": offset,
                    "limit": limit,
                    "stock_creator_mchid": stock_creator_mch_id,
                },
            ),
            result_processor=response_parser(GetItemsResponse),
        )

    @validate_request
    async def get_refund_flow(self, *, stock_id: str) -> GetRefundFlowResponse:
        """接口英文名：GET /v3/marketing/favor/stocks/{stock_id}/refund-flow.

        该接口用于下载批次退款明细。

        Args:
            stock_id (str): 由当前商户创建的代金券批次 ID，支持全场券、单品券、立减券和折扣券。

        Returns:
            GetRefundFlowResponse: 包含 url、hash_value、hash_type。

        Notes:
            https://pay.weixin.qq.com/doc/v3/merchant/4012463523.md
        """
        return await self.client._send(
            "GET",
            self._url(f"/v3/marketing/favor/stocks/{segment(stock_id)}/refund-flow"),
            asynchronous=True,
            unsigned_success=True,
            result_processor=self._with_download_urls(
                response_parser(GetRefundFlowResponse), "url"
            ),
        )

    @validate_request
    async def get_use_flow(self, *, stock_id: str) -> GetUseFlowResponse:
        """接口英文名：GET /v3/marketing/favor/stocks/{stock_id}/use-flow.

        该接口用于下载批次核销明细。

        Args:
            stock_id (str): 由当前商户创建的代金券批次 ID，支持全场券、单品券、立减券和折扣券。

        Returns:
            GetUseFlowResponse: 包含 url、hash_value、hash_type。

        Notes:
            https://pay.weixin.qq.com/doc/v3/merchant/4012463585.md
        """
        return await self.client._send(
            "GET",
            self._url(f"/v3/marketing/favor/stocks/{segment(stock_id)}/use-flow"),
            asynchronous=True,
            unsigned_success=True,
            result_processor=self._with_download_urls(
                response_parser(GetUseFlowResponse), "url"
            ),
        )
