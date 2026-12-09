from typing import Optional

from pydantic import Field

from ....core.models import (
    BaseRequest,
    BaseResponse,
    RequestObject,
)
from .requests import (
    OrderAmount,
    OrderDetail,
    OrderPayer,
    SceneInfoFields,
    SettleInfoFields,
)


class JSAPIPrepayResponse(BaseResponse):
    prepay_id: str = Field(max_length=64, description="预支付交易会话标识")


class JSAPIPrepayRequest(BaseRequest):
    app_id: str = Field(alias="appid", description="调用账号的 AppID")
    mch_id: str = Field(alias="mchid", description="调用账号的商户号")
    description: str = Field(description="商品描述。")
    out_trade_no: str = Field(description="商户订单号。")
    time_expire: Optional[str] = Field(None, description="支付结束时间。")
    attach: Optional[str] = Field(None, description="商户数据包。")
    notify_url: str = Field(description="商户回调地址。")
    goods_tag: Optional[str] = Field(None, description="订单优惠标记。")
    support_fapiao: Optional[bool] = Field(None, description="电子发票入口开放标识。")
    amount: OrderAmount = Field(description="订单金额。")
    payer: OrderPayer = Field(description="支付者信息。")
    detail: Optional[OrderDetail] = Field(None, description="商品详情。")
    scene_info: Optional[RequestObject[SceneInfoFields]] = Field(
        None, description="场景信息。"
    )
    settle_info: Optional[RequestObject[SettleInfoFields]] = Field(
        None, description="结算信息。"
    )
