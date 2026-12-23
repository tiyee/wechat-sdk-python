"""微信支付合单支付通用请求的数据模型."""

from typing import Optional

from typing_extensions import Required

from ....core.models import RequestFields
from ..transactions.requests import SettleInfoFields


class SceneInfoFields(RequestFields, total=False):
    """支付终端和交易场景信息.

    Attributes:
        device_id: 设备 ID。
        payer_client_ip: 付款方客户端 IP 地址。
    """

    device_id: Optional[str]
    payer_client_ip: Optional[str]


class AmountFields(RequestFields, total=False):
    """订单金额和币种.

    Attributes:
        total_amount: 总金额。
        currency: 币种。
    """

    total_amount: Required[int]
    currency: Required[str]


class SubOrdersFields(RequestFields, total=False):
    """合单支付中的子订单.

    Attributes:
        mchid: 商户号。
        attach: 附加数据。
        amount: 金额。
        out_trade_no: 商户订单号。
        description: 描述。
        settle_info: 结算信息。
        goods_tag: 商品标记。
    """

    mchid: Required[str]
    attach: Required[str]
    amount: Required[AmountFields]
    out_trade_no: Required[str]
    description: Required[str]
    settle_info: Optional[SettleInfoFields]
    goods_tag: Optional[str]
