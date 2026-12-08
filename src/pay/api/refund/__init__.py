from ..._resource import PayResource
from .domestic import DomesticAPI


class RefundAPI(PayResource):
    def _init_children(self) -> None:
        self.domestic = DomesticAPI(self.client)
