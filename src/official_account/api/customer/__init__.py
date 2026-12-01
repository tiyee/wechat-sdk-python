"""微信公众号 customer 接口分组。"""

from ....core import BaseWeChatClient
from .mess_ctrl import MessCtrlAPI
from .message import MessageAPI
from .servicer_manage import ServicerManageAPI


class Customer:
    def __init__(self, client: BaseWeChatClient) -> None:
        self.message = MessageAPI(client)
        self.mess_ctrl = MessCtrlAPI(client)
        self.servicer_manage = ServicerManageAPI(client)
