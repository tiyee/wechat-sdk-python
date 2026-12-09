from typing import Annotated, Optional

from pydantic import Field

from .....core.models import (
    BaseRequest,
    BaseResponse,
    JSONNumber,
    JSONObject,
    JSONValue,
    RequestFields,
    RequestObject,
)
from .....core.models import StatusResponse as StatusResponse


class AccountInfoFields(RequestFields, total=False):
    bank_account_type: Optional[str]
    account_bank: Optional[str]
    bank_address_code: Optional[str]
    bank_branch_id: Optional[str]
    bank_name: Optional[str]
    account_number: Optional[str]
    account_bank4show: Optional[str]
    account_name: Optional[str]


class OrderFlowPagination(RequestFields, total=False):
    limit: Optional[Annotated[int, Field(le=100)]]


class GetBalanceResponse(BaseResponse):
    available_amount: Optional[JSONNumber] = Field(None, description="可提现余额")
    pending_amount: Optional[JSONNumber] = Field(None, description="待结算余额")
    sub_mch_id: Optional[str] = Field(None, alias="sub_mchid", description="二级商户号")


class GetBankAcctAccountInfo(BaseResponse):
    bank_account_type: Optional[str] = Field(None, description="账户类型")
    account_bank: Optional[str] = Field(None, description="开户银行")
    bank_address_code: Optional[str] = Field(None, description="开户银行省市编码")
    bank_branch_id: Optional[str] = Field(None, description="开户银行联行号")
    bank_name: Optional[str] = Field(None, description="开户银行全称")
    account_number: Optional[str] = Field(None, description="银行账号")
    account_name: Optional[str] = Field(None, description="账户名称")


class GetBankAcctResponse(BaseResponse):
    account_info: Optional[GetBankAcctAccountInfo] = Field(
        None, description="银行账户信息"
    )


class GetFundsFlowDetailFundsFlowRelatedInfoList(BaseResponse):
    related_type: Optional[int] = Field(
        None,
        description="关联类型, 1 订单， 2售后，3 提现，4 运费险， 5 服务保障， 6 送礼物, 7 群送礼关联订单号列表, 8 同城配送门店 id，12 平台补贴",
    )
    order_id: Optional[str] = Field(None, description="关联订单号")
    after_sale_id: Optional[str] = Field(
        None, alias="aftersale_id", description="关联售后单号"
    )
    withdraw_id: Optional[str] = Field(None, description="关联提现单号")
    bookkeeping_time: Optional[str] = Field(None, description="记账时间")
    insurance_id: Optional[str] = Field(None, description="关联运费险单号")
    transaction_id: Optional[str] = Field(None, description="关联支付单号")
    guarantee_id: Optional[int] = Field(None, description="关联保障单号")
    present_id: Optional[int] = Field(None, description="关联礼物单号")
    group_present_sub_order_id_list: Optional[str] = Field(
        None,
        description='群送礼关联订单号列表（群礼物与订单之间是一对多关系，因此多个订单号通过","来分隔）',
    )
    intra_city_shop_id: Optional[int] = Field(None, description="同城配送门店 id")


class GetFundsFlowDetailFundsFlow(BaseResponse):
    flow_id: Optional[str] = Field(None, description="流水id")
    funds_type: Optional[int] = Field(None, description="资金类型")
    flow_type: Optional[int] = Field(None, description="流水类型, 1 收入，2 支出")
    amount: Optional[JSONNumber] = Field(None, description="流水金额")
    balance: Optional[JSONNumber] = Field(None, description="余额")
    related_info_list: Optional[list[GetFundsFlowDetailFundsFlowRelatedInfoList]] = (
        Field(None, description="流水关联信息")
    )
    bookkeeping_time: Optional[str] = Field(None, description="记账时间")
    remark: Optional[str] = Field(None, description="备注")
    funds_type_desc: Optional[str] = Field(None, description="资金类型描述")


class GetFundsFlowDetailResponse(BaseResponse):
    funds_flow: Optional[GetFundsFlowDetailFundsFlow] = Field(
        None, description="流水信息"
    )


class GetFundsFlowListResponse(BaseResponse):
    flow_ids: Optional[list[str]] = Field(None, description="流水单号列表")
    has_more: Optional[bool] = Field(None, description="是否还有下一页")
    next_key: Optional[str] = Field(None, description="分页参数，深翻页时使用")


class GetWithdrawDetailResponse(BaseResponse):
    amount: Optional[JSONNumber] = Field(None, description="金额（分）")
    create_time: Optional[int] = Field(None, description="创建时间")
    update_time: Optional[int] = Field(None, description="更新时间")
    reason: Optional[str] = Field(None, description="失败原因")
    remark: Optional[str] = Field(None, description="备注")
    bank_memo: Optional[str] = Field(None, description="银行附言")
    bank_name: Optional[str] = Field(None, description="银行名称")
    bank_num: Optional[str] = Field(None, description="银行账户")
    status: Optional[str] = Field(None, description="提现状态")


class GetWithdrawListResponse(BaseResponse):
    withdraw_ids: Optional[list[str]] = Field(None, description="提现单号列表")
    total_num: Optional[int] = Field(None, description="提现单号总数")


class SubmitWithdrawResponse(BaseResponse):
    withdraw_id: Optional[str] = Field(
        None, description="二维码ticket,可用于获取二维码和查询二维码状态"
    )
    qr_code_ticket: Optional[str] = Field(
        None, alias="qrcode_ticket", description="提现单号"
    )


class ListOrderFlowDataListProductListParamList(BaseResponse):
    key: Optional[str] = Field(None, description="规格名称")
    value: Optional[str] = Field(None, description="规格值")


class ListOrderFlowDataListProductList(BaseResponse):
    product_id: Optional[int] = Field(None, description="商品id")
    param_list: Optional[list[ListOrderFlowDataListProductListParamList]] = Field(
        None, description="商品规格列表"
    )
    sale_price: Optional[int] = Field(None, description="商品销售价格,单位分")
    count: Optional[int] = Field(None, description="商品数量")
    product_name: Optional[str] = Field(None, description="商品名称")
    is_gift: Optional[bool] = Field(None, description="是否赠品")


class ListOrderFlowDataListPostSettlementExpense(BaseResponse):
    buyer_refund_amount: Optional[JSONNumber] = Field(None, description="买家退款")
    platform_discount_refund_amount: Optional[JSONNumber] = Field(
        None, description="平台优惠退款金额"
    )
    promoter_refund_amount: Optional[JSONNumber] = Field(
        None, description="达人退款金额"
    )
    freight_insurance_make_up_amount: Optional[JSONNumber] = Field(
        None, description="运费险保费"
    )
    freight_insurance_make_up_settle_state: Optional[JSONNumber] = Field(
        None, description="运费险补缴本单结算状态"
    )
    freight_insurance_make_up_order_id: Optional[int] = Field(
        None, description="运费险补缴本单的订单id"
    )


class ListOrderFlowDataListSupplierPlatformCommission(BaseResponse):
    settle_amount: Optional[JSONNumber] = Field(None, description="(预计)结算金额")
    settle_time: Optional[int] = Field(None, description="(预计)结算时间,单位(s)")
    settle_state: Optional[JSONNumber] = Field(None, description="结算状态")


class ListOrderFlowDataList(BaseResponse):
    order_id: Optional[str] = Field(None, description="订单id")
    order_state: Optional[JSONNumber] = Field(None, description="订单状态")
    order_settle_state: Optional[JSONNumber] = Field(None, description="订单结算状态")
    order_create_time: Optional[int] = Field(None, description="订单创建时间,单位(s)")
    order_paid_time: Optional[int] = Field(None, description="订单支付时间,单位(s)")
    order_pay_method: Optional[JSONNumber] = Field(None, description="订单支付方式")
    order_type: Optional[int] = Field(None, description="订单类型")
    mch_received_amount: Optional[JSONNumber] = Field(
        None, description="商户实收金额,单位(分)"
    )
    expense_amount: Optional[JSONNumber] = Field(None, description="支出金额,单位(分)")
    mch_settle_amount: Optional[JSONNumber] = Field(
        None, description="(预计)结算金额,单位(分)"
    )
    mch_settle_time: Optional[int] = Field(None, description="(预计)商家货款结算时间")
    product_list: Optional[list[ListOrderFlowDataListProductList]] = Field(
        None, description="商品列表"
    )
    product_total_amount: Optional[int] = Field(None, description="商品总金额,单位(分)")
    freight_amount: Optional[JSONNumber] = Field(None, description="运费金额,单位(分)")
    change_down_price: Optional[int] = Field(None, description="改价金额,单位(分)")
    mch_discount_amount: Optional[JSONNumber] = Field(
        None, description="商户优惠金额,单位(分)"
    )
    score_discount_amount: Optional[JSONNumber] = Field(
        None, description="积分抵扣金额,单位(分)"
    )
    buyer_paid_amount: Optional[JSONNumber] = Field(
        None, description="用户实付金额,单位(分)"
    )
    promoter_discount_amount: Optional[JSONNumber] = Field(
        None, description="达人优惠金额,单位(分)"
    )
    platform_discount_amount: Optional[JSONNumber] = Field(
        None, description="平台优惠金额,单位(分)"
    )
    national_subsidy_discount_amount: Optional[JSONNumber] = Field(
        None, description="国家补贴金额,单位(分)"
    )
    freight_make_up_amount: Optional[JSONNumber] = Field(None, description="补交运费")
    cross_shop_discount_amount: Optional[JSONNumber] = Field(
        None, description="跨店优惠金额,单位(分)"
    )
    buyer_refund_amount: Optional[JSONNumber] = Field(
        None, description="用户退款金额,单位(分)"
    )
    platform_discount_refund_amount: Optional[JSONNumber] = Field(
        None, description="(预计)平台优惠退款金额,单位(分)"
    )
    promoter_discount_refund_amount: Optional[JSONNumber] = Field(
        None, description="达人优惠退款金额,单位(分)"
    )
    original_platform_commission_amount: Optional[JSONNumber] = Field(
        None, description="原技术服务费,单位(分)"
    )
    platform_commission_amount: Optional[JSONNumber] = Field(
        None, description="(预计)技术服务费,单位(分)"
    )
    freight_insurance_subsidy_amount: Optional[JSONNumber] = Field(
        None, description="运费险补贴减免技术服务费,单位(分)"
    )
    supplier_commission_amount: Optional[JSONNumber] = Field(
        None, description="(预计)机构服务费,单位(分)"
    )
    supplier_commission_settle_state: Optional[JSONNumber] = Field(
        None, description="机构服务费结算状态"
    )
    promoter_commission_amount: Optional[JSONNumber] = Field(
        None, description="(预计)达人服务费,单位(分)"
    )
    promoter_commission_settle_state: Optional[JSONNumber] = Field(
        None, description="达人服务费结算状态"
    )
    freight_insurance_amount: Optional[JSONNumber] = Field(
        None, description="(预计)运费险金额,单位(分)"
    )
    freight_insurance_settle_state: Optional[JSONNumber] = Field(
        None, description="运费险结算状态"
    )
    freight_insurance_make_up_amount: Optional[JSONNumber] = Field(
        None, description="运费险补缴他单金额,单位(分)"
    )
    freight_insurance_make_up_order_id_list: Optional[list[JSONValue]] = Field(
        None, description="运费险补缴他单订单id列表"
    )
    platform_commission_settle_time: Optional[int] = Field(
        None, description="(预计)技术服务费结算时间,单位(s)"
    )
    promoter_commission_settle_time: Optional[int] = Field(
        None, description="(预计)达人服务费结算时间,单位(s)"
    )
    supplier_commission_settle_time: Optional[int] = Field(
        None, description="(预计)机构服务费结算时间,单位(s)"
    )
    freight_insurance_settle_time: Optional[int] = Field(
        None, description="(预计)运费险结算时间"
    )
    freight_insurance_make_up_settle_time: Optional[int] = Field(
        None, description="(预计)运费险补缴他单结算时间"
    )
    pre_freight_refund_amount: Optional[JSONNumber] = Field(
        None, description="预付运费退回金额"
    )
    post_settlement_expense: Optional[ListOrderFlowDataListPostSettlementExpense] = (
        Field(None, description="结算后支出")
    )
    refund_before_settlement: Optional[JSONNumber] = Field(
        None, description="结算前退款"
    )
    other_expense_amount: Optional[JSONNumber] = Field(None, description="其他支出")
    platform_commission_settle_state: Optional[JSONNumber] = Field(
        None, description="平台服务费结算状态"
    )
    freight_insurance_make_up_settle_state: Optional[JSONNumber] = Field(
        None, description="运费险补缴他单结算状态"
    )
    intra_city_shop_id: Optional[int] = Field(None, description="同城配送门店id")
    supplier_platform_commission: Optional[
        ListOrderFlowDataListSupplierPlatformCommission
    ] = Field(None, description="供货商平台结算信息")
    first_mch_settle_time: Optional[int] = Field(
        None, description="首次商家货款结算时间,单位(s)"
    )
    platform_discount_transfer_state: Optional[int] = Field(
        None, description="平台优惠划款状态"
    )


class ListOrderFlowResponse(BaseResponse):
    total_count: Optional[int] = Field(
        None, description="满足条件的总数量，仅供参考（翻页的过程可能变动）"
    )
    data_list: Optional[list[ListOrderFlowDataList]] = Field(
        None, description="订单流水列表"
    )
    page_ctx: Optional[str] = Field(
        None,
        description="如果使用分页上下文，则返回此字段，当返回空字符串时认为翻页结束",
    )


class GetFundsFlowDetailRequest(BaseRequest):
    flow_id: str = Field(description="流水id，可通过获取资金流水列表获取。")


class GetFundsFlowListRequest(BaseRequest):
    page: Optional[int] = Field(None, ge=1, description="页码，从1开始。")
    page_size: Optional[int] = Field(10, description="页数，不填默认为10。")
    next_key: Optional[str] = Field(None, description="分页参数。")
    start_time: Optional[int] = Field(
        None, description="流水产生的开始时间，uinx时间戳。"
    )
    end_time: Optional[int] = Field(
        None, description="流水产生的结束时间，unix时间戳。"
    )
    transaction_id: Optional[str] = Field(None, description="支付单号。")


class GetWithdrawDetailRequest(BaseRequest):
    withdraw_id: str = Field(description="提现单号，可从获取提现记录列表接口获取。")


class GetWithdrawListRequest(BaseRequest):
    page_num: int = Field(description="页码。")
    page_size: int = Field(description="每页大小。")
    start_time: Optional[int] = Field(None, description="开始时间。")
    end_time: Optional[int] = Field(None, description="结束时间。")


class SetBankAcctRequest(BaseRequest):
    account_info: RequestObject[AccountInfoFields] = Field(description="账号信息。")


class SubmitWithdrawRequest(BaseRequest):
    amount: int = Field(description="提现金额（单位：分）。")
    remark: Optional[str] = Field(None, description="提现备注。")
    bank_memo: Optional[str] = Field(None, description="银行附言。")


class ListOrderFlowRequest(BaseRequest):
    order_settle_state: int = Field(description="订单结算状态。")
    order_state: Optional[int] = Field(None, description="订单状态。")
    order_pay_method: Optional[int] = Field(None, description="订单支付方式。")
    order_id: Optional[str] = Field(None, description="指定订单id查询。")
    pagination_info: Optional[RequestObject[OrderFlowPagination]] = Field(
        None, description="分页信息。"
    )
    order_create_time_range: Optional[JSONObject] = Field(
        None, description="订单创建时间范围。"
    )
