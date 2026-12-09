from typing import Optional

from pydantic import Field

from ....core.models import (
    BaseRequest,
    BaseResponse,
    RequestFields,
    RequestObject,
)
from .requests import OrderAmount, OrderDetail, SettleInfoFields, StoreInfoFields


class H5InfoFields(RequestFields, total=False):
    type: Optional[str]
    app_name: Optional[str]
    app_url: Optional[str]
    bundle_id: Optional[str]
    package_name: Optional[str]


class SceneInfoFields(RequestFields, total=False):
    payer_client_ip: Optional[str]
    device_id: Optional[str]
    store_info: Optional[StoreInfoFields]
    h5_info: Optional[H5InfoFields]


class H5PrepayResponse(BaseResponse):
    h5_url: str = Field(max_length=256, description="支付跳转链接")


class H5PrepayRequest(BaseRequest):
    app_id: str = Field(alias="appid", description="调用账号的 AppID")
    mch_id: str = Field(alias="mchid", description="调用账号的商户号")
    description: str = Field(description="商品描述。")
    out_trade_no: str = Field(description="商户订单号。")
    time_expire: Optional[str] = Field(None, description="交易结束时间。")
    attach: Optional[str] = Field(None, description="商户数据包。")
    notify_url: str = Field(description="商户回调地址。")
    goods_tag: Optional[str] = Field(None, description="订单优惠标记。")
    support_fapiao: Optional[bool] = Field(None, description="电子发票入口开放标识。")
    amount: OrderAmount = Field(description="订单金额。")
    detail: Optional[OrderDetail] = Field(None, description="商品详情。")
    scene_info: RequestObject[SceneInfoFields] = Field(description="场景信息。")
    settle_info: Optional[RequestObject[SettleInfoFields]] = Field(
        None, description="结算信息。"
    )
