# Generated from src/store/api/league_head_supplier/balance.py by tools/generate_aio_api.py.
"""微信小店团长与供货商余额接口."""

from typing import Optional

from ....core.request import validate_request
from ....core.responses import response_parser
from ...models.league_head_supplier.balance import (
    GetBalanceResponse,
    GetFundsFlowDetailRequest,
    GetFundsFlowDetailResponse,
    GetFundsFlowListRequest,
    GetFundsFlowListResponse,
)
from .._api import StoreAPI


class BalanceAPI(StoreAPI):
    """微信小店团长与供货商余额接口."""

    @validate_request
    async def get_balance(self) -> GetBalanceResponse:
        """接口英文名：getbalance.

        该接口用于获取机构账户余额。

        Returns:
            GetBalanceResponse: 包含 available_amount、pending_amount。

        Notes:
            https://developers.weixin.qq.com/doc/store/leagueheadsupplier/api/balance/api_getbalance.md
        """
        return await self._arequest(
            "POST",
            "/channels/ec/league/headsupplier/funds/balance/get",
            result_processor=response_parser(GetBalanceResponse),
        )

    @validate_request
    async def get_funds_flow_detail(
        self, *, flow_id: str
    ) -> GetFundsFlowDetailResponse:
        """接口英文名：getfundsflowdetail.

        该接口用于获取资金流水详情。

        Args:
            flow_id (str): 流水id。

        Returns:
            GetFundsFlowDetailResponse: funds_flow 表示流水信息。

        Notes:
            https://developers.weixin.qq.com/doc/store/leagueheadsupplier/api/balance/api_getfundsflowdetail.md
        """
        return await self._arequest(
            "POST",
            "/channels/ec/league/headsupplier/funds/flowdetail/get",
            json=GetFundsFlowDetailRequest(flow_id=flow_id).to_payload(),
            result_processor=response_parser(GetFundsFlowDetailResponse),
        )

    @validate_request
    async def get_funds_flow_list(
        self,
        *,
        page: Optional[int] = None,
        page_size: Optional[int] = 10,
        next_key: Optional[str] = None,
        start_time: Optional[int] = None,
        end_time: Optional[int] = None,
        funds_type: Optional[int] = None,
    ) -> GetFundsFlowListResponse:
        """接口英文名：getfundsflowlist.

        该接口用于获取资金流水列表。

        Args:
            page (Optional[int]): 页码，从1开始。
            page_size (Optional[int]): 页数，不填默认为10。
            next_key (Optional[str]): 分页参数。
            start_time (Optional[int]): 流水产生的开始时间。
            end_time (Optional[int]): 流水产生的结束时间。
            funds_type (Optional[int]): 资金类型, 1：提现，2：分账，3：联盟技术服务费，4：分账回退。

        Returns:
            GetFundsFlowListResponse: 包含 flow_ids、has_more、next_key。

        Notes:
            https://developers.weixin.qq.com/doc/store/leagueheadsupplier/api/balance/api_getfundsflowlist.md
        """
        return await self._arequest(
            "POST",
            "/channels/ec/league/headsupplier/funds/flowlist/get",
            json=GetFundsFlowListRequest(
                page=page,
                page_size=page_size,
                next_key=next_key,
                start_time=start_time,
                end_time=end_time,
                funds_type=funds_type,
            ).to_payload(),
            result_processor=response_parser(GetFundsFlowListResponse),
        )
