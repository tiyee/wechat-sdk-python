from typing import TYPE_CHECKING

from wechat_sdk.miniapp.base_api import MiniAppAPI

from .basic import BasicAPI
from .elder_medical import ElderMedicalAPI
from .medicalassistant import MedicalassistantAPI

if TYPE_CHECKING:
    from wechat_sdk.miniapp.client import MiniAppClient


class CityserviceAPI(MiniAppAPI):
    def __init__(self, client: "MiniAppClient") -> None:
        super().__init__(client)
        self.basic = BasicAPI(client)
        self.elder_medical = ElderMedicalAPI(client)
        self.medicalassistant = MedicalassistantAPI(client)
