"""WeChat SDK foundational components."""

from importlib.metadata import version as _distribution_version

from .core import (
    BaseWeChatAPI,
    BaseWeChatClient,
    ClientException,
    WeChatAPIError,
    WeChatBusinessError,
    WeChatError,
    WeChatNetworkError,
    WeChatSystemError,
    WeChatTransportError,
)

__version__ = _distribution_version("wechat-sdk-python")

__all__ = [
    "__version__",
    "BaseWeChatAPI",
    "BaseWeChatClient",
    "ClientException",
    "WeChatAPIError",
    "WeChatBusinessError",
    "WeChatError",
    "WeChatNetworkError",
    "WeChatSystemError",
    "WeChatTransportError",
]
