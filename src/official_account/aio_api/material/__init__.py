# Generated from src/official_account/api/material/__init__.py by tools/generate_aio_api.py.
"""微信公众号 material 接口分组。"""

from ....core import BaseWeChatClient
from .permanent import PermanentAPI
from .temporary import TemporaryAPI


class Material:
    def __init__(self, client: BaseWeChatClient) -> None:
        self.permanent = PermanentAPI(client)
        self.temporary = TemporaryAPI(client)
