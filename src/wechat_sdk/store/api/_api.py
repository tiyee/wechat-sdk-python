"""Request encodings shared by WeChat Store resources."""

from contextlib import nullcontext
from typing import TYPE_CHECKING, Any, Callable, Optional, Tuple, Union

from wechat_sdk.core.api import trusted_download_url
from wechat_sdk.core.responses import (
    AccountResponse,
    ResponseT,
    ResultT,
    response_parser,
    with_status_response,
)

from ...core import BaseWeChatAPI
from ...core.request import JSON, BinaryStream, File, open_media
from ..exceptions import StoreSystemError

if TYPE_CHECKING:
    from ..client import StoreClient as StoreClient

Upload = Union[bytes, File, Tuple[str, Union[bytes, BinaryStream], str]]


class StoreAPI(BaseWeChatAPI["StoreClient"]):
    BASE_URL = "https://api.weixin.qq.com/"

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

    def _upload(
        self,
        path: str,
        field: str,
        upload: Upload,
        *,
        params: Optional[JSON] = None,
        data: Optional[JSON] = None,
        result_processor: Callable[[JSON], ResultT],
    ) -> ResultT:
        source = (
            nullcontext(upload)
            if isinstance(upload, (tuple, bytes))
            else open_media(upload)
        )
        with source as stream:
            return self._request(
                "POST",
                path,
                params=params,
                files={field: stream},
                data=data,
                result_processor=result_processor,
            )

    def _download_response_parser(
        self,
        model: type[ResponseT],
        host: str,
        *url_path: str,
        subdomains: bool = False,
    ) -> Callable[[JSON], AccountResponse[ResponseT]]:
        parse = response_parser(model)

        def process(data: JSON) -> ResponseT:
            value: object = data
            for key in url_path:
                value = value.get(key) if isinstance(value, dict) else None
            self._check_download_url(value, host, subdomains=subdomains)
            return parse(data)

        return with_status_response(process)

    def _check_download_url(
        self, value: object, host: str, *, subdomains: bool = False
    ) -> None:
        if trusted_download_url(value, (host,), (host,) if subdomains else ()):
            return
        raise StoreSystemError(
            "Unexpected WeChat Store download URL", client=self.client
        )
