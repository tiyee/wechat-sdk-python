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
    """取得当前有效的票据.

    Args:
        ticket (Ticket): 当前票据。

    Returns:
        str: 当前票据字符串。
    """
    value = ticket() if callable(ticket) else ticket
    if not value:
        raise ValueError("Configure the latest ticket received through the callback")
    return value


class WorkClient(WorkSession):
    """自建应用使用企业 ID 和该应用的 secret 获取企业凭据.

    Attributes:
        role: 账号角色。
        default_credential: 默认使用的凭据类型。
        app_id: 当前企业的企业 ID。
        secret_id: 当前账号的应用密钥。
        mch_id: 商户号。
    """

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
        """配置 WorkClient 的调用凭据和 HTTP 连接.

        Args:
            app_id (Optional[str]): 当前企业的企业 ID。
            secret_id (Optional[str]): 当前账号的应用密钥。
            mch_id (Optional[str]): 商户号。
            timeout (float): HTTP 请求超时配置。
            http_client (Optional[httpx.Client]): 执行请求的 HTTP 客户端。
            async_http_client (Optional[httpx.AsyncClient]): 供异步请求复用的 HTTP 客户端。
            token_store (Optional[TokenStore]): 缓存访问凭据的存储后端。
            max_retries (int): 最大重试次数。
        """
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
        """请求企业访问凭据.

        Args:
            asynchronous: 是否使用异步请求。

        Returns:
            微信返回的凭据响应，异步调用时为对应的可等待对象。
        """
        if asynchronous:
            from .aio_api.cgi_bin import CgiBinAPI
        else:
            from .api.cgi_bin import CgiBinAPI

        return CgiBinAPI(self).get_token()

    def _token_source(self, kind):
        """选择当前身份的凭据来源.

        Args:
            kind: 凭据类型。

        Returns:
            由身份标识和凭据获取函数组成的元组。
        """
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
        """接口英文名：gettoken.

        该接口用于获取当前企业应用的调用凭据，并在有效期内复用。

        Returns:
            str: 当前身份的凭据字符串。
        """
        return self._token_record("corp")[2]

    async def aget_access_token(self) -> str:
        """接口英文名：gettoken.

        该接口用于获取当前企业应用的调用凭据，并在有效期内复用。

        Returns:
            str: 当前身份的凭据字符串。
        """
        return (await self._atoken_record("corp"))[2]

    @renamed_keywords(corpid="corp_id", agentid="agent_id")
    @validate_request
    def for_downstream(
        self, *, corp_id: str, agent_id: int, business_type: int = 0
    ) -> "WorkClient":
        """绑定一个已授权下级企业的共享应用，按需获取并缓存其凭据.

        派生客户端有独立的凭据存储，在上游客户端关闭前使用。

        Args:
            corp_id (str): 企业 ID。
            agent_id (int): 企业应用的 AgentID。
            business_type (int): 业务类型。

        Returns:
            'WorkClient': 绑定下级企业的客户端。
        """
        return _DownstreamClient(self, corp_id, agent_id, business_type)


class _DownstreamClient(WorkClient):
    """复用上游客户端连接并管理下级企业凭据.

    Attributes:
        role: 账号角色。
    """

    def __init__(
        self, upstream: WorkClient, corp_id: str, agent_id: int, business_type: int
    ):
        """配置_DownstreamClient 的调用凭据和 HTTP 连接.

        Args:
            upstream (WorkClient): 持有上游企业凭据的客户端。
            corp_id (str): 企业 ID。
            agent_id (int): 企业应用的 AgentID。
            business_type (int): 业务类型。
        """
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
        """获取供异步请求使用的 HTTP 客户端.

        Returns:
            可复用的 HTTP 客户端。
        """
        self._ensure_open()
        return self._upstream._async_client

    def _fetch_downstream(self, *, asynchronous=False):
        """获取下级企业的访问凭据.

        Args:
            asynchronous: 是否使用异步请求。

        Returns:
            微信返回的凭据响应，异步调用时为对应的可等待对象。
        """
        if asynchronous:
            from .aio_api.corp_group.corp import CorpAPI
        else:
            from .api.corp_group.corp import CorpAPI

        corp_id, agent_id, business_type = self._target
        return CorpAPI(self._upstream).get_token(
            corp_id=corp_id, agent_id=agent_id, business_type=business_type
        )

    def _token_source(self, kind):
        """选择当前身份的凭据来源.

        Args:
            kind: 凭据类型。

        Returns:
            由身份标识和凭据获取函数组成的元组。
        """
        if kind == "corp":
            return self._target, self._fetch_downstream
        return super()._token_source(kind)

    def _token_record(self, kind):
        """读取企业微信凭据，必要时刷新缓存.

        Args:
            kind: 凭据类型。

        Returns:
            缓存键、缓存记录及凭据字符串。
        """
        # All enterprise routes on this client share its bound downstream credential.
        return super()._token_record("corp" if kind == "downstream" else kind)

    async def _atoken_record(self, kind):
        """异步读取凭据，必要时刷新缓存.

        Args:
            kind: 凭据类型。

        Returns:
            缓存键、缓存记录及凭据字符串。
        """
        # All enterprise routes on this client share its bound downstream credential.
        return await super()._atoken_record("corp" if kind == "downstream" else kind)


class WorkCustomizedClient(WorkClient):
    """代开发自建应用使用授权企业 ID 和代开发应用的 permanent_code 作为 secret.

    Attributes:
        role: 账号角色。
    """

    role = "customized"


class WorkThirdPartyClient(WorkSession):
    """第三方应用可调用套件接口，并可绑定一家授权企业调用企业接口.

    Attributes:
        role: 账号角色。
        default_credential: 默认使用的凭据类型。
        suite_id: 第三方应用 ID。
        suite_secret: 第三方应用密钥。
        suite_ticket: 微信推送的应用票据。
        auth_corp_id: 授权企业 ID。
        permanent_code: 授权企业的永久授权码。
        auth_corpid: 授权企业 ID。
    """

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
        """配置 WorkThirdPartyClient 的调用凭据和 HTTP 连接.

        Args:
            suite_id (str): 第三方应用的 SuiteID。
            suite_secret (str): 第三方应用密钥。
            suite_ticket (Ticket): 微信推送的应用票据。
            auth_corp_id (Optional[str]): 授权企业的 ID。
            permanent_code (Optional[str]): 授权企业的永久授权码。
            **options: 传给父类的初始化参数。
        """
        self.suite_id = suite_id
        self.suite_secret = suite_secret
        self.suite_ticket = suite_ticket
        self.auth_corp_id = auth_corp_id
        self.permanent_code = permanent_code
        super().__init__(**options)

    @property
    def auth_corpid(self):
        """读取授权企业 ID.

        Returns:
            授权企业 ID 字符串。
        """
        return self.auth_corp_id

    @auth_corpid.setter
    def auth_corpid(self, value):
        """读取授权企业 ID.

        Args:
            value: 待处理的值。
        """
        self.auth_corp_id = value

    def _suite_credentials(self):
        """构造第三方应用的凭据参数.

        Returns:
            应用凭据请求模型。
        """
        return SuiteTokenRequest(
            suite_id=self._require_credential("suite_id"),
            suite_secret=self._require_credential("suite_secret"),
            suite_ticket=_current_ticket(self.suite_ticket),
        ).to_payload()

    def _corp_authorization(self):
        """构造企业授权参数.

        Returns:
            授权企业凭据请求模型。
        """
        return CorpAuthorizationRequest(
            auth_corp_id=self._require_credential("auth_corp_id"),
            permanent_code=self._require_credential("permanent_code"),
        ).to_payload()

    def _fetch_suite_token(self, *, asynchronous=False):
        """请求第三方应用访问凭据.

        Args:
            asynchronous: 是否使用异步请求。

        Returns:
            微信返回的凭据响应，异步调用时为对应的可等待对象。
        """
        if asynchronous:
            from .aio_api.service import ServiceAPI
        else:
            from .api.service import ServiceAPI

        return ServiceAPI(self).get_suite_token()

    def _fetch_corp_token(self, *, asynchronous=False):
        """请求企业访问凭据.

        Args:
            asynchronous: 是否使用异步请求。

        Returns:
            微信返回的凭据响应，异步调用时为对应的可等待对象。
        """
        if asynchronous:
            from .aio_api.service import ServiceAPI
        else:
            from .api.service import ServiceAPI

        return ServiceAPI(self).get_corp_token()

    def _token_source(self, kind):
        """选择当前身份的凭据来源.

        Args:
            kind: 凭据类型。

        Returns:
            由身份标识和凭据获取函数组成的元组。
        """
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
        """接口英文名：get_corp_token.

        该接口用于获取当前授权企业的调用凭据，并在有效期内复用。

        Returns:
            str: 当前身份的凭据字符串。
        """
        return self._token_record("corp")[2]

    async def aget_access_token(self) -> str:
        """接口英文名：get_corp_token.

        该接口用于获取当前授权企业的调用凭据，并在有效期内复用。

        Returns:
            str: 当前身份的凭据字符串。
        """
        return (await self._atoken_record("corp"))[2]

    def get_suite_access_token(self) -> str:
        """接口英文名：get_suite_token.

        该接口用于获取当前套件或代开发模板的调用凭据，并在有效期内复用。

        Returns:
            str: 当前身份的凭据字符串。
        """
        return self._token_record("suite")[2]

    async def aget_suite_access_token(self) -> str:
        """接口英文名：get_suite_token.

        该接口用于获取当前套件或代开发模板的调用凭据，并在有效期内复用。

        Returns:
            str: 当前身份的凭据字符串。
        """
        return (await self._atoken_record("suite"))[2]


class WorkProviderClient(WorkSession):
    """服务商凭据用于服务商管理、接口许可和收银台等接口.

    Attributes:
        role: 账号角色。
        default_credential: 默认使用的凭据类型。
        corp_id: 企业 ID。
        provider_secret: 服务商密钥。
        pay_key: 支付签名密钥。
        corpid: 企业 ID。
    """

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
        """配置 WorkProviderClient 的调用凭据和 HTTP 连接.

        Args:
            corp_id (str): 企业 ID。
            provider_secret (str): 服务商密钥。
            pay_key (Optional[str]): 支付签名密钥。
            **options: 传给父类的初始化参数。
        """
        self.corp_id = corp_id
        self.provider_secret = provider_secret
        self.pay_key = pay_key
        super().__init__(**options)

    @property
    def corpid(self):
        """读取企业 ID.

        Returns:
            企业 ID 字符串。
        """
        return self.corp_id

    @corpid.setter
    def corpid(self, value):
        """读取企业 ID.

        Args:
            value: 待处理的值。
        """
        self.corp_id = value

    def _fetch_provider_token(self, *, asynchronous=False):
        """获取服务商访问凭据.

        Args:
            asynchronous: 是否使用异步请求。

        Returns:
            微信返回的凭据响应，异步调用时为对应的可等待对象。
        """
        if asynchronous:
            from .aio_api.service import ServiceAPI
        else:
            from .api.service import ServiceAPI

        return ServiceAPI(self).get_provider_token()

    def _token_source(self, kind):
        """选择当前身份的凭据来源.

        Args:
            kind: 凭据类型。

        Returns:
            由身份标识和凭据获取函数组成的元组。
        """
        if kind == "provider":
            return (self.corp_id, self.provider_secret), self._fetch_provider_token
        return super()._token_source(kind)

    def _sign_order(self, fields):
        """为企业支付订单补充签名.

        Args:
            fields: 业务字段及其取值。

        Returns:
            包含订单签名的字段字典。
        """

        def pairs(data):
            """提取业务字段名称和值.

            Args:
                data: 待处理的数据。

            Yields:
                消息字段及其值。
            """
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
        """接口英文名：get_provider_token.

        该接口用于获取当前服务商的调用凭据，并在有效期内复用。

        Returns:
            str: 当前身份的凭据字符串。
        """
        return self._token_record("provider")[2]

    async def aget_provider_access_token(self) -> str:
        """接口英文名：get_provider_token.

        该接口用于获取当前服务商的调用凭据，并在有效期内复用。

        Returns:
            str: 当前身份的凭据字符串。
        """
        return (await self._atoken_record("provider"))[2]


class WorkBotClient(WorkSession):
    """智能机器人使用管理后台配置的机器人 ID 和 Secret.

    Attributes:
        role: 账号角色。
        default_credential: 默认使用的凭据类型。
        bot_id: 机器人 ID。
        secret_id: 当前账号的应用密钥。
    """

    role = "bot"
    default_credential = "bot"

    def __init__(self, *, bot_id: str, secret_id: str, **options):
        """配置 WorkBotClient 的调用凭据和 HTTP 连接.

        Args:
            bot_id (str): 机器人 ID。
            secret_id (str): 当前账号的应用密钥。
            **options: 传给父类的初始化参数。
        """
        self.bot_id = bot_id
        self.secret_id = secret_id
        super().__init__(**options)

    def _bot_signature(self):
        """构造机器人凭据请求的签名参数.

        Returns:
            包含签名的机器人凭据请求。
        """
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
        """获取机器人访问凭据.

        Args:
            asynchronous: 是否使用异步请求。

        Returns:
            微信返回的凭据响应，异步调用时为对应的可等待对象。
        """
        if asynchronous:
            from .aio_api.ai_bot import AiBotAPI
        else:
            from .api.ai_bot import AiBotAPI

        return AiBotAPI(self).get_token()

    def _token_source(self, kind):
        """选择当前身份的凭据来源.

        Args:
            kind: 凭据类型。

        Returns:
            由身份标识和凭据获取函数组成的元组。
        """
        if kind == "bot":
            return (self.bot_id, self.secret_id), self._fetch_bot_token
        return super()._token_source(kind)


class WorkHardwareClient(WorkSession):
    """硬件服务商按型号取证，也可绑定设备 SN 和设备密钥.

    Attributes:
        role: 账号角色。
        default_credential: 默认使用的凭据类型。
        model_id: 设备型号 ID。
        model_secret: 设备型号密钥。
        model_ticket: 设备型号票据。
        device_sn: 设备序列号。
        device_secret: 设备密钥。
    """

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
        """配置 WorkHardwareClient 的调用凭据和 HTTP 连接.

        Args:
            model_id (str): 设备型号 ID。
            model_secret (str): 设备型号密钥。
            model_ticket (Ticket): 设备型号票据。
            device_sn (Optional[str]): 设备序列号。
            device_secret (Optional[str]): 设备密钥。
            **options: 传给父类的初始化参数。
        """
        self.model_id = model_id
        self.model_secret = model_secret
        self.model_ticket = model_ticket
        self.device_sn = device_sn
        self.device_secret = device_secret
        super().__init__(**options)

    def _model_credentials(self):
        """构造设备型号的认证参数.

        Returns:
            设备型号凭据请求模型。
        """
        return ModelTokenRequest(
            model_id=self._require_credential("model_id"),
            model_secret=self._require_credential("model_secret"),
            model_ticket=_current_ticket(self.model_ticket),
        ).to_payload()

    def _device_credentials(self):
        """构造设备的认证参数.

        Returns:
            设备凭据请求模型。
        """
        return DeviceTokenRequest(
            device_sn=self._require_credential("device_sn"),
            device_secret=self._require_credential("device_secret"),
        ).to_payload()

    def _fetch_model_token(self, *, asynchronous=False):
        """获取设备型号访问凭据.

        Args:
            asynchronous: 是否使用异步请求。

        Returns:
            微信返回的凭据响应，异步调用时为对应的可等待对象。
        """
        if asynchronous:
            from .aio_api.open_hw import OpenHwAPI
        else:
            from .api.open_hw import OpenHwAPI

        return OpenHwAPI(self).get_model_token()

    def _fetch_device_token(self, *, asynchronous=False):
        """获取设备访问凭据.

        Args:
            asynchronous: 是否使用异步请求。

        Returns:
            微信返回的凭据响应，异步调用时为对应的可等待对象。
        """
        if asynchronous:
            from .aio_api.open_hw import OpenHwAPI
        else:
            from .api.open_hw import OpenHwAPI

        return OpenHwAPI(self).get_device_token()

    def _token_source(self, kind):
        """选择当前身份的凭据来源.

        Args:
            kind: 凭据类型。

        Returns:
            由身份标识和凭据获取函数组成的元组。
        """
        identity = (self.model_id, self.model_secret)
        if kind == "model":
            return identity, self._fetch_model_token
        if kind == "device":
            return (
                *identity,
                *self._device_credentials().values(),
            ), self._fetch_device_token
        return super()._token_source(kind)
