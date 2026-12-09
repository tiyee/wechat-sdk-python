# Generated from src/pay/api/partner_transactions.py by tools/generate_aio_api.py.
"""Compatibility imports for service provider transaction resources."""

from .partner.transactions import PartnerTransactionsAPI
from .partner.transactions.app import AppAPI
from .partner.transactions.h5 import H5API
from .partner.transactions.jsapi import JsapiAPI
from .partner.transactions.native import NativeAPI

__all__ = ["AppAPI", "H5API", "JsapiAPI", "NativeAPI", "PartnerTransactionsAPI"]
