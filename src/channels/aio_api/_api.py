# Generated from src/channels/api/_api.py by tools/generate_aio_api.py.
"""Shared transport for WeChat Channels resources."""

from typing import TYPE_CHECKING, Any, Callable

from ...core import BaseWeChatAPI
from ...core.responses import ResultT

if TYPE_CHECKING:
    from ..client import ChannelsClient as ChannelsClient


class ChannelsAPI(BaseWeChatAPI["ChannelsClient"]):
    """视频号接口共用的请求和响应处理逻辑."""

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
