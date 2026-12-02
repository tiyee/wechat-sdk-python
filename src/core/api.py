"""Domain and routing shared by WeChat API groups."""

from abc import ABC
from typing import (
    TYPE_CHECKING,
    Any,
    Callable,
    Collection,
    Generic,
    Optional,
    TypeVar,
    overload,
)

import httpx

from wechat_sdk.core.request import RequestParser, parse_body
from wechat_sdk.core.responses import ResultT

if TYPE_CHECKING:
    from .client import BaseWeChatClient


ApiClientT = TypeVar("ApiClientT", bound="BaseWeChatClient")


WECHAT_MEDIA_HOSTS = (
    "api.weixin.qq.com",
    "mmbiz.qpic.cn",
    "mmbiz.qlogo.cn",
    "mpvideo.qpic.cn",
    "wxapp.tc.qq.com",
    "mp.weixin.qq.com",
)


def trusted_download_url(
    value: object, hosts: Collection[str], subdomains: Collection[str] = ()
) -> bool:
    if not isinstance(value, str) or any(
        c.isspace() or ord(c) < 32 or c == "\\" for c in value
    ):
        return False
    try:
        url = httpx.URL(value)
    except (httpx.InvalidURL, ValueError):
        return False
    return (
        url.scheme == "https"
        and bool(url.host)
        and (
            url.host in hosts
            or any(url.host.endswith("." + suffix) for suffix in subdomains)
        )
        and url.port is None
        and not url.userinfo
        and not url.fragment
    )


class BaseWeChatAPI(ABC, Generic[ApiClientT]):
    BASE_URL = "https://api.weixin.qq.com/"

    DOWNLOAD_HOSTS: Collection[str] = ()
    DOWNLOAD_SUBDOMAINS: Collection[str] = ()

    def _with_download_urls(
        self,
        processor: Callable[[Any], ResultT],
        *paths: str,
    ) -> Callable[[Any], ResultT]:
        def check(value: Any, parts: list[str]) -> None:
            if isinstance(value, list) and parts:
                for item in value:
                    check(item, parts)
            elif parts:
                check(getattr(value, parts[0], None), parts[1:])
            elif (
                value is not None
                and value != ""
                and not trusted_download_url(
                    value, self.DOWNLOAD_HOSTS, self.DOWNLOAD_SUBDOMAINS
                )
            ):
                raise self.client.system_error(
                    "Unexpected WeChat download URL", client=self.client
                )

        def process(data: Any) -> ResultT:
            result = processor(data)
            for path in paths:
                check(result, path.split("."))
            return result

        return process

    def __init__(self, client: ApiClientT) -> None:
        self._client = client

    @property
    def client(self) -> ApiClientT:
        return self._client

    @classmethod
    def _url(cls, path: str) -> httpx.URL:
        if (
            not path.startswith("/")
            or path.startswith("//")
            or "#" in path
            or "\\" in path
        ):
            raise ValueError("Expected a WeChat API path beginning with a single slash")
        return httpx.URL(cls.BASE_URL.rstrip("/") + path)

    @overload
    def _request(
        self,
        method: str,
        path: str,
        *,
        request_parser: Optional[RequestParser] = None,
        result_processor: Callable[[Any], ResultT],
        **options: Any,
    ) -> ResultT: ...
    @overload
    def _request(
        self,
        method: str,
        path: str,
        *,
        request_parser: Optional[RequestParser] = None,
        result_processor: None = None,
        **options: Any,
    ) -> Any: ...

    def _request(
        self,
        method: str,
        path: str,
        *,
        request_parser: Optional[RequestParser] = None,
        **options: Any,
    ):
        self._prepare_body(request_parser, options)
        return self.client.request(method, path, api=type(self), **options)

    @overload
    async def _arequest(
        self,
        method: str,
        path: str,
        *,
        request_parser: Optional[RequestParser] = None,
        result_processor: Callable[[Any], ResultT],
        **options: Any,
    ) -> ResultT: ...
    @overload
    async def _arequest(
        self,
        method: str,
        path: str,
        *,
        request_parser: Optional[RequestParser] = None,
        result_processor: None = None,
        **options: Any,
    ) -> Any: ...

    async def _arequest(self, method, path, *, request_parser=None, **options):
        self._prepare_body(request_parser, options)
        return await self.client.arequest(method, path, api=type(self), **options)

    @staticmethod
    def _prepare_body(request_parser, options):
        if request_parser is not None:
            body_keys = [
                key for key in ("json", "data") if options.get(key) is not None
            ]
            if len(body_keys) != 1 or options.get("content") is not None:
                raise ValueError(
                    "request_parser requires one structured JSON or form body"
                )
            key = body_keys[0]
            if key == "json" and options.get("files"):
                raise ValueError("Multipart requests must supply form fields via data")
            options[key] = parse_body(options[key], request_parser)
