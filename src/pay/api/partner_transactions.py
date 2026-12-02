"""Compatibility imports for service provider transaction resources."""

from .partner.transactions import (
    H5API,
    AppAPI,
    JsapiAPI,
    NativeAPI,
    PartnerTransactionsAPI,
)

__all__ = ["AppAPI", "H5API", "JsapiAPI", "NativeAPI", "PartnerTransactionsAPI"]
