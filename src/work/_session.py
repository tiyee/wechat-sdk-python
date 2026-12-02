"""WeCom transport and per-identity credential caching."""

import hashlib
import json
from contextlib import contextmanager
from functools import partial
from threading import RLock
from time import time
from typing import Any, Callable, overload

import httpx
from pydantic import ValidationError

from .._refresh_lock import RefreshLock
from .._transport import (
    ClientSession,
    async_send_with_retries,
    raise_http_error,
    send_with_retries,
)
from ..core import MemoryTokenStore
from ..core.response_decoder import decode_body
from ..core.responses import ResultT
from .api import WorkAPI
from .exceptions import WorkAPIError, WorkNetworkError, WorkSystemError
from .models.media.media import MediaDownload
from .response_decoder import ResponseDecoder
from .result_processor import ResultProcessor

TOKEN_PARAMS = {
    "corp": "access_token",
    "suite": "suite_access_token",
    "provider": "provider_access_token",
    "bot": "access_token",
    "model": "model_access_token",
    "device": "device_access_token",
    "downstream": "access_token",
}


# Some error codes identify exactly which credential WeCom rejected.
TOKEN_ERRORS = {
    "suite": {40082, 42009},
    "model": {710400, 710401},
    "device": {40106, 42021},
}


class WorkSession(ClientSession):
    api_class = WorkAPI
    api_error = WorkAPIError
    network_error = WorkNetworkError
    system_error = WorkSystemError
    system_codes = (-1,)

    def __init__(self, *, token_store=None, **options):
        super().__init__(
            token_store=token_store if token_store is not None else MemoryTokenStore(),
            **options,
        )
        self.response_decoder = ResponseDecoder(self)
        self.result_processor = ResultProcessor(self)
        self._token_lock = RLock()
        self._refresh_locks = {kind: RefreshLock() for kind in TOKEN_PARAMS}

    def _require_role(self, *roles):
        if self.role not in roles:
            raise ValueError(f"This WeCom API requires a {' or '.join(roles)} client")

    def _token_source(self, kind):
        raise ValueError(f"{type(self).__name__} cannot supply a {kind} credential")

    def _lookup_token(self, kind):
        if self.role in ("self-built", "customized") and (
            kind == "corp"
            or (kind == "downstream" and not self.app_id and not self.secret_id)
        ):
            external = self.token_store.get("access_token")
            if external:
                return "access_token", (external, external), None
        identity, fetch = self._token_source(kind)
        digest = hashlib.sha256(json.dumps(identity).encode()).hexdigest()
        key = f"wecom:{kind}:{digest}"
        record = self.token_store.get(key)
        if record:
            cached = json.loads(record)
            if time() < cached["refresh_at"]:
                return key, (record, cached["token"]), None
        return key, None, fetch

    @contextmanager
    def _token_errors(self):
        try:
            yield
        except ValidationError:
            raise self.system_error(
                "Invalid WeCom credential response", client=self
            ) from None

    def _save_token(self, kind, key, result):
        token = getattr(result, TOKEN_PARAMS[kind])
        ttl = result.expires_in
        record = json.dumps(
            {"token": token, "refresh_at": time() + ttl - min(60, ttl / 10)}
        )
        with self._token_lock:
            self.token_store.set(key, record)
        return key, record, token

    def _token_record(self, kind):
        with self._refresh_locks[kind]:
            key, cached, fetch = self._lookup_token(kind)
            if cached is not None:
                return key, *cached
            with self._token_errors():
                return self._save_token(kind, key, fetch())

    async def _atoken_record(self, kind):
        async with self._refresh_locks[kind]:
            key, cached, fetch = self._lookup_token(kind)
            if cached is not None:
                return key, *cached
            with self._token_errors():
                return self._save_token(kind, key, await fetch(asynchronous=True))

    def _discard_token(self, key, rejected):
        with self._token_lock:
            discard = getattr(self.token_store, "discard_if_equal", None)
            if discard is not None:
                discard(key, rejected)
            elif self.token_store.get(key) == rejected:
                self.token_store.set(key, "")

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
        method,
        path,
        *,
        api=None,
        inject_access_token=True,
        credential="default",
        token_param=None,
        unsupported=(),
        allow_retry=True,
        allow_binary=False,
        allow_csv=False,
        response_decoder=None,
        result_processor=None,
        **options,
    ):
        url, kind, params, name = self._prepare_request(
            self._client,
            api,
            path,
            options,
            inject_access_token,
            credential,
            token_param,
            unsupported,
        )
        record = None
        if name is not None:
            key, record, token = self._token_record(kind)
            params = params.set(name, token)
        handle_response = self._response_handler(
            options,
            params,
            method,
            url,
            allow_binary,
            allow_csv,
            response_decoder,
            result_processor,
        )
        try:
            return send_with_retries(
                self, method, url, handle_response, allow_retry=allow_retry, **options
            )
        except WorkAPIError as exc:
            if record and (
                exc.code in (40001, 40014, 42001)
                or exc.code in TOKEN_ERRORS.get(kind, ())
            ):
                self._discard_token(key, record)
            raise

    async def _arequest(
        self,
        method,
        path,
        *,
        api=None,
        inject_access_token=True,
        credential="default",
        token_param=None,
        unsupported=(),
        allow_retry=True,
        allow_binary=False,
        allow_csv=False,
        response_decoder=None,
        result_processor=None,
        **options,
    ):
        url, kind, params, name = self._prepare_request(
            self._async_client,
            api,
            path,
            options,
            inject_access_token,
            credential,
            token_param,
            unsupported,
        )
        record = None
        if name is not None:
            key, record, token = await self._atoken_record(kind)
            params = params.set(name, token)
        handle_response = self._response_handler(
            options,
            params,
            method,
            url,
            allow_binary,
            allow_csv,
            response_decoder,
            result_processor,
        )
        try:
            return await async_send_with_retries(
                self, method, url, handle_response, allow_retry=allow_retry, **options
            )
        except WorkAPIError as exc:
            if record and (
                exc.code in (40001, 40014, 42001)
                or exc.code in TOKEN_ERRORS.get(kind, ())
            ):
                self._discard_token(key, record)
            raise

    def _prepare_request(
        self,
        http,
        api,
        path,
        options,
        inject_access_token,
        credential,
        token_param,
        unsupported,
    ):
        url = (api or self.api_class)._url(path)
        if options.pop("follow_redirects", False):
            raise ValueError("WeChat API requests cannot follow redirects")
        if self.role in unsupported:
            raise ValueError(f"{path} does not support {self.role} applications")
        token_name = None
        raw = credential == "default"
        kind = self.default_credential if raw else credential
        query = options.get("params")
        if not raw:
            # Resource signatures represent omitted optional query fields as None.
            query = {k: v for k, v in (query or {}).items() if v is not None}
            if set(TOKEN_PARAMS.values()).intersection(http.params.keys()):
                raise ValueError(
                    "Configure WeCom credentials on the SDK client, not on the HTTP client"
                )
        params = url.params.merge(query or {})
        if inject_access_token and kind:
            name = token_param or TOKEN_PARAMS[kind]
            supplied = name in params or name in http.params
            if supplied and not raw:
                raise ValueError(f"Configure {name} on the WeCom client")
            # An unconfigured low-level WorkClient.request historically sends no token.
            anonymous = (
                raw
                and self.role == "self-built"
                and not self.app_id
                and not self.token_store.get("access_token")
            )
            if not supplied and not anonymous:
                token_name = name
        return url, kind, params, token_name

    def _response_handler(
        self,
        options,
        params,
        method,
        url,
        allow_binary,
        allow_csv,
        response_decoder,
        result_processor,
    ):
        if params or "params" in options:
            options["params"] = params
        return partial(
            self._handle_result,
            method=method,
            url=url,
            allow_binary=allow_binary,
            allow_csv=allow_csv,
            response_decoder=response_decoder,
            result_processor=result_processor,
        )

    def _parse_response(self, response: httpx.Response, path, **options):
        data = decode_body(self, response, **options)
        if isinstance(data, dict):
            self.result_processor.check_error(path, data, response.status_code)
        if not response.is_success:
            raise_http_error(self, response.status_code)
        if isinstance(data, dict) or (
            isinstance(data, (bytes, MediaDownload))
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
