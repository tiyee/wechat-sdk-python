"""微信公众号 qrcode 接口分组。"""

from ....core import BaseWeChatClient
from .qrcodejump import QRCodeJumpAPI
from .qrcodes import QRCodesAPI
from .shorten import ShortenAPI


class Qrcode:
    def __init__(self, client: BaseWeChatClient) -> None:
        self.qrcodes = QRCodesAPI(client)
        self.shorten = ShortenAPI(client)
        self.qrcodejump = QRCodeJumpAPI(client)
