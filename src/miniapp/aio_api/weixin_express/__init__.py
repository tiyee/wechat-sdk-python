# Generated from src/miniapp/api/weixin_express/__init__.py by tools/generate_aio_api.py.
from typing import TYPE_CHECKING

from wechat_sdk.miniapp.aio_api._base import MiniAppAPI

from .express_msg import ExpressMsgAPI
from .express_return import ExpressReturnAPI
from .express_search import ExpressSearchAPI
from .freight import FreightAPI
from .msg_push import MsgPushAPI
from .same_city_distribution import SameCityDistributionAPI

if TYPE_CHECKING:
    from wechat_sdk.miniapp.client import MiniAppClient


class WeixinExpressAPI(MiniAppAPI):
    def __init__(self, client: "MiniAppClient") -> None:
        super().__init__(client)
        self.express_msg = ExpressMsgAPI(client)
        self.express_return = ExpressReturnAPI(client)
        self.express_search = ExpressSearchAPI(client)
        self.freight = FreightAPI(client)
        self.msg_push = MsgPushAPI(client)
        self.same_city_distribution = SameCityDistributionAPI(client)
