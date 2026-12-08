"""企业微信素材下载结果转换。"""

from ..core.result_processor import ResultProcessor as BaseResultProcessor
from .models.media.media import MediaDownload


class ResultProcessor(BaseResultProcessor):
    def media_download(self, data: object) -> MediaDownload:
        if not isinstance(data, MediaDownload):
            raise self.system_error("Expected a WeCom media download")
        return data

    def media_content(self, data: object) -> bytes:
        return self.media_download(data).content


__all__ = ["ResultProcessor"]
