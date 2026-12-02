# Generated from src/official_account/api/open_poc/__init__.py by tools/generate_aio_api.py.
"""微信公众号 open_poc 接口分组。"""

from ....core import BaseWeChatClient
from .ai import AIAPI
from .image import ImageAPI
from .ocr import OCRAPI


class OpenPoc:
    def __init__(self, client: BaseWeChatClient) -> None:
        self.ai = AIAPI(client)
        self.image = ImageAPI(client)
        self.ocr = OCRAPI(client)
