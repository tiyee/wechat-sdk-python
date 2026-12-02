# Generated from src/miniapp/api/novel/__init__.py by tools/generate_aio_api.py.
from typing import TYPE_CHECKING

from wechat_sdk.miniapp.aio_api._base import MiniAppAPI

from .auth import AuthAPI
from .business import BusinessAPI
from .other import OtherAPI
from .preview import PreviewAPI

if TYPE_CHECKING:
    from wechat_sdk.miniapp.client import MiniAppClient


class NovelAPI(MiniAppAPI):
    def __init__(self, client: "MiniAppClient") -> None:
        super().__init__(client)
        self.auth = AuthAPI(client)
        self.business = BusinessAPI(client)
        self.other = OtherAPI(client)
        self.preview = PreviewAPI(client)
