"""微信公众号 draftbox 接口分组。"""

from ....core import BaseWeChatClient
from .draftmanage import DraftManageAPI
from .shop import ShopAPI


class DraftBox:
    def __init__(self, client: BaseWeChatClient) -> None:
        self.draft_manage = DraftManageAPI(client)
        self.shop = ShopAPI(client)
