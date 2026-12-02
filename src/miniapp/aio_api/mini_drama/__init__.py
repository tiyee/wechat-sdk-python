# Generated from src/miniapp/api/mini_drama/__init__.py by tools/generate_aio_api.py.
from typing import TYPE_CHECKING

from wechat_sdk.miniapp.aio_api._base import MiniAppAPI

from .audit_drama import AuditDramaAPI
from .authorize_app import AuthorizeAppAPI
from .authorize_copyright import AuthorizeCopyrightAPI
from .authorize_drama import AuthorizeDramaAPI
from .usage_data import UsageDataAPI
from .vod_file_upload import VodFileUploadAPI
from .vod_media import VodMediaAPI

if TYPE_CHECKING:
    from wechat_sdk.miniapp.client import MiniAppClient


class MiniDramaAPI(MiniAppAPI):
    def __init__(self, client: "MiniAppClient") -> None:
        super().__init__(client)
        self.audit_drama = AuditDramaAPI(client)
        self.authorize_app = AuthorizeAppAPI(client)
        self.authorize_copyright = AuthorizeCopyrightAPI(client)
        self.authorize_drama = AuthorizeDramaAPI(client)
        self.usage_data = UsageDataAPI(client)
        self.vod_file_upload = VodFileUploadAPI(client)
        self.vod_media = VodMediaAPI(client)
