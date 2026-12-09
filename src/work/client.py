"""Clients for enterprise applications, third-party suites and service providers."""

import base64
import hashlib
import hmac
import secrets
from time import time
from typing import Callable, Optional, Union

import httpx

from ..core import TokenStore
from ..core.request import renamed_keywords, validate_request
from ._session import WorkSession
from .models.credentials import (
    BotTokenRequest,
    CorpAuthorizationRequest,
    DeviceTokenRequest,
    ModelTokenRequest,
    SuiteTokenRequest,
)

Ticket = Union[str, Callable[[], str]]


def _current_ticket(ticket: Ticket) -> str:
    value = ticket() if callable(ticket) else ticket
    if not value:
        raise ValueError("Configure the latest ticket received through the callback")
    return value


class WorkClient(WorkSession):
    """自建应用使用企业 ID 和该应用的 secret 获取企业凭据。"""

    role = "self-built"
    default_credential = "corp"

    def __init__(
        self,
        *,
        app_id: Optional[str] = None,
        secret_id: Optional[str] = None,
        mch_id: Optional[str] = None,
        timeout: float = 10.0,
        http_client: Optional[httpx.Client] = None,
        async_http_client: Optional[httpx.AsyncClient] = None,
        token_store: Optional[TokenStore] = None,
        max_retries: int = 0,
    ) -> None:
        self.app_id = app_id
        self.secret_id = secret_id
        self.mch_id = mch_id
        super().__init__(
            timeout=timeout,
            http_client=http_client,
            async_http_client=async_http_client,
            token_store=token_store,
            max_retries=max_retries,
        )

    def _fetch_corp_token(self, *, asynchronous=False):
        if asynchronous:
            from .aio_api.cgi_bin import CgiBinAPI
        else:
            from .api.cgi_bin import CgiBinAPI

        return CgiBinAPI(self).get_token()

    def _token_source(self, kind):
        if kind == "corp":
            return (
                self._require_credential("app_id"),
                self._require_credential("secret_id"),
            ), self._fetch_corp_token
        if kind == "downstream":
            raise ValueError(
                "Bind the downstream application with for_downstream(corp_id=..., agent_id=...)"
            )
        return super()._token_source(kind)

    def get_access_token(self) -> str:
        """接口英文名：gettoken

        该接口用于获取当前企业应用的调用凭据，并在有效期内复用。

        :returns: 当前身份的凭据字符串。
        :rtype: str
        """
        return self._token_record("corp")[2]

    async def aget_access_token(self) -> str:
        """接口英文名：gettoken

        该接口用于获取当前企业应用的调用凭据，并在有效期内复用。

        :returns: 当前身份的凭据字符串。
        :rtype: str
        """
        return (await self._atoken_record("corp"))[2]

    @renamed_keywords(corpid="corp_id", agentid="agent_id")
    @validate_request
    def for_downstream(
        self, *, corp_id: str, agent_id: int, business_type: int = 0
    ) -> "WorkClient":
        """绑定一个已授权下级企业的共享应用，按需获取并缓存其凭据。

        派生客户端有独立的凭据存储，在上游客户端关闭前使用。
        """
        return _DownstreamClient(self, corp_id, agent_id, business_type)


class _DownstreamClient(WorkClient):
    def __init__(
        self, upstream: WorkClient, corp_id: str, agent_id: int, business_type: int
    ):
        super().__init__(
            app_id=corp_id,
            http_client=upstream._client,
            max_retries=upstream.max_retries,
        )
        self.role = upstream.role
        self._target = (corp_id, agent_id, business_type)
        self._upstream = upstream

    @property
    def _async_client(self):
        self._ensure_open()
        return self._upstream._async_client

    def _fetch_downstream(self, *, asynchronous=False):
        if asynchronous:
            from .aio_api.corp_group.corp import CorpAPI
        else:
            from .api.corp_group.corp import CorpAPI

        corp_id, agent_id, business_type = self._target
        return CorpAPI(self._upstream).get_token(
            corp_id=corp_id, agent_id=agent_id, business_type=business_type
        )

    def _token_source(self, kind):
        if kind == "corp":
            return self._target, self._fetch_downstream
        return super()._token_source(kind)

    def _token_record(self, kind):
        # All enterprise routes on this client share its bound downstream credential.
        return super()._token_record("corp" if kind == "downstream" else kind)

    async def _atoken_record(self, kind):
        # All enterprise routes on this client share its bound downstream credential.
        return await super()._atoken_record("corp" if kind == "downstream" else kind)


class WorkCustomizedClient(WorkClient):
    """代开发自建应用使用授权企业 ID 和代开发应用的 permanent_code 作为 secret。"""

    role = "customized"


class WorkThirdPartyClient(WorkSession):
    """第三方应用可调用套件接口，并可绑定一家授权企业调用企业接口。"""

    role = "third-party"
    default_credential = "suite"

    @renamed_keywords(auth_corpid="auth_corp_id")
    def __init__(
        self,
        *,
        suite_id: str,
        suite_secret: str,
        suite_ticket: Ticket,
        auth_corp_id: Optional[str] = None,
        permanent_code: Optional[str] = None,
        **options,
    ):
        self.suite_id = suite_id
        self.suite_secret = suite_secret
        self.suite_ticket = suite_ticket
        self.auth_corp_id = auth_corp_id
        self.permanent_code = permanent_code
        super().__init__(**options)

    @property
    def auth_corpid(self):
        return self.auth_corp_id

    @auth_corpid.setter
    def auth_corpid(self, value):
        self.auth_corp_id = value

    def _suite_credentials(self):
        return SuiteTokenRequest(
            suite_id=self._require_credential("suite_id"),
            suite_secret=self._require_credential("suite_secret"),
            suite_ticket=_current_ticket(self.suite_ticket),
        ).to_payload()

    def _corp_authorization(self):
        return CorpAuthorizationRequest(
            auth_corp_id=self._require_credential("auth_corp_id"),
            permanent_code=self._require_credential("permanent_code"),
        ).to_payload()

    def _fetch_suite_token(self, *, asynchronous=False):
        if asynchronous:
            from .aio_api.service import ServiceAPI
        else:
            from .api.service import ServiceAPI

        return ServiceAPI(self).get_suite_token()

    def _fetch_corp_token(self, *, asynchronous=False):
        if asynchronous:
            from .aio_api.service import ServiceAPI
        else:
            from .api.service import ServiceAPI

        return ServiceAPI(self).get_corp_token()

    def _token_source(self, kind):
        suite = (self.suite_id, self.suite_secret)
        if kind == "suite":
            return suite, self._fetch_suite_token
        if kind == "corp":
            return (
                *suite,
                *self._corp_authorization().values(),
            ), self._fetch_corp_token
        return super()._token_source(kind)

    def get_access_token(self) -> str:
        """接口英文名：get_corp_token

        该接口用于获取当前授权企业的调用凭据，并在有效期内复用。

        :returns: 当前身份的凭据字符串。
        :rtype: str
        """
        return self._token_record("corp")[2]

    async def aget_access_token(self) -> str:
        """接口英文名：get_corp_token

        该接口用于获取当前授权企业的调用凭据，并在有效期内复用。

        :returns: 当前身份的凭据字符串。
        :rtype: str
        """
        return (await self._atoken_record("corp"))[2]

    def get_suite_access_token(self) -> str:
        """接口英文名：get_suite_token

        该接口用于获取当前套件或代开发模板的调用凭据，并在有效期内复用。

        :returns: 当前身份的凭据字符串。
        :rtype: str
        """
        return self._token_record("suite")[2]

    async def aget_suite_access_token(self) -> str:
        """接口英文名：get_suite_token

        该接口用于获取当前套件或代开发模板的调用凭据，并在有效期内复用。

        :returns: 当前身份的凭据字符串。
        :rtype: str
        """
        return (await self._atoken_record("suite"))[2]


class WorkProviderClient(WorkSession):
    """服务商凭据用于服务商管理、接口许可和收银台等接口。"""

    role = "provider"
    default_credential = "provider"

    @renamed_keywords(corpid="corp_id")
    def __init__(
        self,
        *,
        corp_id: str,
        provider_secret: str,
        pay_key: Optional[str] = None,
        **options,
    ):
        self.corp_id = corp_id
        self.provider_secret = provider_secret
        self.pay_key = pay_key
        super().__init__(**options)

    @property
    def corpid(self):
        return self.corp_id

    @corpid.setter
    def corpid(self, value):
        self.corp_id = value

    def _fetch_provider_token(self, *, asynchronous=False):
        if asynchronous:
            from .aio_api.service import ServiceAPI
        else:
            from .api.service import ServiceAPI

        return ServiceAPI(self).get_provider_token()

    def _token_source(self, kind):
        if kind == "provider":
            return (self.corp_id, self.provider_secret), self._fetch_provider_token
        return super()._token_source(kind)

    def _sign_order(self, fields):
        def pairs(data):
            for key, value in data.items():
                if isinstance(value, dict):
                    yield from pairs(value)
                elif isinstance(value, list):
                    for item in value:
                        yield from pairs({key: item})
                elif value is not None and value != "":
                    if isinstance(value, bool):
                        value = str(value).lower()
                    yield f"{key}={value}"

        if "sig" in fields:
            raise ValueError("The provider client computes the order signature")
        data = dict(fields)
        data.setdefault("ts", int(time()))
        data.setdefault("nonce_str", secrets.token_hex(16))
        canonical = "&".join(sorted(pairs(data))).encode()
        key = self._require_credential("pay_key").encode()
        data["sig"] = base64.b64encode(hmac.digest(key, canonical, "sha256")).decode()
        return data

    def get_provider_access_token(self) -> str:
        """接口英文名：get_provider_token

        该接口用于获取当前服务商的调用凭据，并在有效期内复用。

        :returns: 当前身份的凭据字符串。
        :rtype: str
        """
        return self._token_record("provider")[2]

    async def aget_provider_access_token(self) -> str:
        """接口英文名：get_provider_token

        该接口用于获取当前服务商的调用凭据，并在有效期内复用。

        :returns: 当前身份的凭据字符串。
        :rtype: str
        """
        return (await self._atoken_record("provider"))[2]


class WorkBotClient(WorkSession):
    """智能机器人使用管理后台配置的机器人 ID 和 Secret。"""

    role = "bot"
    default_credential = "bot"

    def __init__(self, *, bot_id: str, secret_id: str, **options):
        self.bot_id = bot_id
        self.secret_id = secret_id
        super().__init__(**options)

    def _bot_signature(self):
        timestamp = int(time())
        nonce = secrets.token_hex(16)
        secret = self._require_credential("secret_id")
        bot_id = self._require_credential("bot_id")
        signature = hashlib.sha256(
            f"{secret}{bot_id}{timestamp}{nonce}".encode()
        ).hexdigest()
        return BotTokenRequest(
            bot_id=bot_id, time=timestamp, nonce=nonce, signature=signature
        ).to_payload()

    def _fetch_bot_token(self, *, asynchronous=False):
        if asynchronous:
            from .aio_api.ai_bot import AiBotAPI
        else:
            from .api.ai_bot import AiBotAPI

        return AiBotAPI(self).get_token()

    def _token_source(self, kind):
        if kind == "bot":
            return (self.bot_id, self.secret_id), self._fetch_bot_token
        return super()._token_source(kind)


class WorkHardwareClient(WorkSession):
    """硬件服务商按型号取证，也可绑定设备 SN 和设备密钥。"""

    role = "hardware"
    default_credential = "model"

    def __init__(
        self,
        *,
        model_id: str,
        model_secret: str,
        model_ticket: Ticket,
        device_sn: Optional[str] = None,
        device_secret: Optional[str] = None,
        **options,
    ):
        self.model_id = model_id
        self.model_secret = model_secret
        self.model_ticket = model_ticket
        self.device_sn = device_sn
        self.device_secret = device_secret
        super().__init__(**options)

    def _model_credentials(self):
        return ModelTokenRequest(
            model_id=self._require_credential("model_id"),
            model_secret=self._require_credential("model_secret"),
            model_ticket=_current_ticket(self.model_ticket),
        ).to_payload()

    def _device_credentials(self):
        return DeviceTokenRequest(
            device_sn=self._require_credential("device_sn"),
            device_secret=self._require_credential("device_secret"),
        ).to_payload()

    def _fetch_model_token(self, *, asynchronous=False):
        if asynchronous:
            from .aio_api.open_hw import OpenHwAPI
        else:
            from .api.open_hw import OpenHwAPI

        return OpenHwAPI(self).get_model_token()

    def _fetch_device_token(self, *, asynchronous=False):
        if asynchronous:
            from .aio_api.open_hw import OpenHwAPI
        else:
            from .api.open_hw import OpenHwAPI

        return OpenHwAPI(self).get_device_token()

    def _token_source(self, kind):
        identity = (self.model_id, self.model_secret)
        if kind == "model":
            return identity, self._fetch_model_token
        if kind == "device":
            return (
                *identity,
                *self._device_credentials().values(),
            ), self._fetch_device_token
        return super()._token_source(kind)
