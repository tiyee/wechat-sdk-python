"""微信支付普通订单请求中的金额、支付者和商品详情.

Attributes:
    ORDER_CONFIG: 订单请求的校验配置。
"""

from typing import Annotated, Literal, Optional

from pydantic import ConfigDict, Field, NonNegativeInt, PositiveInt, with_config
from typing_extensions import NotRequired, TypedDict

from ....core.models import RequestFields

ORDER_CONFIG = ConfigDict(strict=True, extra="forbid")


@with_config(ORDER_CONFIG)
class OrderAmount(TypedDict):
    """支付订单的金额与币种.

    Attributes:
        total: 订单总金额，单位为分。
        currency: 订单币种，人民币使用 CNY。
    """

    total: Annotated[PositiveInt, Field(description="订单总金额，单位为分")]
    currency: NotRequired[
        Annotated[Literal["CNY"], Field(description="订单币种，人民币使用 CNY")]
    ]


@with_config(ORDER_CONFIG)
class OrderPayer(TypedDict):
    """下单用户的身份信息.

    Attributes:
        openid: 付款用户在当前应用的 OpenID。
    """

    openid: Annotated[
        str,
        Field(min_length=1, max_length=128, description="付款用户在当前应用的 OpenID"),
    ]


@with_config(ORDER_CONFIG)
class GoodsDetail(TypedDict):
    """订单中的单品明细条目.

    Attributes:
        merchant_goods_id: 商户侧商品编码。
        quantity: 本次购买的商品件数。
        unit_price: 商品单价，单位为分。
        wechatpay_goods_id: 微信支付商品编码。
        goods_name: 订单中的商品名称。
    """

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
    """申请支付时提交的订单明细.

    Attributes:
        cost_price: 整张小票的订单原价，单位为分。
        invoice_id: 商户侧小票标识。
        goods_detail: 订单中的单品明细。
    """

    cost_price: Annotated[
        NonNegativeInt, Field(description="整张小票的订单原价，单位为分")
    ]
    invoice_id: Annotated[str, Field(max_length=32, description="商户侧小票标识")]
    goods_detail: Annotated[
        list[GoodsDetail], Field(min_length=1, description="订单中的单品明细")
    ]


class StoreInfoFields(RequestFields, total=False):
    """下单门店信息.

    Attributes:
        id: 标识符。
        name: 名称。
        area_code: 区域编码。
        address: 地址。
    """

    id: Optional[str]
    name: Optional[str]
    area_code: Optional[str]
    address: Optional[str]


class SceneInfoFields(RequestFields, total=False):
    """支付终端和交易场景信息.

    Attributes:
        payer_client_ip: 付款方客户端 IP 地址。
        device_id: 设备 ID。
        store_info: 门店信息。
    """

    payer_client_ip: Optional[str]
    device_id: Optional[str]
    store_info: Optional[StoreInfoFields]


class SettleInfoFields(RequestFields, total=False):
    """订单结算规则.

    Attributes:
        profit_sharing: 是否分账。
    """

    profit_sharing: Optional[bool]
