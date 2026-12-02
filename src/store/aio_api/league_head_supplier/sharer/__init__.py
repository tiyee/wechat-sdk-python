# Generated from src/store/api/league_head_supplier/sharer/__init__.py by tools/generate_aio_api.py.
from typing import TYPE_CHECKING

from .account import AccountAPI
from .article import ArticleAPI
from .clue import ClueAPI
from .coupon import CouponAPI
from .get_shop import GetShopAPI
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
        self.get_shop = GetShopAPI(client)
        self.live = LiveAPI(client)
        self.video = VideoAPI(client)
