from typing import Optional

from typing_extensions import Required

from ....core.models import RequestFields
from ..transactions.requests import SettleInfoFields


class SceneInfoFields(RequestFields, total=False):
    device_id: Optional[str]
    payer_client_ip: Optional[str]


class AmountFields(RequestFields, total=False):
    total_amount: Required[int]
    currency: Required[str]


class SubOrdersFields(RequestFields, total=False):
    mchid: Required[str]
    attach: Required[str]
    amount: Required[AmountFields]
    out_trade_no: Required[str]
    description: Required[str]
    settle_info: Optional[SettleInfoFields]
    goods_tag: Optional[str]
