from typing import Optional

from wechat_sdk.core.request import validate_request
from wechat_sdk.core.responses import (
    AccountResponse,
    account_response_parser,
)
from wechat_sdk.store.api._api import StoreAPI
from wechat_sdk.store.models.leagueheadsupplier.balance import (
    GetBalanceResponse,
    GetFundsFlowDetailRequest,
    GetFundsFlowDetailResponse,
    GetFundsFlowListRequest,
    GetFundsFlowListResponse,
)


class BalanceAPI(StoreAPI):
    @validate_request
    def getbalance(self) -> AccountResponse[GetBalanceResponse]:
        """接口英文名：getbalance

        该接口用于获取机构账户余额。

        :returns: GetBalanceResponse 对象，包含 available_amount、pending_amount。仅返回操作状态时为 StatusResponse。
        :rtype: AccountResponse[GetBalanceResponse]

        https://developers.weixin.qq.com/doc/store/leagueheadsupplier/api/balance/api_getbalance.md
        """
        return self._request(
            "POST",
            "/channels/ec/league/headsupplier/funds/balance/get",
            result_processor=account_response_parser(GetBalanceResponse),
        )

    @validate_request
    def getfundsflowdetail(
        self, *, flow_id: str
    ) -> AccountResponse[GetFundsFlowDetailResponse]:
        """接口英文名：getfundsflowdetail

        该接口用于获取资金流水详情。

        :param flow_id: 流水id。
        :type flow_id: str
        :returns: GetFundsFlowDetailResponse 对象中的 funds_flow 表示流水信息。仅返回操作状态时为 StatusResponse。
        :rtype: AccountResponse[GetFundsFlowDetailResponse]

        https://developers.weixin.qq.com/doc/store/leagueheadsupplier/api/balance/api_getfundsflowdetail.md
        """
        return self._request(
            "POST",
            "/channels/ec/league/headsupplier/funds/flowdetail/get",
            json=GetFundsFlowDetailRequest(flow_id=flow_id).to_payload(),
            result_processor=account_response_parser(GetFundsFlowDetailResponse),
        )

    @validate_request
    def getfundsflowlist(
        self,
        *,
        page: Optional[int] = None,
        page_size: Optional[int] = 10,
        next_key: Optional[str] = None,
        start_time: Optional[int] = None,
        end_time: Optional[int] = None,
        funds_type: Optional[int] = None,
    ) -> AccountResponse[GetFundsFlowListResponse]:
        """接口英文名：getfundsflowlist

        该接口用于获取资金流水列表。

        :param page: 页码，从1开始。
        :type page: Optional[int]
        :param page_size: 页数，不填默认为10。
        :type page_size: Optional[int]
        :param next_key: 分页参数。
        :type next_key: Optional[str]
        :param start_time: 流水产生的开始时间。
        :type start_time: Optional[int]
        :param end_time: 流水产生的结束时间。
        :type end_time: Optional[int]
        :param funds_type: 资金类型, 1：提现，2：分账，3：联盟技术服务费，4：分账回退。
        :type funds_type: Optional[int]
        :returns: GetFundsFlowListResponse 对象，包含 flow_ids、has_more、next_key。仅返回操作状态时为 StatusResponse。
        :rtype: AccountResponse[GetFundsFlowListResponse]

        https://developers.weixin.qq.com/doc/store/leagueheadsupplier/api/balance/api_getfundsflowlist.md
        """
        return self._request(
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
            result_processor=account_response_parser(GetFundsFlowListResponse),
        )
