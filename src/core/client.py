"""Common configuration and request interface for WeChat clients."""

import asyncio
from abc import ABC, abstractmethod
from typing import Any, Callable, Optional, Type, overload

import httpx

from wechat_sdk.core.responses import ResultT

from .api import BaseWeChatAPI
from .session import TokenStore


class BaseWeChatClient(ABC):
    def __init__(
        self,
        *,
        timeout: float = 10.0,
        http_client: Optional[httpx.Client] = None,
        token_store: Optional[TokenStore] = None,
        max_retries: int = 0,
    ) -> None:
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
        """Send a relative path using the resource API's domain or the module default."""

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
        """Send a request without blocking the event loop."""
        return await self._arequest(method, path, **options)

    async def _arequest(self, method, path, **options):
        return await asyncio.to_thread(self.request, method, path, **options)
