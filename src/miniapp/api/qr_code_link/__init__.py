from typing import TYPE_CHECKING

from wechat_sdk.miniapp.base_api import MiniAppAPI

from .qr_code import QrCodeAPI
from .short_link import ShortLinkAPI
from .url_link import UrlLinkAPI
from .url_scheme import UrlSchemeAPI

if TYPE_CHECKING:
    from wechat_sdk.miniapp.client import MiniAppClient


class QrCodeLinkAPI(MiniAppAPI):
    def __init__(self, client: "MiniAppClient") -> None:
        super().__init__(client)
        self.qr_code = QrCodeAPI(client)
        self.short_link = ShortLinkAPI(client)
        self.url_link = UrlLinkAPI(client)
        self.url_scheme = UrlSchemeAPI(client)
