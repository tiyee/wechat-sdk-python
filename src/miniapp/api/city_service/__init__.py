from typing import TYPE_CHECKING

from wechat_sdk.miniapp.base_api import MiniAppAPI

from .basic import BasicAPI
from .elder_medical import ElderMedicalAPI
from .medical_assistant import MedicalAssistantAPI

if TYPE_CHECKING:
    from wechat_sdk.miniapp.client import MiniAppClient


class CityServiceAPI(MiniAppAPI):
    def __init__(self, client: "MiniAppClient") -> None:
        super().__init__(client)
        self.basic = BasicAPI(client)
        self.elder_medical = ElderMedicalAPI(client)
        self.medical_assistant = MedicalAssistantAPI(client)
