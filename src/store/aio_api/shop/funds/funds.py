# Generated from src/store/api/shop/funds/funds.py by tools/generate_aio_api.py.
"""微信小店资金管理接口."""

from typing import Optional

from .....core.request import JSON, validate_request
from .....core.responses import response_parser
from ....models.shop.funds.funds import (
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
from ..._api import StoreAPI


class FundsAPI(StoreAPI):
    """微信小店资金管理接口."""

    @validate_request
    async def get_balance(self) -> GetBalanceResponse:
        """接口英文名：getbalance.

        该接口用于获取账户余额。

        Returns:
            GetBalanceResponse: 包含 available_amount、pending_amount、sub_mch_id。

        Notes:
            https://developers.weixin.qq.com/doc/store/shop/API/funds/funds/api_getbalance.md
        """
        return await self._arequest(
            "POST",
            "/channels/ec/funds/getbalance",
            result_processor=response_parser(GetBalanceResponse),
        )

    @validate_request
    async def get_bank_acct(self) -> GetBankAcctResponse:
        """接口英文名：getbankacct.

        该接口用于获取结算账户。

        Returns:
            GetBankAcctResponse: 包含 account_info 的 GetBankAcctResponse 对象。

        Notes:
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
        """接口英文名：getfundsflowdetail.

        该接口用于获取资金流水详情。

        Args:
            flow_id (str): 流水id，可通过获取资金流水列表获取。

        Returns:
            GetFundsFlowDetailResponse: funds_flow 表示流水信息。

        Notes:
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
        """接口英文名：getfundsflowlist.

        该接口用于获取资金流水列表。

        Args:
            page (Optional[int]): 页码，从1开始。
            page_size (Optional[int]): 页数，不填默认为10。
            next_key (Optional[str]): 分页参数。
            start_time (Optional[int]): 流水产生的开始时间，uinx时间戳。
            end_time (Optional[int]): 流水产生的结束时间，unix时间戳。
            transaction_id (Optional[str]): 支付单号。

        Returns:
            GetFundsFlowListResponse: 包含 flow_ids、has_more、next_key。

        Notes:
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
        """接口英文名：getwithdrawdetail.

        该接口用于获取提现记录。

        Args:
            withdraw_id (str): 提现单号，可从获取提现记录列表接口获取。

        Returns:
            GetWithdrawDetailResponse: 包含 amount、create_time、update_time、reason 等字段。

        Notes:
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
        """接口英文名：getwithdrawlist.

        该接口用于获取提现记录列表。

        Args:
            page_num (int): 页码。
            page_size (int): 每页大小。
            start_time (Optional[int]): 开始时间。
            end_time (Optional[int]): 结束时间。

        Returns:
            GetWithdrawListResponse: 包含 withdraw_ids、total_num。

        Notes:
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
        """接口英文名：setbankacct.

        该接口用于修改结算账户。

        Args:
            account_info (JSON): 账号信息。

                - bank_account_type（str，账户类型,企业类型只能绑定对公账户，个体工商户可以绑定对公或者对私账户）
                - account_bank（str）
                - bank_address_code（str）
                - bank_branch_id（str）
                - bank_name（str）
                - account_number（str，银行账号）
                - account_bank4show（str，开户银行名称前端展示值（为空时默认用account_bank字段））
                - account_name（str）

        Returns:
            StatusResponse: 记录微信返回的操作状态。errcode 为非零值时，客户端抛出接口异常。

        Notes:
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
        """接口英文名：submitwithdraw.

        该接口用于提交小店账户的提现申请。

        Args:
            amount (int): 提现金额（单位：分）。
            remark (Optional[str]): 提现备注。
            bank_memo (Optional[str]): 银行附言。

        Returns:
            SubmitWithdrawResponse: 包含 withdraw_id、qr_code_ticket。

        Notes:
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
        """接口英文名：listorderflow.

        该接口用于查询订单流水列表。

        Args:
            order_settle_state (int): 订单结算状态。
            order_state (Optional[int]): 订单状态。
            order_pay_method (Optional[int]): 订单支付方式。
            order_id (Optional[str]): 指定订单id查询。
            pagination_info (Optional[JSON]): 分页信息。

                - limit（数值，页大小, 最大值100）
                - offset（数值，偏移量）
                - use_page_ctx（bool）
                - page_ctx（str，分页上下文，每次翻页传入上一页回参的 page_ctx，第一页可不传或者传空字符串）
            order_create_time_range (Optional[JSON]): 订单创建时间范围。

                - begin（时间戳，起始时间，闭区间）
                - end（时间戳，结束时间，开区间）

        Returns:
            ListOrderFlowResponse: 包含 total_count、data_list、page_ctx。

        Notes:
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
