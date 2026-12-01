"""微信公众号 customer 接口分组。"""

from ....core import BaseWeChatClient
from .message import MessageAPI
from .messctrl import MessCtrlAPI
from .servicermanage import ServicerManageAPI


class Customer:
    def __init__(self, client: BaseWeChatClient) -> None:
        self.message = MessageAPI(client)
        self.mess_ctrl = MessCtrlAPI(client)
        self.servicer_manage = ServicerManageAPI(client)
