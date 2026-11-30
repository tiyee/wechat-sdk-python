from typing import TYPE_CHECKING

from wechat_sdk.miniapp.base_api import MiniAppAPI

from .img import ImgAPI
from .ocr import OcrAPI

if TYPE_CHECKING:
    from wechat_sdk.miniapp.client import MiniAppClient


class ImgOcrAPI(MiniAppAPI):
    def __init__(self, client: "MiniAppClient") -> None:
        super().__init__(client)
        self.img = ImgAPI(client)
        self.ocr = OcrAPI(client)
