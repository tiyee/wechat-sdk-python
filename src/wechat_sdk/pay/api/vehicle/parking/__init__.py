from wechat_sdk.pay._resource import PayResource

from .parkings import ParkingsAPI
from .services import ServicesAPI


class ParkingAPI(PayResource):
    def _init_children(self) -> None:
        self.parkings = ParkingsAPI(self.client)
        self.services = ServicesAPI(self.client)
