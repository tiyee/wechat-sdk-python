"""视频号本地生活公共字段的数据模型."""

from typing import Optional

from pydantic import Field

from ....core.models import BaseResponse


class WithdrawConsumeVoucherList(BaseResponse):
    """撤销核销的券码记录.

    Attributes:
        code: 撤销核销的券码。
        status: 券的核销状态。
        send_time: 发送时间。
        update_time: 更新时间。
        start_time: 开始时间。
        end_time: 结束时间。
        consume_time: 核销时间。
        refund_time: 退款时间。
        product_id: 商品标识。
        consume_store_name: 核销门店名称。
        voucher_type: 券类型。
        voucher_buy_amount: 购券金额。
        voucher_actual_amount: 券实际金额。
        telphone_no: 联系电话。
        open_id: 用户在当前应用的 OpenID。协议字段为 openid。
        code_type: 码类型。
        order_id: 订单标识。
        sku_id: 商品规格标识。
    """

    code: Optional[str] = Field(None, description="撤销核销的券码")
    status: Optional[int] = Field(None, description="券的核销状态")
    send_time: Optional[int] = Field(None, description="发送时间")
    update_time: Optional[int] = Field(None, description="更新时间")
    start_time: Optional[int] = Field(None, description="开始时间")
    end_time: Optional[int] = Field(None, description="结束时间")
    consume_time: Optional[int] = Field(None, description="核销时间")
    refund_time: Optional[int] = Field(None, description="退款时间")
    product_id: Optional[str] = Field(None, description="商品标识")
    consume_store_name: Optional[str] = Field(None, description="核销门店名称")
    voucher_type: Optional[int] = Field(None, description="券类型")
    voucher_buy_amount: Optional[int] = Field(None, description="购券金额")
    voucher_actual_amount: Optional[int] = Field(None, description="券实际金额")
    telphone_no: Optional[str] = Field(None, description="联系电话")
    open_id: Optional[str] = Field(
        None, alias="openid", description="用户在当前应用的 OpenID"
    )
    code_type: Optional[int] = Field(None, description="码类型")
    order_id: Optional[str] = Field(None, description="订单标识")
    sku_id: Optional[str] = Field(None, description="商品规格标识")


class WithdrawConsumeFailVoucherList(BaseResponse):
    """撤销核销失败的券码记录.

    Attributes:
        code: 操作的券code，核销时传code时或者传了有效的加密code时返回。
        sku_id: 操作的券sku_id，核销时传code时或者传了有效的加密code时返回。
        encrypted_code: 核销时传的加密code非法返回。
        ret_code: 操作结果。
        ret_msg: 操作结果说明。
    """

    code: Optional[str] = Field(
        None, description="操作的券code，核销时传code时或者传了有效的加密code时返回"
    )
    sku_id: Optional[str] = Field(
        None, description="操作的券sku_id，核销时传code时或者传了有效的加密code时返回"
    )
    encrypted_code: Optional[str] = Field(
        None, description="核销时传的加密code非法返回"
    )
    ret_code: Optional[str] = Field(None, description="操作结果")
    ret_msg: Optional[str] = Field(None, description="操作结果说明")
