# Generated from src/official_account/api/web_dev/__init__.py by tools/generate_aio_api.py.
"""微信公众号 web_dev 接口分组。"""

from ....core import BaseWeChatClient
from .access import AccessAPI
from .js import JSAPI


class WebDev:
    def __init__(self, client: BaseWeChatClient) -> None:
        self.access = AccessAPI(client)
        self.js = JSAPI(client)
        self.js_sdk = self.js
