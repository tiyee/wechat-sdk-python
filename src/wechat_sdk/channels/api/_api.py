"""Shared transport for WeChat Channels resources."""

from typing import TYPE_CHECKING, Any, Callable

from wechat_sdk.core.responses import ResultT

from ...core import BaseWeChatAPI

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
