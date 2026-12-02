# Generated from src/pay/v2/api/mch/__init__.py by tools/generate_aio_api.py.
from wechat_sdk.pay.v2._resource import V2Resource

from .customs import CustomsAPI
from .new_customs import NewCustomsAPI


class MchAPI(V2Resource):
    def _init_children(self) -> None:
        self.customs = CustomsAPI(self.client)
        self.new_customs = NewCustomsAPI(self.client)
