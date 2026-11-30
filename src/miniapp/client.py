"""同步微信小程序客户端。"""

import hashlib
import hmac
from functools import partial
from threading import Lock
from typing import Any, Callable, Mapping, Optional, overload

import httpx

from wechat_sdk.core.responses import ResultT

from .._transport import ClientSession, raise_http_error, send_with_retries
from ..core import MemoryTokenStore, TokenStore
from ..core.crypto import APIEncryption, EncryptionConfig, _APIEncryptionMixin
from ..core.request import JSON, RequestParser, parse_body
from ..core.response_decoder import decode_body
from ..core.session import _cached_access_token, add_access_token
from .api.ad import AdAPI
from .api.b2b import B2bAPI
from .api.charge import ChargeAPI
from .api.cityservice import CityserviceAPI
from .api.cloudbase import CloudbaseAPI
from .api.data_analysis import DataAnalysisAPI
from .api.drama_others_api import DramaOthersApiAPI
from .api.express import ExpressAPI
from .api.face import FaceAPI
from .api.hardware_device import HardwareDeviceAPI
from .api.img_ocr import ImgOcrAPI
from .api.immediate_delivery import ImmediateDeliveryAPI
from .api.kf_mgnt import KfMgntAPI
from .api.kf_work import KfWorkAPI
from .api.laboruse import LaboruseAPI
from .api.livebroadcast import LivebroadcastAPI
from .api.minidrama import MinidramaAPI
from .api.mp_access_token import MpAccessTokenAPI
from .api.mp_message_management import MpMessageManagementAPI
from .api.nearby_poi import NearbyPoiAPI
from .api.novel import NovelAPI
from .api.open_api_mgnt import OpenApiMgntAPI
from .api.operation import OperationAPI
from .api.order_shipping import OrderShippingAPI
from .api.plugin_management import PluginManagementAPI
from .api.qrcode_link import QrcodeLinkAPI
from .api.red_packet_cover import RedPacketCoverAPI
from .api.sec_center import SecCenterAPI
from .api.soter import SoterAPI
from .api.student import StudentAPI
from .api.transaction_guarantee import TransactionGuaranteeAPI
from .api.user_info import UserInfoAPI
from .api.user_login import UserLoginAPI
from .api.virtual_payment import VirtualPaymentAPI
from .api.weixin_express import WeixinExpressAPI
from .api.wx_service_market import WxServiceMarketAPI
from .api.wxsearch import WxsearchAPI
from .base_api import MiniAppAPI
from .events import Callback
from .exceptions import MiniAppAPIError, MiniAppNetworkError, MiniAppSystemError
from .models.b2b.bill import BillSignatureParams
from .response_decoder import ResponseDecoder
from .result_processor import ResultProcessor
from .security import _json


class MiniAppClient(_APIEncryptionMixin, ClientSession):
    """按官方目录组织的小程序接口，共用连接池和账号凭据。"""

    response_decoder: ResponseDecoder
    api_class = MiniAppAPI
    system_codes = (-1,)
    api_error = MiniAppAPIError
    network_error = MiniAppNetworkError
    system_error = MiniAppSystemError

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
        app_key: Optional[str] = None,
        b2b_app_key: Optional[str] = None,
        delivery_secrets: Optional[Mapping[str, str]] = None,
        callback_token: Optional[str] = None,
        encoding_aes_key: Optional[str] = None,
        encryption: Optional[EncryptionConfig] = None,
    ):
        if encoding_aes_key is not None and not callback_token:
            raise ValueError("Configure callback_token with encoding_aes_key")
        self.callback = (
            Callback(
                callback_token,
                appid=app_id
                or (encryption.appid if isinstance(encryption, APIEncryption) else ""),
                encoding_aes_key=encoding_aes_key,
            )
            if callback_token is not None
            else None
        )
        self.app_key = app_key
        self._b2b_app_key = b2b_app_key
        self._delivery_secrets = dict(delivery_secrets or {})
        self._token_lock = Lock()
        self.app_id = self._configure_encryption(app_id, encryption)
        self.secret_id = secret_id
        self.mch_id = mch_id
        super().__init__(
            timeout=timeout,
            http_client=http_client,
            token_store=token_store if token_store is not None else MemoryTokenStore(),
            max_retries=max_retries,
        )
        self.response_decoder = ResponseDecoder(self)
        self.result_processor = ResultProcessor(self)
        self.ad = AdAPI(self)
        self.b2b = B2bAPI(self)
        self.charge = ChargeAPI(self)
        self.cityservice = CityserviceAPI(self)
        self.cloudbase = CloudbaseAPI(self)
        self.data_analysis = DataAnalysisAPI(self)
        self.drama_others_api = DramaOthersApiAPI(self)
        self.express = ExpressAPI(self)
        self.face = FaceAPI(self)
        self.hardware_device = HardwareDeviceAPI(self)
        self.img_ocr = ImgOcrAPI(self)
        self.immediate_delivery = ImmediateDeliveryAPI(self)
        self.kf_mgnt = KfMgntAPI(self)
        self.kf_work = KfWorkAPI(self)
        self.laboruse = LaboruseAPI(self)
        self.livebroadcast = LivebroadcastAPI(self)
        self.minidrama = MinidramaAPI(self)
        self.mp_access_token = MpAccessTokenAPI(self)
        self.mp_message_management = MpMessageManagementAPI(self)
        self.nearby_poi = NearbyPoiAPI(self)
        self.novel = NovelAPI(self)
        self.open_api_mgnt = OpenApiMgntAPI(self)
        self.operation = OperationAPI(self)
        self.order_shipping = OrderShippingAPI(self)
        self.plugin_management = PluginManagementAPI(self)
        self.qrcode_link = QrcodeLinkAPI(self)
        self.red_packet_cover = RedPacketCoverAPI(self)
        self.sec_center = SecCenterAPI(self)
        self.soter = SoterAPI(self)
        self.student = StudentAPI(self)
        self.transaction_guarantee = TransactionGuaranteeAPI(self)
        self.user_info = UserInfoAPI(self)
        self.user_login = UserLoginAPI(self)
        self.virtual_payment = VirtualPaymentAPI(self)
        self.weixin_express = WeixinExpressAPI(self)
        self.wx_service_market = WxServiceMarketAPI(self)
        self.wxsearch = WxsearchAPI(self)

    @staticmethod
    def _session_signature(session_key: Optional[str], signature: Optional[str]) -> str:
        if signature is not None:
            return signature
        if not session_key:
            raise ValueError("Provide session_key or signature")
        return hmac.digest(session_key.encode(), b"", "sha256").hex()

    def _delivery_signature(
        self, shopid: str, shop_order_id: str, signature: Optional[str]
    ) -> str:
        if signature is not None:
            return signature
        secret = self._delivery_secrets.get(shopid)
        if not secret:
            raise ValueError(
                "Configure the delivery secret for shopid or provide delivery_sign"
            )
        return hashlib.sha1((shopid + shop_order_id + secret).encode()).hexdigest()

    @staticmethod
    def _payment_signature(key: str, path: bytes, content: bytes) -> str:
        return hmac.digest(key.encode(), path + b"&" + content, "sha256").hex()

    def _b2b_request(
        self,
        api,
        path: str,
        *,
        payload: JSON,
        pay_sig: Optional[str],
        result_processor: Callable[[JSON], ResultT],
    ) -> ResultT:
        content = _json(payload)
        if pay_sig is None:
            if not self._b2b_app_key:
                raise ValueError("Configure b2b_app_key or provide pay_sig")
            pay_sig = self._payment_signature(
                self._b2b_app_key, api._url(path).raw_path, content
            )
        return self.request(
            "POST",
            path,
            api=api,
            params=BillSignatureParams(pay_sig=pay_sig).to_payload(),
            content=content,
            headers={"Content-Type": "application/json"},
            result_processor=result_processor,
        )

    def _xpay(
        self,
        api,
        path: str,
        payload: JSON,
        params: JSON,
        *,
        session_key: Optional[str] = None,
        user_signature: bool = False,
        request_parser: Optional[RequestParser] = None,
        result_processor: Callable[[JSON], ResultT],
    ) -> ResultT:
        if request_parser is not None:
            payload = parse_body(payload, request_parser)
        content = _json(payload)
        if self.app_key is not None:
            params["pay_sig"] = self._payment_signature(
                self.app_key, api._url(path).raw_path, content
            )
        if session_key is not None:
            params["signature"] = hmac.digest(
                session_key.encode(), content, "sha256"
            ).hex()
        if "pay_sig" not in params or (user_signature and "signature" not in params):
            raise ValueError("Missing virtual payment signing key or signature")
        return self.request(
            "POST",
            path,
            api=api,
            params=params,
            content=content,
            result_processor=result_processor,
            headers={"Content-Type": "application/json"},
        )

    def get_access_token(self) -> str:
        """接口英文名：getStableAccessToken

        该接口用于获取当前账号可用的全局 access_token，并按有效期复用凭据。

        :returns: 当前账号的 access_token 字符串。缓存失效时客户端会重新获取。
        :rtype: str
        """
        with self._token_lock:
            return _cached_access_token(
                self,
                lambda: self.mp_access_token.getstableaccesstoken(force_refresh=False),
            )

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
            add_access_token(self, url, options, self.get_access_token)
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
        status = response.status_code
        data = decode_body(self, response, **options)
        if isinstance(data, dict):
            self.result_processor.check_error(path, data, status)
        if not response.is_success:
            raise_http_error(self, status)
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
