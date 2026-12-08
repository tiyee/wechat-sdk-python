# Generated from src/miniapp/api/virtual_payment/_base.py by tools/generate_aio_api.py.
from .._base import MiniAppAPI


class VirtualPaymentGroupAPI(MiniAppAPI):
    DOWNLOAD_HOSTS = (
        "api.weixin.qq.com",
        "api.mch.weixin.qq.com",
        "api2.mch.weixin.qq.com",
    )
