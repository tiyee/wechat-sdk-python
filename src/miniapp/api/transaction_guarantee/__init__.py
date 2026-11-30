from typing import TYPE_CHECKING

from wechat_sdk.miniapp.base_api import MiniAppAPI

from .basic import BasicAPI
from .comment import CommentAPI
from .complaint import ComplaintAPI

if TYPE_CHECKING:
    from wechat_sdk.miniapp.client import MiniAppClient


class TransactionGuaranteeAPI(MiniAppAPI):
    def __init__(self, client: "MiniAppClient") -> None:
        super().__init__(client)
        self.basic = BasicAPI(client)
        self.comment = CommentAPI(client)
        self.complaint = ComplaintAPI(client)
