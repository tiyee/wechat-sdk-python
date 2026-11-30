from typing import TYPE_CHECKING

from .account import AccountAPI
from .article import ArticleAPI
from .clue import ClueAPI
from .coupon import CouponAPI
from .getshop import GetshopAPI
from .live import LiveAPI
from .video import VideoAPI

if TYPE_CHECKING:
    from wechat_sdk.store.client import StoreClient


class Sharer:
    def __init__(self, client: "StoreClient") -> None:
        self.account = AccountAPI(client)
        self.article = ArticleAPI(client)
        self.clue = ClueAPI(client)
        self.coupon = CouponAPI(client)
        self.getshop = GetshopAPI(client)
        self.live = LiveAPI(client)
        self.video = VideoAPI(client)
