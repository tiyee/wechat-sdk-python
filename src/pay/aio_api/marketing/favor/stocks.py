# Generated from src/pay/api/marketing/favor/stocks.py by tools/generate_aio_api.py.
from typing import Optional

from wechat_sdk.core.request import parse_query, renamed_keywords, validate_request
from wechat_sdk.core.responses import response_parser
from wechat_sdk.pay._resource import PayResource, segment
from wechat_sdk.pay.models.marketing.favor.stocks import (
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
    @renamed_keywords(stock_creator_mchid="stock_creator_mch_id")
    @validate_request
    async def start(self, *, stock_id: str, stock_creator_mch_id: str) -> StartResponse:
        """接口英文名：POST /v3/marketing/favor/stocks/{stock_id}/start

        该接口用于激活代金券批次。

        :param stock_id: 批次号。
        :type stock_id: str
        :param stock_creator_mch_id: 创建批次的商户号。
        :type stock_creator_mch_id: str
        :returns: StartResponse 对象，包含 start_time、stock_id。
        :rtype: StartResponse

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
        """接口英文名：POST /v3/marketing/favor/stocks/{stock_id}/pause

        该接口用于暂停代金券批次。

        :param stock_id: 批次号。
        :type stock_id: str
        :param stock_creator_mch_id: 创建批次的商户号。
        :type stock_creator_mch_id: str
        :returns: PauseResponse 对象，包含 pause_time、stock_id。
        :rtype: PauseResponse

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
        """接口英文名：POST /v3/marketing/favor/stocks/{stock_id}/restart

        该接口用于重启代金券批次。

        :param stock_id: 批次号。
        :type stock_id: str
        :param stock_creator_mch_id: 创建批次的商户号。
        :type stock_creator_mch_id: str
        :returns: RestartResponse 对象，包含 restart_time、stock_id。
        :rtype: RestartResponse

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
        """接口英文名：GET /v3/marketing/favor/stocks

        该接口用于条件查询批次列表。

        :param offset: 分页页码。
        :type offset: int
        :param limit: 分页大小。
        :type limit: int
        :param stock_creator_mch_id: 创建批次的商户号。
        :type stock_creator_mch_id: str
        :param create_start_time: 起始时间。
        :type create_start_time: Optional[str]
        :param create_end_time: 终止时间。
        :type create_end_time: Optional[str]
        :param status: 批次状态。
        :type status: Optional[str]
        :returns: GetStocksResponse 对象，包含 total_count、data、limit、offset。
        :rtype: GetStocksResponse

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
        """接口英文名：GET /v3/marketing/favor/stocks/{stock_id}

        该接口用于查询批次详情。

        :param stock_id: 批次号。
        :type stock_id: str
        :param stock_creator_mch_id: 创建批次的商户号。
        :type stock_creator_mch_id: str
        :returns: GetStockResponse 对象，包含 stock_id、stock_creator_mch_id、stock_name、status 等字段。
        :rtype: GetStockResponse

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
        """接口英文名：GET /v3/marketing/favor/stocks/{stock_id}/merchants

        该接口用于查询代金券可用商户。

        :param stock_id: 批次号。
        :type stock_id: str
        :param offset: 分页页码。
        :type offset: int
        :param limit: 分页大小。
        :type limit: int
        :param stock_creator_mch_id: 创建批次的商户号。
        :type stock_creator_mch_id: str
        :returns: GetMerchantsResponse 对象，包含 total_count、data、offset、limit 等字段。
        :rtype: GetMerchantsResponse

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
        """接口英文名：GET /v3/marketing/favor/stocks/{stock_id}/items

        该接口用于查询代金券可用单品。

        :param stock_id: 批次号。
        :type stock_id: str
        :param offset: 分页页码。
        :type offset: int
        :param limit: 分页大小。
        :type limit: int
        :param stock_creator_mch_id: 创建批次的商户号。
        :type stock_creator_mch_id: str
        :returns: GetItemsResponse 对象，包含 total_count、data、offset、limit 等字段。
        :rtype: GetItemsResponse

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
        """接口英文名：GET /v3/marketing/favor/stocks/{stock_id}/refund-flow

        该接口用于下载批次退款明细。

        :param stock_id: 由当前商户创建的代金券批次 ID，支持全场券、单品券、立减券和折扣券。
        :type stock_id: str
        :returns: GetRefundFlowResponse 对象，包含 url、hash_value、hash_type。
        :rtype: GetRefundFlowResponse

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
        """接口英文名：GET /v3/marketing/favor/stocks/{stock_id}/use-flow

        该接口用于下载批次核销明细。

        :param stock_id: 由当前商户创建的代金券批次 ID，支持全场券、单品券、立减券和折扣券。
        :type stock_id: str
        :returns: GetUseFlowResponse 对象，包含 url、hash_value、hash_type。
        :rtype: GetUseFlowResponse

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
