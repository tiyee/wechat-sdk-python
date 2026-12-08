from typing import TYPE_CHECKING

from .basic import BasicAPI
from .cooperation_gift import CooperationGiftAPI

if TYPE_CHECKING:
    from ....client import StoreClient


class MiniAndStore:
    def __init__(self, client: "StoreClient") -> None:
        self.basic = BasicAPI(client)
        self.cooperation_gift = CooperationGiftAPI(client)
