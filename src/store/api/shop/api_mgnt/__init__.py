from typing import TYPE_CHECKING

from .common import CommonAPI
from .resource import ResourceAPI

if TYPE_CHECKING:
    from wechat_sdk.store.client import StoreClient


class ApiMgnt:
    def __init__(self, client: "StoreClient") -> None:
        self.common = CommonAPI(client)
        self.resource = ResourceAPI(client)
