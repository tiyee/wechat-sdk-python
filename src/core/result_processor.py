"""Common result transformations for validated WeChat responses."""

from .exceptions import WeChatSystemError


class ResultProcessor:
    """微信公共组件的业务结果转换器.

    Attributes:
        system_error: 系统错误对应的异常类型。
    """

    def __init__(self, system_error: type[WeChatSystemError]) -> None:
        """指定响应数据不符合预期时使用的异常类型.

        Args:
            system_error (type[WeChatSystemError]): 协议校验失败时使用的异常类型。
        """
        self.system_error = system_error

    @staticmethod
    def identity(data):
        """返回已经通过协议校验的结果.

        Args:
            data: 待处理的数据。

        Returns:
            未经转换的原始值。
        """
        return data

    def binary(self, data: object) -> bytes:
        """返回下载文件的原始字节.

        Args:
            data (object): 待处理的数据。

        Returns:
            bytes: 响应中的原始字节。
        """
        if not isinstance(data, bytes):
            raise self.system_error("Expected a WeChat file download")
        return data
