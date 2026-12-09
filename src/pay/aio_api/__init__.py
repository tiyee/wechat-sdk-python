# Generated from src/pay/api/__init__.py by tools/generate_aio_api.py.
"""Public payment resources, imported on demand."""

from importlib import import_module
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from .bill import BillAPI as BillAPI
    from .certificates import CertificatesAPI as CertificatesAPI
    from .combine_transactions import CombineTransactionsAPI as CombineTransactionsAPI
    from .partner.transactions import PartnerTransactionsAPI as PartnerTransactionsAPI
    from .security import SecurityAPI as SecurityAPI
    from .transactions import TransactionsAPI as TransactionsAPI

_MODULES = {
    "BillAPI": ".bill",
    "CertificatesAPI": ".certificates",
    "CombineTransactionsAPI": ".combine_transactions",
    "PartnerTransactionsAPI": ".partner.transactions",
    "SecurityAPI": ".security",
    "TransactionsAPI": ".transactions",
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
