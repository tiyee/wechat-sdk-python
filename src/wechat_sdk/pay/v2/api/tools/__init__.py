from wechat_sdk.pay.v2._resource import V2Resource

from .authcodetoopenid import AuthcodetoopenidAPI


class ToolsAPI(V2Resource):
    def _init_children(self) -> None:
        self.authcodetoopenid = AuthcodetoopenidAPI(self.client)
