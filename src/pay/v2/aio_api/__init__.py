# Generated from src/pay/v2/api/__init__.py by tools/generate_aio_api.py.
"""Public payment resources, imported on demand."""

from importlib import import_module
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from .download_bill import DownloadBillAPI as DownloadBillAPI
    from .download_fund_flow import DownloadFundFlowAPI as DownloadFundFlowAPI
    from .face import FaceAPI as FaceAPI
    from .micro_pay import MicroPayAPI as MicroPayAPI
    from .mm_pay_mkt_transfers import MmPayMktTransfersAPI as MmPayMktTransfersAPI
    from .order_query import OrderQueryAPI as OrderQueryAPI
    from .pay_itil import PayItilAPI as PayItilAPI
    from .refund_query import RefundQueryAPI as RefundQueryAPI
    from .sec_api import SecApiAPI as SecApiAPI

_MODULES = {
    "DownloadBillAPI": ".download_bill",
    "DownloadFundFlowAPI": ".download_fund_flow",
    "FaceAPI": ".face",
    "MicroPayAPI": ".micro_pay",
    "MmPayMktTransfersAPI": ".mm_pay_mkt_transfers",
    "OrderQueryAPI": ".order_query",
    "PayItilAPI": ".pay_itil",
    "RefundQueryAPI": ".refund_query",
    "SecApiAPI": ".sec_api",
}

__all__ = list(_MODULES)


def __getattr__(name: str):
    """按需导入公开的资源类.

    Args:
        name (str): 名称。

    Returns:
        与名称对应的对象或属性值。
    """
    if name not in _MODULES:
        raise AttributeError(name)
    resource = getattr(import_module(_MODULES[name], __name__), name)
    globals()[name] = resource
    return resource


def __dir__():
    """列出模块可访问的名称.

    Returns:
        排好序的模块成员名称列表。
    """
    return sorted(set(globals()) | set(__all__))
