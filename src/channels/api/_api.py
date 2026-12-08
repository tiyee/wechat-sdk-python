"""Shared transport for WeChat Channels resources."""

from typing import TYPE_CHECKING, Any, Callable

from ...core import BaseWeChatAPI
from ...core.responses import ResultT

if TYPE_CHECKING:
    from ..client import ChannelsClient as ChannelsClient


class ChannelsAPI(BaseWeChatAPI["ChannelsClient"]):
    def _encryptable_request(
        self,
        method: str,
        path: str,
        *,
        result_processor: Callable[[Any], ResultT],
        **options: Any,
    ) -> ResultT:
        return self.client._encryptable_request(
            method, type(self), path, result_processor=result_processor, **options
        )
