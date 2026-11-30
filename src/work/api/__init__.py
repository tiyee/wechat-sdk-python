"""Enterprise WeChat API groups."""

from ...core import BaseWeChatAPI


class WorkAPI(BaseWeChatAPI):
    BASE_URL = "https://qyapi.weixin.qq.com/"
