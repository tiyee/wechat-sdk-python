# Generated from src/pay/api/__init__.py by tools/generate_aio_api.py.
"""Public payment resources, imported on demand."""

from importlib import import_module
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from .bill import BillAPI as BillAPI
    from .business_circle import BusinessCircleAPI as BusinessCircleAPI
    from .certificates import CertificatesAPI as CertificatesAPI
    from .combine_transactions import CombineTransactionsAPI as CombineTransactionsAPI
    from .fund_app import FundAppAPI as FundAppAPI
    from .marketing import MarketingAPI as MarketingAPI
    from .med_ins import MedInsAPI as MedInsAPI
    from .merchant_service import MerchantServiceAPI as MerchantServiceAPI
    from .offline_face import OfflineFaceAPI as OfflineFaceAPI
    from .offline_face_mch import OfflineFaceMchAPI as OfflineFaceMchAPI
    from .partner.transactions import PartnerTransactionsAPI as PartnerTransactionsAPI
    from .pay_score import PayScoreAPI as PayScoreAPI
    from .profit_sharing import ProfitSharingAPI as ProfitSharingAPI
    from .refund import RefundAPI as RefundAPI
    from .security import SecurityAPI as SecurityAPI
    from .smart_guide import SmartGuideAPI as SmartGuideAPI
    from .transactions import TransactionsAPI as TransactionsAPI
    from .vehicle import VehicleAPI as VehicleAPI

_MODULES = {
    "BillAPI": ".bill",
    "BusinessCircleAPI": ".business_circle",
    "CertificatesAPI": ".certificates",
    "CombineTransactionsAPI": ".combine_transactions",
    "FundAppAPI": ".fund_app",
    "MarketingAPI": ".marketing",
    "MedInsAPI": ".med_ins",
    "MerchantServiceAPI": ".merchant_service",
    "OfflineFaceAPI": ".offline_face",
    "OfflineFaceMchAPI": ".offline_face_mch",
    "PartnerTransactionsAPI": ".partner.transactions",
    "PayScoreAPI": ".pay_score",
    "ProfitSharingAPI": ".profit_sharing",
    "RefundAPI": ".refund",
    "SecurityAPI": ".security",
    "SmartGuideAPI": ".smart_guide",
    "TransactionsAPI": ".transactions",
    "VehicleAPI": ".vehicle",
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
