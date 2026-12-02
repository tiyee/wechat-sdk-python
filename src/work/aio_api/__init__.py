# Generated from src/work/api/__init__.py by tools/generate_aio_api.py.
"""Enterprise WeChat API resources."""

from typing import Any, Callable

from wechat_sdk.core.api import BaseWeChatAPI, trusted_download_url
from wechat_sdk.core.responses import ResultT

from .._field_names import wire_body
from .._media import Upload as Upload
from .._media import multipart_media


class WorkAPI(BaseWeChatAPI):
    BASE_URL = "https://qyapi.weixin.qq.com/"
    DOWNLOAD_HOSTS = (
        "work.weixin.qq.com",
        "qyapi.weixin.qq.com",
    )
    DOWNLOAD_SUBDOMAINS = (
        "weixin.qq.com",
        "weiyun.com",
        "qpic.cn",
        "meeting.tencent.com",
        "meeting.qq.com",
    )

    async def _arequest(self, method, path, *, credential="corp", **options):
        return await super()._arequest(method, path, credential=credential, **options)

    _checked_body = staticmethod(wire_body)

    async def _upload(
        self,
        path: str,
        *,
        media: Upload,
        result_processor: Callable[[Any], ResultT],
        **options,
    ) -> ResultT:
        return await self._arequest(
            "POST",
            path,
            **multipart_media(media),
            result_processor=result_processor,
            **options,
        )

    def _validate_download_url(self, value: object) -> None:
        if value not in (None, "") and not trusted_download_url(
            value, self.DOWNLOAD_HOSTS, self.DOWNLOAD_SUBDOMAINS
        ):
            raise self.client.system_error(
                "Unexpected WeCom download URL", client=self.client
            )

    def _downloads(
        self, parser: Callable[[object], ResultT], *keys: str
    ) -> Callable[[object], ResultT]:
        def validate(value):
            if isinstance(value, list):
                for item in value:
                    validate(item)
            elif isinstance(value, dict):
                for name, item in value.items():
                    if name in keys:
                        self._validate_download_url(item)
                    else:
                        validate(item)

        def process(data: object) -> ResultT:
            validate(data)
            return parser(data)

        return process
