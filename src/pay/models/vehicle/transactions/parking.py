"""微信支付停车扣费的数据模型."""

from typing import Optional

from pydantic import Field

from .....core.models import (
    BaseRequest,
    BaseResponse,
    RequestFields,
    RequestObject,
)
from ._shared import (
    GetOrderParkingInfo,
    GetOrderPayer,
    GetOrderPromotionDetail,
)


class AmountFields(RequestFields, total=False):
    """订单金额的字段.

    Attributes:
        total: 订单金额。
        currency: 币种。
    """

    total: Optional[int]
    currency: Optional[str]


class ParkingInfoFields(RequestFields, total=False):
    """停车场景信息.

    Attributes:
        parking_id: 停车场 ID。
        plate_number: 车牌号码。
        plate_color: 车牌颜色。
        start_time: 入场时间。
        end_time: 出场时间。
        parking_name: 停车场名称。
        charging_duration: 计费时长。
        device_id: 停车场设备 ID。
    """

    parking_id: Optional[str]
    plate_number: Optional[str]
    plate_color: Optional[str]
    start_time: Optional[str]
    end_time: Optional[str]
    parking_name: Optional[str]
    charging_duration: Optional[int]
    device_id: Optional[str]


class DeductAmount(BaseResponse):
    """订单金额信息.

    Attributes:
        total: 订单金额，单位为分。
        currency: 货币类型。
        payer_total: 用户实际支付金额，单位为分。
        discount_total: 折扣。
    """

    total: int = Field(ge=0, description="订单金额，单位为分")
    currency: str = Field(max_length=16, description="货币类型")
    payer_total: Optional[int] = Field(
        None, ge=0, description="用户实际支付金额，单位为分"
    )
    discount_total: Optional[int] = Field(None, description="折扣")


class DeductResponse(BaseResponse):
    """提交停车订单的扣费申请的响应数据.

    Attributes:
        app_id: 公众账号ID。协议字段为 appid。
        sp_mch_id: 商户号。协议字段为 sp_mchid。
        description: 服务描述。
        create_time: 订单创建时间。
        out_trade_no: 商户订单号。
        transaction_id: 微信支付订单号。
        trade_state: 交易状态。
        trade_state_description: 交易状态描述。
        success_time: 支付完成时间。
        bank_type: 付款银行。
        user_repaid: 用户是否已还款。
        attach: 附加数据。
        trade_scene: 交易场景。
        parking_info: 停车场景信息。
        payer: 支付者信息。
        amount: 订单金额信息。
        promotion_detail: 优惠信息。
    """

    app_id: str = Field(alias="appid", max_length=32, description="公众账号ID")
    sp_mch_id: str = Field(alias="sp_mchid", max_length=32, description="商户号")
    description: str = Field(max_length=128, description="服务描述")
    create_time: str = Field(max_length=32, description="订单创建时间")
    out_trade_no: str = Field(max_length=32, description="商户订单号")
    transaction_id: Optional[str] = Field(
        None, max_length=32, description="微信支付订单号"
    )
    trade_state: str = Field(max_length=32, description="交易状态")
    trade_state_description: Optional[str] = Field(
        None, max_length=256, description="交易状态描述"
    )
    success_time: Optional[str] = Field(None, max_length=32, description="支付完成时间")
    bank_type: Optional[str] = Field(None, max_length=16, description="付款银行")
    user_repaid: Optional[str] = Field(None, max_length=1, description="用户是否已还款")
    attach: Optional[str] = Field(None, max_length=128, description="附加数据")
    trade_scene: str = Field(max_length=32, description="交易场景")
    parking_info: Optional[GetOrderParkingInfo] = Field(
        None, description="停车场景信息"
    )
    payer: GetOrderPayer = Field(description="支付者信息")
    amount: DeductAmount = Field(description="订单金额信息")
    promotion_detail: Optional[list[GetOrderPromotionDetail]] = Field(
        None, description="优惠信息"
    )


class DeductRequest(BaseRequest):
    """提交停车订单的扣费申请的请求参数.

    Attributes:
        app_id: 调用账号的 AppID。协议字段为 appid。
        description: 服务描述。
        attach: 附加数据。
        out_trade_no: 商户订单号。
        trade_scene: 交易场景。
        goods_tag: 订单优惠标记。
        notify_url: 回调通知URL。
        profit_sharing: 分账标识。
        amount: 订单金额。
        parking_info: 停车场景信息。
    """

    app_id: str = Field(alias="appid", description="调用账号的 AppID")
    description: str = Field(description="服务描述。")
    attach: Optional[str] = Field(None, description="附加数据。")
    out_trade_no: str = Field(description="商户订单号。")
    trade_scene: str = Field(description="交易场景。")
    goods_tag: Optional[str] = Field(None, description="订单优惠标记。")
    notify_url: str = Field(description="回调通知URL。")
    profit_sharing: Optional[str] = Field(None, description="分账标识。")
    amount: RequestObject[AmountFields] = Field(description="订单金额。")
    parking_info: Optional[RequestObject[ParkingInfoFields]] = Field(
        None, description="停车场景信息。"
    )
