from wechat_sdk.pay.v2._resource import V2Resource

from .authcodetoopenid import AuthCodeToOpenIdAPI


class ToolsAPI(V2Resource):
    def _init_children(self) -> None:
        self.auth_code_to_openid = AuthCodeToOpenIdAPI(self.client)
