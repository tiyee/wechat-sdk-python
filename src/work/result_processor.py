"""企业微信素材下载结果转换."""

from ..core.result_processor import ResultProcessor as BaseResultProcessor
from .models.media.media import MediaDownload


class ResultProcessor(BaseResultProcessor):
    """企业微信的业务结果转换器."""

    def media_download(self, data: object) -> MediaDownload:
        """取得带 HTTP 元数据的素材下载结果.

        Args:
            data (object): 待处理的数据。

        Returns:
            MediaDownload: 包含正文、状态码和响应头的下载结果。
        """
        if not isinstance(data, MediaDownload):
            raise self.system_error("Expected a WeCom media download")
        return data

    def media_content(self, data: object) -> bytes:
        """取得素材下载结果的正文.

        Args:
            data (object): 待处理的数据。

        Returns:
            bytes: 下载的文件字节。
        """
        return self.media_download(data).content


__all__ = ["ResultProcessor"]
