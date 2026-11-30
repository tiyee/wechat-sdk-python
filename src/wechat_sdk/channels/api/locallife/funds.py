from typing import Optional

from wechat_sdk.channels.api._api import ChannelsAPI
from wechat_sdk.channels.models.locallife.funds import (
    GetFundsFlowListRequest,
    GetFundsFlowListResponse,
    GetVoucherBillListRequest,
    GetVoucherBillListResponse,
)
from wechat_sdk.core.request import validate_request
from wechat_sdk.core.responses import (
    AccountResponse,
    account_response_parser,
)


class FundsAPI(ChannelsAPI):
    @validate_request
    def getfundsflowlist(
        self,
        *,
        page: Optional[int] = None,
        page_size: Optional[int] = 10,
        next_key: Optional[str] = None,
        start_time: Optional[int] = None,
        end_time: Optional[int] = None,
        transaction_id: Optional[str] = None,
    ) -> AccountResponse[GetFundsFlowListResponse]:
        """接口英文名：getfundsflowlist

        该接口用于获取资金流水列表。

        :param page: 页码，从1开始。
        :type page: Optional[int]
        :param page_size: 页数，不填默认为10。
        :type page_size: Optional[int]
        :param next_key: 分页参数。
        :type next_key: Optional[str]
        :param start_time: 流水产生的开始时间，uinx时间戳。
        :type start_time: Optional[int]
        :param end_time: 流水产生的结束时间，unix时间戳。
        :type end_time: Optional[int]
        :param transaction_id: 支付单号。
        :type transaction_id: Optional[str]
        :returns: GetFundsFlowListResponse 对象，包含 flow_ids、has_more、next_key。仅返回操作状态时为 StatusResponse。
        :rtype: AccountResponse[GetFundsFlowListResponse]

        https://developers.weixin.qq.com/doc/channels/api/locallife/funds/api_getfundsflowlist.md
        """
        return self._request(
            "POST",
            "/channels/ec/funds/getfundsflowlist",
            json=GetFundsFlowListRequest(
                page=page,
                page_size=page_size,
                next_key=next_key,
                start_time=start_time,
                end_time=end_time,
                transaction_id=transaction_id,
            ).to_payload(),
            result_processor=account_response_parser(GetFundsFlowListResponse),
        )

    @validate_request
    def getvoucherbilllist(
        self, *, product_id: str, bill_date: str, page_size: int, page_ctx: str
    ) -> AccountResponse[GetVoucherBillListResponse]:
        """接口英文名：getvoucherbilllist

        该接口用于按商品和账单日期查询团购券账单。

        :param product_id: 通过本地生活api创建的商品id。
        :type product_id: str
        :param bill_date: 账单日期，券发起核销时间。
        :type bill_date: str
        :param page_size: 页大小。
        :type page_size: int
        :param page_ctx: 翻页上下文，第一次请求填空，后续请求值为上次请求的返回。
        :type page_ctx: str
        :returns: GetVoucherBillListResponse 对象，包含 bill_list、page_ctx。仅返回操作状态时为 StatusResponse。
        :rtype: AccountResponse[GetVoucherBillListResponse]

        https://developers.weixin.qq.com/doc/channels/api/locallife/funds/api_getvoucherbilllist.md
        """
        return self._request(
            "POST",
            "/channels/ec/voucher/get_bill_list",
            json=GetVoucherBillListRequest(
                product_id=product_id,
                bill_date=bill_date,
                page_size=page_size,
                page_ctx=page_ctx,
            ).to_payload(),
            result_processor=account_response_parser(GetVoucherBillListResponse),
        )
