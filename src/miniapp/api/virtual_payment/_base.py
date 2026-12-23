"""小程序虚拟支付通用能力接口."""

from ...base_api import MiniAppAPI


class VirtualPaymentGroupAPI(MiniAppAPI):
    """小程序虚拟支付通用能力接口.

    Attributes:
        DOWNLOAD_HOSTS: 允许下载的主机名。
    """

    DOWNLOAD_HOSTS = (
        "api.weixin.qq.com",
        "api.mch.weixin.qq.com",
        "api2.mch.weixin.qq.com",
    )
