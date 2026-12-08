# Generated from src/channels/api/_api.py by tools/generate_aio_api.py.
"""Shared transport for WeChat Channels resources."""

from typing import TYPE_CHECKING, Any, Callable

from ...core import BaseWeChatAPI
from ...core.responses import ResultT

if TYPE_CHECKING:
    from ..client import ChannelsClient as ChannelsClient


class ChannelsAPI(BaseWeChatAPI["ChannelsClient"]):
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
