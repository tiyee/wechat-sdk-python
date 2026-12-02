# Generated from src/pay/v2/api/__init__.py by tools/generate_aio_api.py.
"""Public payment resources, imported on demand."""

from importlib import import_module
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from .download_bill import DownloadBillAPI as DownloadBillAPI
    from .download_fund_flow import DownloadFundFlowAPI as DownloadFundFlowAPI
    from .face import FaceAPI as FaceAPI
    from .mch import MchAPI as MchAPI
    from .micro_pay import MicroPayAPI as MicroPayAPI
    from .mm_pay_mkt_transfers import MmPayMktTransfersAPI as MmPayMktTransfersAPI
    from .order_query import OrderQueryAPI as OrderQueryAPI
    from .pay_itil import PayItilAPI as PayItilAPI
    from .refund_query import RefundQueryAPI as RefundQueryAPI
    from .sec_api import SecApiAPI as SecApiAPI
    from .tools import ToolsAPI as ToolsAPI

_MODULES = {
    "DownloadBillAPI": ".download_bill",
    "DownloadFundFlowAPI": ".download_fund_flow",
    "FaceAPI": ".face",
    "MchAPI": ".mch",
    "MicroPayAPI": ".micro_pay",
    "MmPayMktTransfersAPI": ".mm_pay_mkt_transfers",
    "OrderQueryAPI": ".order_query",
    "PayItilAPI": ".pay_itil",
    "RefundQueryAPI": ".refund_query",
    "SecApiAPI": ".sec_api",
    "ToolsAPI": ".tools",
}

__all__ = list(_MODULES)


def __getattr__(name: str):
    if name not in _MODULES:
        raise AttributeError(name)
    resource = getattr(import_module(_MODULES[name], __name__), name)
    globals()[name] = resource
    return resource


def __dir__():
    return sorted(set(globals()) | set(__all__))
