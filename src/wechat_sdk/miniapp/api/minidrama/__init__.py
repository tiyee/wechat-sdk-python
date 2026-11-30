from typing import TYPE_CHECKING

from wechat_sdk.miniapp.base_api import MiniAppAPI

from .auditdrama import AuditdramaAPI
from .authorizeapp import AuthorizeappAPI
from .authorizecopyright import AuthorizecopyrightAPI
from .authorizedrama import AuthorizedramaAPI
from .usagedata import UsagedataAPI
from .vod_fileupload import VodFileuploadAPI
from .vod_media import VodMediaAPI

if TYPE_CHECKING:
    from wechat_sdk.miniapp.client import MiniAppClient


class MinidramaAPI(MiniAppAPI):
    def __init__(self, client: "MiniAppClient") -> None:
        super().__init__(client)
        self.auditdrama = AuditdramaAPI(client)
        self.authorizeapp = AuthorizeappAPI(client)
        self.authorizecopyright = AuthorizecopyrightAPI(client)
        self.authorizedrama = AuthorizedramaAPI(client)
        self.usagedata = UsagedataAPI(client)
        self.vod_fileupload = VodFileuploadAPI(client)
        self.vod_media = VodMediaAPI(client)
