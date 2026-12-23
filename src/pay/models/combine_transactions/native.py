"""微信支付合单 Native 支付的数据模型."""

from typing import Optional

from pydantic import Field

from ....core.models import (
    BaseRequest,
    BaseResponse,
    RequestObject,
)
from .requests import SceneInfoFields, SubOrdersFields


class NativePrepayResponse(BaseResponse):
    """创建 Native 合单支付订单并获取二维码链接的响应数据.

    Attributes:
        code_url: 二维码链接。
    """

    code_url: str = Field(max_length=512, description="二维码链接")


class NativePrepayRequest(BaseRequest):
    """创建 Native 合单支付订单并获取二维码链接的请求参数.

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
