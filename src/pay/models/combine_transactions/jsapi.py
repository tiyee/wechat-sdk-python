"""微信支付合单 JSAPI 支付的数据模型."""

from typing import Optional

from pydantic import Field

from ....core.models import (
    BaseRequest,
    BaseResponse,
    RequestFields,
    RequestObject,
)
from .requests import SceneInfoFields, SubOrdersFields


class CombinePayerInfoFields(RequestFields, total=False):
    """合单支付者信息.

    Attributes:
        openid: 用户 OpenID。
    """

    openid: Optional[str]


class JSAPIPrepayResponse(BaseResponse):
    """创建 JSAPI 合单支付订单并获取预支付凭证的响应数据.

    Attributes:
        prepay_id: 预支付交易会话标识。
    """

    prepay_id: str = Field(max_length=64, description="预支付交易会话标识")


class JSAPIPrepayRequest(BaseRequest):
    """创建 JSAPI 合单支付订单并获取预支付凭证的请求参数.

    Attributes:
        combine_app_id: 合单应用标识。协议字段为 combine_appid。
        combine_out_trade_no: 合单商户订单号。
        combine_mch_id: 合单商户标识。协议字段为 combine_mchid。
        scene_info: 场景信息。
        sub_orders: 商品单信息。
        combine_payer_info: 合单支付者信息。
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
    combine_payer_info: RequestObject[CombinePayerInfoFields] = Field(
        description="合单支付者信息。"
    )
    time_expire: Optional[str] = Field(None, description="支付结束时间。")
    notify_url: str = Field(description="商户回调地址。")
