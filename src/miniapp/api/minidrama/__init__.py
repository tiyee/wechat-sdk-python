from typing import TYPE_CHECKING

from wechat_sdk.miniapp.base_api import MiniAppAPI

from .auditdrama import AuditDramaAPI
from .authorizeapp import AuthorizeAppAPI
from .authorizecopyright import AuthorizeCopyrightAPI
from .authorizedrama import AuthorizeDramaAPI
from .usagedata import UsageDataAPI
from .vod_fileupload import VodFileUploadAPI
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
