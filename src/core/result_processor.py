"""Common result processing for validated WeChat responses."""

import json

from .._transport import raise_api_error
from .exceptions import WeChatBusinessError


class ResultProcessor:
    def __init__(self, client):
        self.client = client

    @staticmethod
    def identity(data):
        """返回已经通过协议校验的结果。"""
        return data

    def check_err_code(self, data, status):
        """顶层 errcode 非空且非零时，抛出当前模块的微信异常。"""
        code = data.get("errcode")
        if code is None or (isinstance(code, str) and not code.strip()):
            return
        check_error_code(self.client, code, data.get("errmsg", ""), status)

    def check_errcode(self, data, status, **options):
        return self.check_err_code(data, status, **options)

    def binary(self, data: object) -> bytes:
        """返回下载文件的原始字节。"""
        if not isinstance(data, bytes):
            raise self.client.system_error("Expected a WeChat file download")
        return data

    def check_file_error(self, content: bytes, status: int, **options) -> None:
        """下载接口有时会用文件的 Content-Type 返回 JSON 错误。"""
        if not content.removeprefix(b"\xef\xbb\xbf").lstrip().startswith(b"{"):
            return
        try:
            data = json.loads(content)
        except ValueError:
            return
        self.check_errcode(data, status, **options)


class AccountResultProcessor(ResultProcessor):
    def check_err_code(self, data, status, *, managed_token=None):
        try:
            super().check_err_code(data, status)
        except WeChatBusinessError as exc:
            if managed_token is not None and exc.code in (40001, 40014, 42001):
                self.client._invalidate_cached_token(managed_token)
            raise

    def check_error(self, path, data, status, *, managed_token=None):
        """检查微信 JSON 响应的 errcode 和 errmsg。"""
        self.check_errcode(data, status, managed_token=managed_token)


def check_error_code(client, code, message, status: int) -> None:
    if isinstance(code, str):
        try:
            code = int(code)
        except ValueError:
            pass  # Preserve nonnumeric API codes on the exception.
    if code != 0:
        raise_api_error(client, code, message, status)
