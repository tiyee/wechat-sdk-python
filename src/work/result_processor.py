"""企业微信结果处理：检查 errcode，默认返回完整结果。"""

from ..core.result_processor import AccountResultProcessor
from .models.media.media import MediaDownload


class ResultProcessor(AccountResultProcessor):
    def media_download(self, data: object) -> MediaDownload:
        if not isinstance(data, MediaDownload):
            raise self.client.system_error("Expected a WeCom media download")
        return data

    def media_content(self, data: object) -> bytes:
        return self.media_download(data).content


__all__ = ["ResultProcessor"]
