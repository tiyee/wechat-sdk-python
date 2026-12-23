"""微信支付普通商户 H5 支付的数据模型."""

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
    """H5 支付场景信息.

    Attributes:
        type: 类型。
        app_name: 应用名称。
        app_url: 应用地址。
        bundle_id: 应用包标识。
        package_name: 包名。
    """

    type: Optional[str]
    app_name: Optional[str]
    app_url: Optional[str]
    bundle_id: Optional[str]
    package_name: Optional[str]


class SceneInfoFields(RequestFields, total=False):
    """场景信息.

    Attributes:
        payer_client_ip: 付款方客户端 IP 地址。
        device_id: 商户端设备号。
        store_info: 商户门店信息。
        h5_info: H5 场景信息。
    """

    payer_client_ip: Optional[str]
    device_id: Optional[str]
    store_info: Optional[StoreInfoFields]
    h5_info: Optional[H5InfoFields]


class H5PrepayResponse(BaseResponse):
    """创建 H5 支付订单并获取支付跳转链接的响应数据.

    Attributes:
        h5_url: 支付跳转链接。
    """

    h5_url: str = Field(max_length=256, description="支付跳转链接")


class H5PrepayRequest(BaseRequest):
    """创建 H5 支付订单并获取支付跳转链接的请求参数.

    Attributes:
        app_id: 调用账号的 AppID。协议字段为 appid。
        mch_id: 调用账号的商户号。协议字段为 mchid。
        description: 商品描述。
        out_trade_no: 商户订单号。
        time_expire: 交易结束时间。
        attach: 商户数据包。
        notify_url: 商户回调地址。
        goods_tag: 订单优惠标记。
        support_fapiao: 电子发票入口开放标识。
        amount: 订单金额。
        detail: 商品详情。
        scene_info: 场景信息。
        settle_info: 结算信息。
    """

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
