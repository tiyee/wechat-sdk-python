# Generated from src/miniapp/api/qr_code_link/__init__.py by tools/generate_aio_api.py.
from typing import TYPE_CHECKING

from wechat_sdk.miniapp.aio_api._base import MiniAppAPI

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
