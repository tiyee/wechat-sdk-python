# Generated from src/official_account/api/draft_box/__init__.py by tools/generate_aio_api.py.
"""微信公众号 draft_box 接口分组。"""

from ....core import BaseWeChatClient
from .draft_manage import DraftManageAPI
from .shop import ShopAPI


class DraftBox:
    def __init__(self, client: BaseWeChatClient) -> None:
        self.draft_manage = DraftManageAPI(client)
        self.shop = ShopAPI(client)
