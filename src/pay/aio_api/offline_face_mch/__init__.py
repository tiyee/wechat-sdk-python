# Generated from src/pay/api/offline_face_mch/__init__.py by tools/generate_aio_api.py.
from wechat_sdk.pay._resource import PayResource

from .organizations import OrganizationsAPI
from .tokens import TokensAPI


class OfflineFaceMchAPI(PayResource):
    def _init_children(self) -> None:
        self.organizations = OrganizationsAPI(self.client)
        self.tokens = TokensAPI(self.client)
