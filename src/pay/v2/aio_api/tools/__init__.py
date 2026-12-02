# Generated from src/pay/v2/api/tools/__init__.py by tools/generate_aio_api.py.
from wechat_sdk.pay.v2._resource import V2Resource

from .auth_code_to_open_id import AuthCodeToOpenIdAPI


class ToolsAPI(V2Resource):
    def _init_children(self) -> None:
        self.auth_code_to_open_id = AuthCodeToOpenIdAPI(self.client)

    @property
    def auth_code_to_openid(self) -> AuthCodeToOpenIdAPI:
        return self.auth_code_to_open_id
