"""微信支付普通订单请求中的金额、支付者和商品详情。"""

from typing import Annotated, Literal, Optional

from pydantic import ConfigDict, Field, NonNegativeInt, PositiveInt, with_config
from typing_extensions import NotRequired, TypedDict

from ....core.models import RequestFields

ORDER_CONFIG = ConfigDict(strict=True, extra="forbid")


@with_config(ORDER_CONFIG)
class OrderAmount(TypedDict):
    total: Annotated[PositiveInt, Field(description="订单总金额，单位为分")]
    currency: NotRequired[
        Annotated[Literal["CNY"], Field(description="订单币种，人民币使用 CNY")]
    ]


@with_config(ORDER_CONFIG)
class OrderPayer(TypedDict):
    openid: Annotated[
        str,
        Field(min_length=1, max_length=128, description="付款用户在当前应用的 OpenID"),
    ]


@with_config(ORDER_CONFIG)
class GoodsDetail(TypedDict):
    merchant_goods_id: Annotated[
        str,
        Field(
            min_length=1,
            max_length=32,
            pattern="^[A-Za-z0-9_-]+$",
            description="商户侧商品编码",
        ),
    ]
    quantity: Annotated[PositiveInt, Field(description="本次购买的商品件数")]
    unit_price: Annotated[NonNegativeInt, Field(description="商品单价，单位为分")]
    wechatpay_goods_id: NotRequired[
        Annotated[str, Field(max_length=32, description="微信支付商品编码")]
    ]
    goods_name: NotRequired[
        Annotated[str, Field(max_length=256, description="订单中的商品名称")]
    ]


@with_config(ORDER_CONFIG)
class OrderDetail(TypedDict, total=False):
    cost_price: Annotated[
        NonNegativeInt, Field(description="整张小票的订单原价，单位为分")
    ]
    invoice_id: Annotated[str, Field(max_length=32, description="商户侧小票标识")]
    goods_detail: Annotated[
        list[GoodsDetail], Field(min_length=1, description="订单中的单品明细")
    ]


class StoreInfoFields(RequestFields, total=False):
    id: Optional[str]
    name: Optional[str]
    area_code: Optional[str]
    address: Optional[str]


class SceneInfoFields(RequestFields, total=False):
    payer_client_ip: Optional[str]
    device_id: Optional[str]
    store_info: Optional[StoreInfoFields]


class SettleInfoFields(RequestFields, total=False):
    profit_sharing: Optional[bool]
