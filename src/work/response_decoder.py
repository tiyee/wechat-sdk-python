"""Wire decoding for WeCom JSON and file responses."""

from ..core.response_decoder import JSONResponseDecoder
from .models.media.media import MediaDownload


class ResponseDecoder(JSONResponseDecoder):
    def download(self, response):
        if not response.is_success:
            return self.json(response)
        content = response.content
        if not content:
            raise self.client.system_error("WeCom returned an empty download")
        # A temporary file can itself be text, JSON, or CSV. A JSON envelope
        # without a filename can instead be an error or a QR-code URL.
        disposition = response.headers.get("Content-Disposition", "")
        is_attachment = disposition.partition(";")[0].strip().lower() == "attachment"
        if response.status_code != 206 and not is_attachment:
            if content.removeprefix(b"\xef\xbb\xbf").lstrip().startswith(b"{"):
                try:
                    value = self.json(response)
                except ValueError:
                    pass
                else:
                    if isinstance(value, dict) and (
                        "errcode" in value or "qrcode" in value
                    ):
                        return value
        return content

    def media(self, response):
        data = self.download(response)
        if isinstance(data, bytes):
            return MediaDownload(data, response.status_code, response.headers)
        return data
