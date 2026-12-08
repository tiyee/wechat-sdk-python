# Generated from src/work/api/card/card.py by tools/generate_aio_api.py.
from .. import WorkAPI
from .invoice.invoice import InvoiceAPI


class CardAPI(WorkAPI):
    def __init__(self, client):
        super().__init__(client)
        self.invoice = InvoiceAPI(client)
