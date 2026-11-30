"""Compatibility import for the ordinary transaction resource."""

from .transactions import TransactionsAPI as OrderAPI

__all__ = ["OrderAPI"]
