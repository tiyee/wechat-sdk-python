from wechat_sdk.pay.v2._resource import V2Resource

from .customs import CustomsAPI
from .newcustoms import NewcustomsAPI


class MchAPI(V2Resource):
    def _init_children(self) -> None:
        self.customs = CustomsAPI(self.client)
        self.newcustoms = NewcustomsAPI(self.client)
