# Generated from src/pay/api/vehicle/__init__.py by tools/generate_aio_api.py.
from ..._resource import PayResource
from .parking import ParkingAPI
from .transactions import TransactionsAPI


class VehicleAPI(PayResource):
    def _init_children(self) -> None:
        self.parking = ParkingAPI(self.client)
        self.transactions = TransactionsAPI(self.client)
