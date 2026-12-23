# Generated from src/miniapp/base_api.py by tools/generate_aio_api.py.
"""Wire encodings shared by Mini Program API groups."""

from contextlib import ExitStack
from functools import wraps
from inspect import iscoroutinefunction, signature
from typing import TYPE_CHECKING, Any, Callable, Dict

from ...core import BaseWeChatAPI
from ...core.request import JSON, File, open_media
from ...core.responses import ResultT

if TYPE_CHECKING:
    from ..client import MiniAppClient as MiniAppClient


def _legacy_positionals(last: str):
    """按原顺序接收旧的位置参数，允许新调用用关键字跳过可选参数.

    Args:
        last (str): 最近一次请求的结果。

    Returns:
        兼容原位置参数的装饰器。
    """

    def decorate(method):
        """包装方法以兼容旧版调用参数.

        Args:
            method: 需要兼容旧参数的方法。

        Returns:
            兼容旧调用方式的方法。
        """
        params = signature(method).parameters
        names = tuple(params)
        stop = names.index(last) + 1
        start = next(
            i for i, p in enumerate(params.values()) if p.kind == p.KEYWORD_ONLY
        )

        @wraps(method)
        def call(*args, **kwargs):
            """转换兼容参数并调用原方法.

            Args:
                *args: 传递给目标函数的位置参数。
                **kwargs: 传递给目标函数的关键字参数。

            Returns:
                原方法的返回值。
            """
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
                """转换兼容参数并异步调用原方法.

                Args:
                    *args: 传递给目标函数的位置参数。
                    **kwargs: 传递给目标函数的关键字参数。

                Returns:
                    原方法的返回值。
                """
                return await call(*args, **kwargs)

            return async_call
        return call

    return decorate


class MiniAppAPI(BaseWeChatAPI["MiniAppClient"]):
    """小程序接口共用的请求和响应处理逻辑."""

    async def _encryptable_request(
        self,
        method: str,
        path: str,
        *,
        result_processor: Callable[[Any], ResultT],
        **options: Any,
    ) -> ResultT:
        """根据加密配置发送接口请求.

        Args:
            method (str): HTTP 请求方法。
            path (str): 接口相对路径。
            result_processor (Callable[[Any], ResultT]): 协议校验成功后调用的结果处理器。
            **options (Any): 本次请求的查询参数、正文、请求头等选项。

        Returns:
            ResultT: 处理器转换后的业务结果。
        """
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
        """发送包含文件的表单请求.

        Args:
            path (str): 接口相对路径。
            uploads (Dict[str, File]): 上传文件集合。
            form (JSON): 表单字段。
            params (JSON): URL 查询参数。
            result_processor (Callable[[JSON], ResultT]): 协议校验成功后调用的结果处理器。

        Returns:
            ResultT: 处理器转换后的业务结果。
        """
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
        """发送小程序虚拟支付请求.

        Args:
            path (str): 接口相对路径。
            payload (JSON): 待发送的业务数据。
            params (JSON): URL 查询参数。
            result_processor (Callable[[JSON], ResultT]): 协议校验成功后调用的结果处理器。
            **options (Any): 传递给下层调用的选项。

        Returns:
            ResultT: 处理器转换后的业务结果。
        """
        return await self.client._xpay(
            type(self),
            path,
            payload,
            params,
            asynchronous=True,
            result_processor=result_processor,
            **options,
        )
