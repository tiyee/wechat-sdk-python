"""Domain and routing shared by WeChat API groups.

Attributes:
    WECHAT_MEDIA_HOSTS: 微信素材下载使用的受信任域名。
"""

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

from .request import RequestParser, parse_body
from .responses import ResultT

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
    """检查下载地址是否为受信任的 HTTPS 地址.

    Args:
        value (object): 待校验的下载地址。
        hosts (Collection[str]): 允许下载的完整主机名集合。
        subdomains (Collection[str]): 允许的子域范围。

    Returns:
        bool: 地址满足协议、主机及端口限制时为 True。
    """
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
    """绑定微信客户端，管理接口域名并校验下载地址.

    Attributes:
        BASE_URL: 接口请求的基础地址。
        DOWNLOAD_HOSTS: 允许下载的主机名。
        DOWNLOAD_SUBDOMAINS: 允许下载的子域后缀。
        client: 当前资源绑定的客户端。
    """

    BASE_URL = "https://api.weixin.qq.com/"

    DOWNLOAD_HOSTS: Collection[str] = ()
    DOWNLOAD_SUBDOMAINS: Collection[str] = ()

    def _with_download_urls(
        self,
        processor: Callable[[Any], ResultT],
        *paths: str,
    ) -> Callable[[Any], ResultT]:
        """包装响应处理器，校验结果中的下载地址.

        Args:
            processor (Callable[[Any], ResultT]): 结果处理函数。
            *paths (str): 以点分隔的下载地址字段路径。

        Returns:
            Callable[[Any], ResultT]: 包含下载地址校验的处理器。
        """

        def check(value: Any, parts: list[str]) -> None:
            """沿字段路径检查嵌套的下载地址.

            Args:
                value (Any): 当前层级的响应数据。
                parts (list[str]): 尚未访问的字段路径。
            """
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
            """解析响应并校验下载地址.

            Args:
                data (Any): 待处理的数据。

            Returns:
                ResultT: 完成地址校验的响应对象。
            """
            result = processor(data)
            for path in paths:
                check(result, path.split("."))
            return result

        return process

    def __init__(self, client: ApiClientT) -> None:
        """将当前接口资源绑定到客户端.

        Args:
            client (ApiClientT): 绑定的客户端实例。
        """
        self._client = client

    @property
    def client(self) -> ApiClientT:
        """获取当前资源绑定的客户端.

        Returns:
            ApiClientT: 当前资源绑定的客户端。
        """
        return self._client

    @classmethod
    def _url(cls, path: str) -> httpx.URL:
        """校验相对路径并拼接接口域名.

        Args:
            path (str): 接口相对路径。

        Returns:
            httpx.URL: 校验后的完整请求地址。
        """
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
        """向当前资源所属的微信接口发送请求.

        Args:
            method (str): HTTP 请求方法。
            path (str): 接口相对路径。
            request_parser (Optional[RequestParser]): 用于校验和转换请求体的函数。
            **options (Any): 本次请求的查询参数、正文、请求头等选项。

        Returns:
            接口响应或处理器返回的业务对象。
        """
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
        """异步发送接口请求并处理响应.

        Args:
            method: HTTP 请求方法。
            path: 接口相对路径。
            request_parser: 用于校验和转换请求体的函数。
            **options: 本次请求的查询参数、正文、请求头等选项。

        Returns:
            解码后的响应或结果处理器返回的对象。
        """
        self._prepare_body(request_parser, options)
        return await self.client.arequest(method, path, api=type(self), **options)

    @staticmethod
    def _prepare_body(request_parser, options):
        """在发送前校验并更新请求正文.

        Args:
            request_parser: 用于校验和转换请求体的函数。
            options: 传递给下层调用的选项。
        """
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
