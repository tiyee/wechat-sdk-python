"""Exceptions raised by Work clients."""

from ...core.exceptions import (
    WeChatBusinessError,
    WeChatError,
    WeChatNetworkError,
    WeChatSystemError,
    WeChatTransportError,
)


class WorkError(WeChatError):
    """Base class for Work errors."""


class WorkAPIError(WeChatBusinessError, WorkError):
    """The Work API reported a business error."""


class WorkTransportError(WeChatTransportError, WorkError):
    """The Work request failed or returned an invalid response."""


class WorkNetworkError(WeChatNetworkError, WorkTransportError):
    """A retryable Work network failure."""


class WorkSystemError(WeChatSystemError, WorkTransportError):
    """The Work service failed or returned an unusable response."""


class CallbackError(WorkError):
    """企业微信回调处理错误，不含报文和凭据."""


class CallbackConfigError(CallbackError, ValueError):
    """回调缺少有效的密钥、身份或存储配置."""


class CallbackSignatureError(CallbackError):
    """回调签名无效."""


class CallbackDecryptError(CallbackError):
    """回调密文或解密后的数据包无效."""


class CallbackIdentityError(CallbackError):
    """回调接收方与已绑定身份不一致."""


class CallbackFormatError(CallbackError):
    """回调结构、字段或被动回复不符合协议."""


class TicketError(CallbackError):
    """票据缺失、过期、冲突或存储访问失败."""
