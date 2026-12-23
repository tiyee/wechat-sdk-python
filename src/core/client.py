"""Common configuration and request interface for WeChat clients."""

import asyncio
from abc import ABC, abstractmethod
from typing import Any, Callable, Optional, Type, overload

import httpx

from .api import BaseWeChatAPI
from .responses import ResultT
from .session import TokenStore


class BaseWeChatClient(ABC):
    """定义微信客户端的配置和请求约定.

    Attributes:
        timeout: HTTP 请求超时配置。
        http_client: 执行请求的 HTTP 客户端。
        token_store: 凭据存储后端。
        max_retries: 最大重试次数。
    """

    def __init__(
        self,
        *,
        timeout: float = 10.0,
        http_client: Optional[httpx.Client] = None,
        token_store: Optional[TokenStore] = None,
        max_retries: int = 0,
    ) -> None:
        """配置 HTTP 连接、超时、凭据存储和重试次数.

        Args:
            timeout (float): HTTP 请求超时配置。
            http_client (Optional[httpx.Client]): 执行请求的 HTTP 客户端。
            token_store (Optional[TokenStore]): 缓存访问凭据的存储后端。
            max_retries (int): 最大重试次数。
        """
        if max_retries < 0:
            raise ValueError("max_retries must be non-negative")
        self.timeout = timeout
        self.http_client = http_client
        self.token_store = token_store
        self.max_retries = max_retries

    @overload
    def request(
        self,
        method: str,
        path: str,
        *,
        result_processor: Callable[[Any], ResultT],
        **options: Any,
    ) -> ResultT: ...
    @overload
    def request(
        self, method: str, path: str, *, result_processor: None = None, **options: Any
    ) -> Any: ...

    @abstractmethod
    def request(
        self,
        method: str,
        path: str,
        *,
        api: Optional[Type[BaseWeChatAPI]] = None,
        **options: Any,
    ) -> Any:
        """Send a relative path using the resource API's domain or the module default.

        Args:
            method (str): HTTP 请求方法。
            path (str): 接口相对路径。
            api (Optional[Type[BaseWeChatAPI]]): 提供域名和路径校验的资源类。
            **options (Any): 本次请求的查询参数、正文、请求头等选项。

        Returns:
            Any: 解码后的响应或结果处理器返回的对象。
        """

    @overload
    async def arequest(
        self,
        method: str,
        path: str,
        *,
        result_processor: Callable[[Any], ResultT],
        **options: Any,
    ) -> ResultT: ...
    @overload
    async def arequest(
        self, method: str, path: str, *, result_processor: None = None, **options: Any
    ) -> Any: ...

    async def arequest(self, method: str, path: str, **options: Any) -> Any:
        """Send a request without blocking the event loop.

        Args:
            method (str): HTTP 请求方法。
            path (str): 接口相对路径。
            **options (Any): 本次请求的查询参数、正文、请求头等选项。

        Returns:
            Any: 解码后的响应或结果处理器返回的对象。
        """
        return await self._arequest(method, path, **options)

    async def _arequest(self, method, path, **options):
        """异步发送接口请求并处理响应.

        Args:
            method: HTTP 请求方法。
            path: 接口相对路径。
            **options: 本次请求的查询参数、正文、请求头等选项。

        Returns:
            解码后的响应或结果处理器返回的对象。
        """
        return await asyncio.to_thread(self.request, method, path, **options)
