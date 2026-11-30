from typing import Optional

from wechat_sdk.core.request import JSON, validate_request
from wechat_sdk.core.responses import (
    AccountResponse,
    account_response_parser,
)
from wechat_sdk.store.api._api import StoreAPI
from wechat_sdk.store.models.leagueheadsupplier.sharer.clue import (
    GetClueListRequest,
    GetClueListResponse,
    GetClueRequest,
    GetClueResponse,
)


class ClueAPI(StoreAPI):
    @validate_request
    def getclue(
        self, *, order_id: str, sku_id: str
    ) -> AccountResponse[GetClueResponse]:
        """接口英文名：getclue

        该接口用于推客机构获取内容推广的自营商品订单详情。

        :param order_id: 订单号，可从推客机构获取内容推广的自营商品订单列表获得。
        :type order_id: str
        :param sku_id: 商品skuid，可从推客机构获取内容推广的自营商品订单列表获得。
        :type sku_id: str
        :returns: GetClueResponse 对象中的 commssion_clue 表示线索订单结构。仅返回操作状态时为 StatusResponse。
        :rtype: AccountResponse[GetClueResponse]

        https://developers.weixin.qq.com/doc/store/leagueheadsupplier/api/sharer/clue/api_getclue.md
        """
        return self._request(
            "POST",
            "/channels/ec/league/headsupplier/clue/get",
            json=GetClueRequest(order_id=order_id, sku_id=sku_id).to_payload(),
            result_processor=account_response_parser(GetClueResponse),
        )

    @validate_request
    def getcluelist(
        self,
        *,
        create_time_range: JSON,
        page_size: int,
        appid: Optional[str] = None,
        sharer_appid: Optional[str] = None,
        next_key: Optional[str] = None,
    ) -> AccountResponse[GetClueListResponse]:
        """接口英文名：getcluelist

        该接口用于推客机构获取内容推广的自营商品订单列表。

        :param create_time_range: 佣金单创建时间范围。

            - start_time（数值，开始时间，秒级时间戳）
            - end_time（数值，结束时间，秒级时间戳）

        :type create_time_range: JSON
        :param page_size: 单页数量（不超过100）。
        :type page_size: int
        :param appid: 线索订单所属小店appid。
        :type appid: Optional[str]
        :param sharer_appid: 用于查询推客，或者达人平台产生的订单数据。
        :type sharer_appid: Optional[str]
        :param next_key: 由上次请求返回，顺序翻页时需要传入, 会从上次返回的结果往后翻一页。
        :type next_key: Optional[str]
        :returns: GetClueListResponse 对象，包含 list、next_key、has_more。仅返回操作状态时为 StatusResponse。
        :rtype: AccountResponse[GetClueListResponse]

        https://developers.weixin.qq.com/doc/store/leagueheadsupplier/api/sharer/clue/api_getcluelist.md
        """
        return self._request(
            "POST",
            "/channels/ec/league/headsupplier/clue/list/get",
            json=GetClueListRequest(
                appid=appid,
                sharer_appid=sharer_appid,
                create_time_range=create_time_range,
                page_size=page_size,
                next_key=next_key,
            ).to_payload(),
            result_processor=account_response_parser(GetClueListResponse),
        )
