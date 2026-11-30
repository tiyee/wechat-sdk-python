"""Client for the WeChat open platform."""

from functools import partial
from typing import Any, Callable, Optional, overload

import httpx

from wechat_sdk.core.responses import ResultT

from .._transport import ClientSession, raise_http_error, send_with_retries
from ..core import BaseWeChatAPI, TokenStore
from ..core.response_decoder import decode_body
from ..core.session import add_access_token
from .exceptions import (
    OpenPlatformAPIError,
    OpenPlatformNetworkError,
    OpenPlatformSystemError,
)
from .response_decoder import ResponseDecoder
from .result_processor import ResultProcessor


class OpenPlatformClient(ClientSession):
    """Transport for official account, mini program and open platform APIs."""

    api_class = BaseWeChatAPI
    system_codes = (-1,)
    api_error = OpenPlatformAPIError
    network_error = OpenPlatformNetworkError
    system_error = OpenPlatformSystemError

    def __init__(
        self,
        *,
        app_id: Optional[str] = None,
        secret_id: Optional[str] = None,
        mch_id: Optional[str] = None,
        timeout: float = 10.0,
        http_client: Optional[httpx.Client] = None,
        token_store: Optional[TokenStore] = None,
        max_retries: int = 0,
    ) -> None:
        self.app_id = app_id
        self.secret_id = secret_id
        self.mch_id = mch_id
        super().__init__(
            timeout=timeout,
            http_client=http_client,
            token_store=token_store,
            max_retries=max_retries,
        )
        self.response_decoder = ResponseDecoder(self)
        self.result_processor = ResultProcessor(self)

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

    def request(
        self,
        method: str,
        path: str,
        *,
        api=None,
        inject_access_token=True,
        allow_retry=True,
        allow_binary=False,
        allow_csv=False,
        response_decoder=None,
        result_processor=None,
        **options,
    ):
        url = (api or self.api_class)._url(path)
        if options.pop("follow_redirects", False):
            raise ValueError("WeChat API requests cannot follow redirects")
        if inject_access_token:
            add_access_token(self, url, options)
        handle_response = partial(
            self._handle_result,
            method=method,
            url=url,
            result_processor=result_processor,
            allow_binary=allow_binary,
            allow_csv=allow_csv,
            response_decoder=response_decoder,
        )
        return send_with_retries(
            self, method, url, handle_response, allow_retry=allow_retry, **options
        )

    def _parse_response(self, response, path, **options):
        data = decode_body(self, response, **options)
        if isinstance(data, dict):
            self.result_processor.check_error(path, data, response.status_code)
        if not response.is_success:
            raise_http_error(self, response.status_code)
        if isinstance(data, dict) or (
            isinstance(data, bytes)
            and (
                options.get("allow_binary")
                or options.get("allow_csv")
                or options.get("response_decoder") is not None
            )
        ):
            return data
        raise self.system_error(
            "WeChat response must be a JSON object", status_code=response.status_code
        )
