# Generated from src/store/api/shop/funds/funds.py by tools/generate_aio_api.py.
from typing import Optional

from wechat_sdk.core.request import JSON, validate_request
from wechat_sdk.core.responses import response_parser
from wechat_sdk.store.aio_api._api import StoreAPI
from wechat_sdk.store.models.shop.funds.funds import (
    GetBalanceResponse,
    GetBankAcctResponse,
    GetFundsFlowDetailRequest,
    GetFundsFlowDetailResponse,
    GetFundsFlowListRequest,
    GetFundsFlowListResponse,
    GetWithdrawDetailRequest,
    GetWithdrawDetailResponse,
    GetWithdrawListRequest,
    GetWithdrawListResponse,
    ListOrderFlowRequest,
    ListOrderFlowResponse,
    SetBankAcctRequest,
    StatusResponse,
    SubmitWithdrawRequest,
    SubmitWithdrawResponse,
)


class FundsAPI(StoreAPI):
    @validate_request
    async def get_balance(self) -> GetBalanceResponse:
        """接口英文名：getbalance

        该接口用于获取账户余额。

        :returns: GetBalanceResponse 对象，包含 available_amount、pending_amount、sub_mch_id。
        :rtype: GetBalanceResponse

        https://developers.weixin.qq.com/doc/store/shop/API/funds/funds/api_getbalance.md
        """
        return await self._arequest(
            "POST",
            "/channels/ec/funds/getbalance",
            result_processor=response_parser(GetBalanceResponse),
        )

    @validate_request
    async def get_bank_acct(self) -> GetBankAcctResponse:
        """接口英文名：getbankacct

        该接口用于获取结算账户。

        :returns: 包含 account_info 的 GetBankAcctResponse 对象。
        :rtype: GetBankAcctResponse

        https://developers.weixin.qq.com/doc/store/shop/API/funds/funds/api_getbankacct.md
        """
        return await self._arequest(
            "POST",
            "/channels/ec/funds/getbankacct",
            result_processor=response_parser(GetBankAcctResponse),
        )

    @validate_request
    async def get_funds_flow_detail(
        self, *, flow_id: str
    ) -> GetFundsFlowDetailResponse:
        """接口英文名：getfundsflowdetail

        该接口用于获取资金流水详情。

        :param flow_id: 流水id，可通过获取资金流水列表获取。
        :type flow_id: str
        :returns: GetFundsFlowDetailResponse 对象中的 funds_flow 表示流水信息。
        :rtype: GetFundsFlowDetailResponse

        https://developers.weixin.qq.com/doc/store/shop/API/funds/funds/api_getfundsflowdetail.md
        """
        return await self._arequest(
            "POST",
            "/channels/ec/funds/getfundsflowdetail",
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
        transaction_id: Optional[str] = None,
    ) -> GetFundsFlowListResponse:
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
        :returns: GetFundsFlowListResponse 对象，包含 flow_ids、has_more、next_key。
        :rtype: GetFundsFlowListResponse

        https://developers.weixin.qq.com/doc/store/shop/API/funds/funds/api_getfundsflowlist.md
        """
        return await self._arequest(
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
            result_processor=response_parser(GetFundsFlowListResponse),
        )

    @validate_request
    async def get_withdraw_detail(
        self, *, withdraw_id: str
    ) -> GetWithdrawDetailResponse:
        """接口英文名：getwithdrawdetail

        该接口用于获取提现记录。

        :param withdraw_id: 提现单号，可从获取提现记录列表接口获取。
        :type withdraw_id: str
        :returns: GetWithdrawDetailResponse 对象，包含 amount、create_time、update_time、reason 等字段。
        :rtype: GetWithdrawDetailResponse

        https://developers.weixin.qq.com/doc/store/shop/API/funds/funds/api_getwithdrawdetail.md
        """
        return await self._arequest(
            "POST",
            "/channels/ec/funds/getwithdrawdetail",
            json=GetWithdrawDetailRequest(withdraw_id=withdraw_id).to_payload(),
            result_processor=response_parser(GetWithdrawDetailResponse),
        )

    @validate_request
    async def get_withdraw_list(
        self,
        *,
        page_num: int,
        page_size: int,
        start_time: Optional[int] = None,
        end_time: Optional[int] = None,
    ) -> GetWithdrawListResponse:
        """接口英文名：getwithdrawlist

        该接口用于获取提现记录列表。

        :param page_num: 页码。
        :type page_num: int
        :param page_size: 每页大小。
        :type page_size: int
        :param start_time: 开始时间。
        :type start_time: Optional[int]
        :param end_time: 结束时间。
        :type end_time: Optional[int]
        :returns: GetWithdrawListResponse 对象，包含 withdraw_ids、total_num。
        :rtype: GetWithdrawListResponse

        https://developers.weixin.qq.com/doc/store/shop/API/funds/funds/api_getwithdrawlist.md
        """
        return await self._arequest(
            "POST",
            "/channels/ec/funds/getwithdrawlist",
            json=GetWithdrawListRequest(
                page_num=page_num,
                page_size=page_size,
                start_time=start_time,
                end_time=end_time,
            ).to_payload(),
            result_processor=response_parser(GetWithdrawListResponse),
        )

    @validate_request
    async def set_bank_acct(self, *, account_info: JSON) -> StatusResponse:
        """接口英文名：setbankacct

        该接口用于修改结算账户。

        :param account_info: 账号信息。

            - bank_account_type（str，账户类型,企业类型只能绑定对公账户，个体工商户可以绑定对公或者对私账户）
            - account_bank（str）
            - bank_address_code（str）
            - bank_branch_id（str）
            - bank_name（str）
            - account_number（str，银行账号）
            - account_bank4show（str，开户银行名称前端展示值（为空时默认用account_bank字段））
            - account_name（str）

        :type account_info: JSON
        :returns: StatusResponse 对象，记录微信返回的操作状态。errcode 为非零值时，客户端抛出接口异常。
        :rtype: StatusResponse

        https://developers.weixin.qq.com/doc/store/shop/API/funds/funds/api_setbankacct.md
        """
        return await self._arequest(
            "POST",
            "/channels/ec/funds/setbankacct",
            json=SetBankAcctRequest(account_info=account_info).to_payload(),
            result_processor=response_parser(StatusResponse),
        )

    @validate_request
    async def submit_withdraw(
        self,
        *,
        amount: int,
        remark: Optional[str] = None,
        bank_memo: Optional[str] = None,
    ) -> SubmitWithdrawResponse:
        """接口英文名：submitwithdraw

        该接口用于提交小店账户的提现申请。

        :param amount: 提现金额（单位：分）。
        :type amount: int
        :param remark: 提现备注。
        :type remark: Optional[str]
        :param bank_memo: 银行附言。
        :type bank_memo: Optional[str]
        :returns: SubmitWithdrawResponse 对象，包含 withdraw_id、qr_code_ticket。
        :rtype: SubmitWithdrawResponse

        https://developers.weixin.qq.com/doc/store/shop/API/funds/funds/api_submitwithdraw.md
        """
        return await self._arequest(
            "POST",
            "/channels/ec/funds/submitwithdraw",
            json=SubmitWithdrawRequest(
                amount=amount, remark=remark, bank_memo=bank_memo
            ).to_payload(),
            result_processor=response_parser(SubmitWithdrawResponse),
        )

    @validate_request
    async def list_order_flow(
        self,
        *,
        order_settle_state: int,
        order_state: Optional[int] = None,
        order_pay_method: Optional[int] = None,
        order_id: Optional[str] = None,
        pagination_info: Optional[JSON] = None,
        order_create_time_range: Optional[JSON] = None,
    ) -> ListOrderFlowResponse:
        """接口英文名：listorderflow

        该接口用于查询订单流水列表。

        :param order_settle_state: 订单结算状态。
        :type order_settle_state: int
        :param order_state: 订单状态。
        :type order_state: Optional[int]
        :param order_pay_method: 订单支付方式。
        :type order_pay_method: Optional[int]
        :param order_id: 指定订单id查询。
        :type order_id: Optional[str]
        :param pagination_info: 分页信息。

            - limit（数值，页大小, 最大值100）
            - offset（数值，偏移量）
            - use_page_ctx（bool）
            - page_ctx（str，分页上下文，每次翻页传入上一页回参的 page_ctx，第一页可不传或者传空字符串）

        :type pagination_info: Optional[JSON]
        :param order_create_time_range: 订单创建时间范围。

            - begin（时间戳，起始时间，闭区间）
            - end（时间戳，结束时间，开区间）

        :type order_create_time_range: Optional[JSON]
        :returns: ListOrderFlowResponse 对象，包含 total_count、data_list、page_ctx。
        :rtype: ListOrderFlowResponse

        https://developers.weixin.qq.com/doc/store/shop/API/funds/funds/api_listorderflow.md
        """
        return await self._arequest(
            "POST",
            "/channels/ec/funds/listorderflow",
            json=ListOrderFlowRequest(
                order_settle_state=order_settle_state,
                order_state=order_state,
                order_pay_method=order_pay_method,
                order_id=order_id,
                pagination_info=pagination_info,
                order_create_time_range=order_create_time_range,
            ).to_payload(),
            result_processor=response_parser(ListOrderFlowResponse),
        )
