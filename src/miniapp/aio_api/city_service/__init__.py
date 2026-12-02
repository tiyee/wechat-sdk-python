# Generated from src/miniapp/api/city_service/__init__.py by tools/generate_aio_api.py.
from typing import TYPE_CHECKING

from wechat_sdk.miniapp.aio_api._base import MiniAppAPI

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
