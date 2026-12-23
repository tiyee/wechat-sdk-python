"""Clients for enterprise applications, third-party suites and service providers."""

import base64
import hashlib
import hmac
import secrets
from time import time
from typing import Callable, Literal, Optional, Union

import httpx

from .._transport import _run_sync_io
from ..core import TokenStore
from ..core.models import BinaryFlag
from ..core.request import renamed_keywords, validate_request
from . import callback as _callback
from ._session import WorkSession
from .callback.tickets import read_ticket
from .exceptions import CallbackConfigError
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

    def callback(
        self, *, token: str, encoding_aes_key: str, verify_id: Optional[str] = None
    ) -> "_callback.Callback":
        """为自建或代开发应用创建独立的回调组件.

        Args:
            token: 接收消息页面配置的 Token。
            encoding_aes_key: 接收消息页面配置的加密密钥。
            verify_id: 验证 URL 所需的企业标识，默认同企业 ID。

        Returns:
            _callback.Callback: 绑定当前企业的数据回调组件。

        Raises:
            CallbackConfigError: 未绑定企业、身份不受支持或配置无效。
        """
        if isinstance(self, _DownstreamClient) or not self.app_id:
            raise CallbackConfigError(
                "An explicit enterprise callback identity is required"
            )
        return _callback.Callback.for_corp(
            corp_id=self.app_id,
            token=token,
            encoding_aes_key=encoding_aes_key,
            role="customized" if self.role == "customized" else "self-built",
            verify_id=verify_id,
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
        self, *, corp_id: str, agent_id: int, business_type: BinaryFlag = 0
    ) -> "WorkClient":
        """绑定一个已授权下级企业的共享应用，按需获取并缓存其凭据.

        派生客户端有独立的凭据存储，在上游客户端关闭前使用。

        Args:
            corp_id (str): 企业 ID。
            agent_id (int): 企业应用的 AgentID。
            business_type (BinaryFlag): 0 表示企业或局校互联，1 表示上下游。

        Returns:
            WorkClient: 'WorkClient': 绑定下级企业的客户端。
        """
        self._ensure_open()
        return _DownstreamClient(self, corp_id, agent_id, business_type)


class _DownstreamClient(WorkClient):
    """复用上游客户端连接并管理下级企业凭据.

    Attributes:
        role: 账号角色。
    """

    def __init__(
        self,
        upstream: WorkClient,
        corp_id: str,
        agent_id: int,
        business_type: BinaryFlag,
    ):
        """配置_DownstreamClient 的调用凭据和 HTTP 连接.

        Args:
            upstream (WorkClient): 持有上游企业凭据的客户端。
            corp_id (str): 企业 ID。
            agent_id (int): 企业应用的 AgentID。
            business_type (BinaryFlag): 0 表示企业或局校互联，1 表示上下游。
        """
        super().__init__(
            app_id=corp_id,
            http_client=upstream._client,
            max_retries=upstream.max_retries,
        )
        self.role = upstream.role
        self._target = (corp_id, agent_id, business_type)
        self._upstream = upstream

    def _ensure_open(self) -> None:
        """在使用缓存或借用连接之前检查上下游客户端的生命周期."""
        super()._ensure_open()
        self._upstream._ensure_open()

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
        suite_ticket: 票据字符串或读取函数，与 ticket_store 二选一。
        ticket_store: 接收推送并为取证提供最新票据的存储。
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
        suite_ticket: Optional[Ticket] = None,
        ticket_store: Optional[_callback.TicketStore] = None,
        auth_corp_id: Optional[str] = None,
        permanent_code: Optional[str] = None,
        **options,
    ):
        """配置 WorkThirdPartyClient 的调用凭据和 HTTP 连接.

        Args:
            suite_id (str): 第三方应用的 SuiteID。
            suite_secret (str): 第三方应用密钥。
            suite_ticket: 票据字符串或读取函数，与 ticket_store 二选一。
            ticket_store: 接收推送并为取证提供最新票据的存储。
            auth_corp_id (Optional[str]): 授权企业的 ID。
            permanent_code (Optional[str]): 授权企业的永久授权码。
            **options: 传给父类的初始化参数。
        """
        self.suite_id = suite_id
        self.suite_secret = suite_secret
        if (suite_ticket is None) == (ticket_store is None):
            raise CallbackConfigError("Provide either suite_ticket or ticket_store")
        self.suite_ticket = suite_ticket
        self.ticket_store = ticket_store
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

    def callback(
        self,
        *,
        token: str,
        encoding_aes_key: str,
        verify_id: Optional[str] = None,
        personal: bool = False,
    ) -> "_callback.Callback":
        """为已绑定的授权企业创建数据回调组件.

        Args:
            token: 应用回调 Token。
            encoding_aes_key: 应用回调密钥。
            verify_id: 验证地址时使用的服务商企业 ID，默认同授权企业 ID。
            personal: 个人主体的第三方应用设为 True，不与 verify_id 共用。

        Returns:
            _callback.Callback: 按授权企业 ID 验证推送的组件。

        Raises:
            CallbackConfigError: 缺少授权企业 ID 或回调配置错误。
        """
        if not self.auth_corp_id:
            raise CallbackConfigError("Data callbacks require auth_corp_id")
        return _callback.Callback.for_corp(
            corp_id=self.auth_corp_id,
            token=token,
            encoding_aes_key=encoding_aes_key,
            role="third-party",
            verify_id=verify_id,
            personal=personal,
        )

    def suite_callback(
        self,
        *,
        token: str,
        encoding_aes_key: str,
        role: Literal["third-party", "customized"] = "third-party",
        verify_id: Optional[str] = None,
        personal: bool = False,
    ) -> "_callback.Callback":
        """创建套件指令回调并复用票据存储.

        Args:
            token: 套件或模板回调 Token。
            encoding_aes_key: 回调密钥。
            role: 代开发模板传 customized，默认第三方。
            verify_id: 验证地址时的接收方标识。
            personal: 个人主体的第三方应用设为 True，不与 verify_id 共用。

        Returns:
            _callback.Callback: 套件或模板指令回调组件。自动写入票据时需配置 ticket_store。

        Raises:
            CallbackConfigError: 回调身份或密钥配置无效。
        """
        return _callback.Callback.for_suite(
            suite_id=self.suite_id,
            token=token,
            encoding_aes_key=encoding_aes_key,
            role=role,
            verify_id=verify_id,
            personal=personal,
            ticket_store=self.ticket_store,
        )

    async def _asuite_credentials(self):
        """在线程中读取套件票据，避免阻塞事件循环.

        Returns:
            获取套件令牌的请求参数。

        Raises:
            TicketError: 票据存储不可用或没有有效的套件票据。
        """
        return await _run_sync_io(self._suite_credentials)

    def _suite_credentials(self):
        """按协议组装套件取证参数.

        Returns:
            含最新票据的套件身份参数。

        Raises:
            TicketError: 票据存储不可用或没有有效的套件票据。
        """
        suite_id = self._require_credential("suite_id")
        suite_secret = self._require_credential("suite_secret")
        if self.suite_ticket is not None:
            ticket = _current_ticket(self.suite_ticket)
        elif self.ticket_store is not None:
            ticket = read_ticket(self.ticket_store, "suite_ticket", suite_id)
        else:
            raise CallbackConfigError("Missing ticket source")
        return SuiteTokenRequest(
            suite_id=suite_id,
            suite_secret=suite_secret,
            suite_ticket=ticket,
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
        model_ticket: 票据字符串或读取函数，与 ticket_store 二选一。
        ticket_store: 接收推送并为取证提供最新票据的存储。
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
        model_ticket: Optional[Ticket] = None,
        ticket_store: Optional[_callback.TicketStore] = None,
        device_sn: Optional[str] = None,
        device_secret: Optional[str] = None,
        **options,
    ):
        """配置 WorkHardwareClient 的调用凭据和 HTTP 连接.

        Args:
            model_id (str): 设备型号 ID。
            model_secret (str): 设备型号密钥。
            model_ticket: 票据字符串或读取函数，与 ticket_store 二选一。
            ticket_store: 接收推送并为取证提供最新票据的存储。
            device_sn (Optional[str]): 设备序列号。
            device_secret (Optional[str]): 设备密钥。
            **options: 传给父类的初始化参数。
        """
        self.model_id = model_id
        self.model_secret = model_secret
        if (model_ticket is None) == (ticket_store is None):
            raise CallbackConfigError("Provide either model_ticket or ticket_store")
        self.model_ticket = model_ticket
        self.ticket_store = ticket_store
        self.device_sn = device_sn
        self.device_secret = device_secret
        super().__init__(**options)

    def callback(
        self, *, token: str, encoding_aes_key: str, model_ack: bytes = b""
    ) -> "_callback.Callback":
        """创建型号票据回调并复用票据存储.

        Args:
            token: 型号回调 Token。
            encoding_aes_key: 型号回调加密密钥。
            model_ack: 写入成功时的 HTTP 响应正文。

        Returns:
            _callback.Callback: 型号回调组件。自动写入票据时需配置 ticket_store。

        Raises:
            CallbackConfigError: 回调身份或密钥配置无效。
        """
        return _callback.Callback.for_model(
            model_id=self.model_id,
            token=token,
            encoding_aes_key=encoding_aes_key,
            model_ack=model_ack,
            ticket_store=self.ticket_store,
        )

    async def _amodel_credentials(self):
        """在线程中读取型号票据，避免阻塞事件循环.

        Returns:
            获取型号令牌的请求参数。

        Raises:
            TicketError: 票据存储不可用或没有有效的型号票据。
        """
        return await _run_sync_io(self._model_credentials)

    def _model_credentials(self):
        """组装智能硬件型号凭据.

        Returns:
            含型号标识、密钥和最新票据的协议参数。

        Raises:
            TicketError: 票据存储不可用或没有有效的型号票据。
        """
        model_id = self._require_credential("model_id")
        model_secret = self._require_credential("model_secret")
        if self.model_ticket is not None:
            ticket = _current_ticket(self.model_ticket)
        elif self.ticket_store is not None:
            ticket = read_ticket(self.ticket_store, "model_ticket", model_id)
        else:
            raise CallbackConfigError("Missing ticket source")
        return ModelTokenRequest(
            model_id=model_id,
            model_secret=model_secret,
            model_ticket=ticket,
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
