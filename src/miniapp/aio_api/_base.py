# Generated from src/miniapp/base_api.py by tools/generate_aio_api.py.
"""Wire encodings shared by Mini Program API groups."""

from contextlib import ExitStack
from functools import wraps
from inspect import iscoroutinefunction, signature
from typing import TYPE_CHECKING, Any, Callable, Dict

from wechat_sdk.core.responses import ResultT

from ...core import BaseWeChatAPI
from ...core.request import JSON, File, open_media

if TYPE_CHECKING:
    from ..client import MiniAppClient as MiniAppClient


def _legacy_positionals(last: str):
    """保留旧调用的位置参数顺序，同时允许省略前面的签名参数。"""

    def decorate(method):
        params = signature(method).parameters
        names = tuple(params)
        stop = names.index(last) + 1
        start = next(
            i for i, p in enumerate(params.values()) if p.kind == p.KEYWORD_ONLY
        )

        @wraps(method)
        def call(*args, **kwargs):
            if len(args) > stop:
                raise TypeError("Too many positional arguments")
            for name, value in zip(names[start:stop], args[start:]):
                if name in kwargs:
                    raise TypeError(f"Multiple values for {name}")
                kwargs[name] = value
            return method(*args[:start], **kwargs)

        if iscoroutinefunction(method):

            @wraps(method)
            async def async_call(*args, **kwargs):
                return await call(*args, **kwargs)

            return async_call
        return call

    return decorate


class MiniAppAPI(BaseWeChatAPI["MiniAppClient"]):
    async def _encryptable_request(
        self,
        method: str,
        path: str,
        *,
        result_processor: Callable[[Any], ResultT],
        **options: Any,
    ) -> ResultT:
        return await self.client._encryptable_request(
            method,
            type(self),
            path,
            asynchronous=True,
            result_processor=result_processor,
            **options,
        )

    async def _multipart(
        self,
        path: str,
        uploads: Dict[str, File],
        form: JSON,
        params: JSON,
        *,
        result_processor: Callable[[JSON], ResultT],
    ) -> ResultT:
        with ExitStack() as stack:
            parts: dict[str, Any] = {
                k: stack.enter_context(open_media(v)) for k, v in uploads.items()
            }
            parts.update({k: (None, str(v)) for k, v in form.items()})
            return await self._arequest(
                "POST",
                path,
                params=params,
                files=parts or None,
                result_processor=result_processor,
            )

    async def _xpay(
        self,
        path: str,
        payload: JSON,
        params: JSON,
        *,
        result_processor: Callable[[JSON], ResultT],
        **options: Any,
    ) -> ResultT:
        return await self.client._xpay(
            type(self),
            path,
            payload,
            params,
            asynchronous=True,
            result_processor=result_processor,
            **options,
        )
