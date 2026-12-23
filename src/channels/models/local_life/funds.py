"""视频号本地生活资金管理的数据模型."""

from typing import Optional

from pydantic import Field

from ....core.models import BaseRequest, BaseResponse, JSONNumber
from ....core.models import StatusResponse as StatusResponse


class GetFundsFlowListResponse(BaseResponse):
    """获取资金流水列表的响应数据.

    Attributes:
        flow_ids: 流水单号列表。
        has_more: 是否还有下一页。
        next_key: 分页参数，深翻页时使用。
    """

    flow_ids: Optional[list[str]] = Field(None, description="流水单号列表")
    has_more: Optional[bool] = Field(None, description="是否还有下一页")
    next_key: Optional[str] = Field(None, description="分页参数，深翻页时使用")


class GetVoucherBillListBillList(BaseResponse):
    """用户券账单条目.

    Attributes:
        voucher_name: 商品名称。
        product_id: 通过本地生活api创建的商品id。
        code: 券code。
        order_id: 购买券的订单ID。
        open_id: 用户在商家品牌appid下的openid。
        voucher_buy_time: 购买时间。
        voucher_buy_amount: 券售卖金额(分)。
        voucher_pay_amount: 用户支付金额(分)。
        mch_favor_amount: 视频号小店商家优惠减价金额(分)。
        platform_favor_amount: 视频号小店平台优惠减价金额(分)。
        consume_time: 核销时间，时间戳。
        consume_store_name: 核销的门店名称（商户在核销券接口传入后才会返回）。
        mch_settle_amount: 给商家的已结算金额(分)。
        finder_settle_amount: 给达人的结算金额(分)。
        out_store_id: 核销接口传入out_store_id。
        time_index: 次序号标识2024年2月底次卡上线后返回。
        refund_time: 退款时间, 秒级时间戳。
        mch_settle_time: 商家结算时间, 秒级时间戳。
        refund_amount: 退款金额(分)。
        refund_account: 退款账户。
        after_sale_id: 退款关联的售后单id。
        commission_fee_settle_time: 平台技术服务费结算时间，秒级时间戳。
        commission_fee: 平台技术服务费。
    """

    voucher_name: Optional[str] = Field(None, description="商品名称")
    product_id: Optional[str] = Field(None, description="通过本地生活api创建的商品id")
    code: Optional[str] = Field(None, description="券code")
    order_id: Optional[str] = Field(None, description="购买券的订单ID")
    open_id: Optional[str] = Field(
        None, alias="openid", description="用户在商家品牌appid下的openid"
    )
    voucher_buy_time: Optional[int] = Field(None, description="购买时间")
    voucher_buy_amount: Optional[JSONNumber] = Field(None, description="券售卖金额(分)")
    voucher_pay_amount: Optional[JSONNumber] = Field(
        None, description="用户支付金额(分)"
    )
    mch_favor_amount: Optional[JSONNumber] = Field(
        None, description="视频号小店商家优惠减价金额(分)"
    )
    platform_favor_amount: Optional[JSONNumber] = Field(
        None, description="视频号小店平台优惠减价金额(分)"
    )
    consume_time: Optional[int] = Field(None, description="核销时间，时间戳")
    consume_store_name: Optional[str] = Field(
        None, description="核销的门店名称（商户在核销券接口传入后才会返回）"
    )
    mch_settle_amount: Optional[JSONNumber] = Field(
        None, description="给商家的已结算金额(分)"
    )
    finder_settle_amount: Optional[JSONNumber] = Field(
        None, description="给达人的结算金额(分)"
    )
    out_store_id: Optional[str] = Field(None, description="核销接口传入out_store_id")
    time_index: Optional[int] = Field(
        None, description="次序号标识2024年2月底次卡上线后返回"
    )
    refund_time: Optional[int] = Field(None, description="退款时间, 秒级时间戳")
    mch_settle_time: Optional[int] = Field(None, description="商家结算时间, 秒级时间戳")
    refund_amount: Optional[JSONNumber] = Field(None, description="退款金额(分)")
    refund_account: Optional[JSONNumber] = Field(None, description="退款账户")
    after_sale_id: Optional[str] = Field(None, description="退款关联的售后单id")
    commission_fee_settle_time: Optional[int] = Field(
        None, description="平台技术服务费结算时间，秒级时间戳"
    )
    commission_fee: Optional[int] = Field(None, description="平台技术服务费")


class GetVoucherBillListResponse(BaseResponse):
    """按商品和账单日期查询团购券账单的响应数据.

    Attributes:
        bill_list: 用户券账单列表。
        page_ctx: 翻页上下文，如果为空，说明没有下一页。
    """

    bill_list: Optional[list[GetVoucherBillListBillList]] = Field(
        None, description="用户券账单列表"
    )
    page_ctx: Optional[str] = Field(
        None, description="翻页上下文，如果为空，说明没有下一页"
    )


class GetFundsFlowListRequest(BaseRequest):
    """获取资金流水列表的请求参数.

    Attributes:
        page: 页码，从1开始。
        page_size: 页数，不填默认为10。
        next_key: 分页参数。
        start_time: 流水产生的开始时间，uinx时间戳。
        end_time: 流水产生的结束时间，unix时间戳。
        transaction_id: 支付单号。
    """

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


class GetVoucherBillListRequest(BaseRequest):
    """按商品和账单日期查询团购券账单的请求参数.

    Attributes:
        product_id: 通过本地生活api创建的商品id。
        bill_date: 账单日期，券发起核销时间。
        page_size: 页大小。
        page_ctx: 翻页上下文，第一次请求填空，后续请求值为上次请求的返回。
    """

    product_id: str = Field(description="通过本地生活api创建的商品id。")
    bill_date: str = Field(description="账单日期，券发起核销时间。")
    page_size: int = Field(description="页大小。")
    page_ctx: str = Field(
        description="翻页上下文，第一次请求填空，后续请求值为上次请求的返回。"
    )
