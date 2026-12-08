from .. import WorkAPI
from .invoice.invoice import InvoiceAPI


class CardAPI(WorkAPI):
    def __init__(self, client):
        super().__init__(client)
        self.invoice = InvoiceAPI(client)
