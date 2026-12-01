from wechat_sdk.miniapp.base_api import MiniAppAPI


class VirtualPaymentGroupAPI(MiniAppAPI):
    DOWNLOAD_HOSTS = (
        "api.weixin.qq.com",
        "api.mch.weixin.qq.com",
        "api2.mch.weixin.qq.com",
    )
