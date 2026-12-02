# Generated from src/miniapp/api/img_ocr/__init__.py by tools/generate_aio_api.py.
from typing import TYPE_CHECKING

from wechat_sdk.miniapp.aio_api._base import MiniAppAPI

from .img import ImgAPI
from .ocr import OcrAPI

if TYPE_CHECKING:
    from wechat_sdk.miniapp.client import MiniAppClient


class ImgOcrAPI(MiniAppAPI):
    def __init__(self, client: "MiniAppClient") -> None:
        super().__init__(client)
        self.img = ImgAPI(client)
        self.ocr = OcrAPI(client)
