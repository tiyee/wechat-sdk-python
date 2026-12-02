# Generated from src/official_account/api/notify/__init__.py by tools/generate_aio_api.py.
"""微信公众号 notify 接口分组。"""

from ....core import BaseWeChatClient
from .auto_replies import AutoRepliesAPI
from .message import MessageAPI
from .notify import SubscribeNotifyAPI
from .subscribe import SubscribeAPI
from .template import TemplateAPI


class Notify:
    def __init__(self, client: BaseWeChatClient) -> None:
        self.message = MessageAPI(client)
        self.template = TemplateAPI(client)
        self.notify = SubscribeNotifyAPI(client)
        self.subscribe = SubscribeAPI(client)
        self.auto_replies = AutoRepliesAPI(client)
