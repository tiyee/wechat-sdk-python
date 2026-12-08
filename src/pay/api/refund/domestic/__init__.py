from ...._resource import PayResource
from .refunds import RefundsAPI


class DomesticAPI(PayResource):
    def _init_children(self) -> None:
        self.refunds = RefundsAPI(self.client)
