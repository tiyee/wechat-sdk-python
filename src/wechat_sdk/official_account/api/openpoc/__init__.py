"""微信公众号 openpoc 接口分组。"""

from ....core import BaseWeChatClient
from .ai import AIAPI
from .image import ImageAPI
from .ocr import OCRAPI


class Openpoc:
    def __init__(self, client: BaseWeChatClient) -> None:
        self.ai = AIAPI(client)
        self.image = ImageAPI(client)
        self.ocr = OCRAPI(client)
