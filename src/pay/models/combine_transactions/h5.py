"""微信支付合单 H5 支付的数据模型."""

from typing import Optional

from pydantic import Field

from ....core.models import (
    BaseRequest,
    BaseResponse,
    RequestFields,
    RequestObject,
)
from .requests import SubOrdersFields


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
        h5_info: H5 场景信息。
    """

    payer_client_ip: Optional[str]
    device_id: Optional[str]
    h5_info: Optional[H5InfoFields]


class H5PrepayResponse(BaseResponse):
    """创建 H5 合单支付订单并获取支付跳转链接的响应数据.

    Attributes:
        h5_url: 支付跳转链接。
    """

    h5_url: str = Field(max_length=512, description="支付跳转链接")


class H5PrepayRequest(BaseRequest):
    """创建 H5 合单支付订单并获取支付跳转链接的请求参数.

    Attributes:
        combine_app_id: 合单应用标识。协议字段为 combine_appid。
        combine_out_trade_no: 合单商户订单号。
        combine_mch_id: 合单商户标识。协议字段为 combine_mchid。
        scene_info: 场景信息。
        sub_orders: 商品单信息。
        time_expire: 支付结束时间。
        notify_url: 商户回调地址。
    """

    combine_app_id: str = Field(alias="combine_appid", description="combine_appid")
    combine_out_trade_no: str = Field(description="合单商户订单号。")
    combine_mch_id: str = Field(alias="combine_mchid", description="combine_mchid")
    scene_info: Optional[RequestObject[SceneInfoFields]] = Field(
        None, description="场景信息。"
    )
    sub_orders: list[RequestObject[SubOrdersFields]] = Field(description="商品单信息。")
    time_expire: Optional[str] = Field(None, description="支付结束时间。")
    notify_url: str = Field(description="商户回调地址。")
