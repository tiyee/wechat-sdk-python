"""Common result transformations for validated WeChat responses."""

from .exceptions import WeChatSystemError


class ResultProcessor:
    def __init__(self, system_error: type[WeChatSystemError]) -> None:
        self.system_error = system_error

    @staticmethod
    def identity(data):
        """返回已经通过协议校验的结果。"""
        return data

    def binary(self, data: object) -> bytes:
        """返回下载文件的原始字节。"""
        if not isinstance(data, bytes):
            raise self.system_error("Expected a WeChat file download")
        return data
