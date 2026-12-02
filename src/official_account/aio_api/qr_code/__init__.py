# Generated from src/official_account/api/qr_code/__init__.py by tools/generate_aio_api.py.
"""微信公众号 qr_code 接口分组。"""

from ....core import BaseWeChatClient
from .qr_code_jump import QRCodeJumpAPI
from .qr_codes import QRCodesAPI
from .shorten import ShortenAPI


class QrCode:
    def __init__(self, client: BaseWeChatClient) -> None:
        self.qr_codes = QRCodesAPI(client)
        self.shorten = ShortenAPI(client)
        self.qr_code_jump = QRCodeJumpAPI(client)
