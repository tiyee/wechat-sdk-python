# Generated from src/work/api/cgi_bin.py by tools/generate_aio_api.py.
"""企业微信基础服务接口."""

from typing_extensions import Unpack

from ...core.models import AccessTokenResponse
from ...core.responses import response_parser
from ..models.cgi_bin import (
    GetApiDomainIpResponse,
    GetCallbackIpResponse,
    GetJsApiTicketResponse,
    GetLaunchCodeBody,
    GetLaunchCodeResponse,
)
from ..models.query import CorpTokenParams
from . import WorkAPI


class CgiBinAPI(WorkAPI):
    """企业微信基础服务接口."""

    async def get_api_domain_ip(self) -> GetApiDomainIpResponse:
        """接口英文名：get_api_domain_ip.

        该接口用于获取企业微信接口IP段。

        Returns:
            GetApiDomainIpResponse: 包含 ip_list。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。

        Notes:
            https://developer.work.weixin.qq.com/document/path/92520
        """
        return await self._arequest(
            "GET",
            "/cgi-bin/get_api_domain_ip",
            result_processor=response_parser(GetApiDomainIpResponse),
        )

    async def get_js_api_ticket(self) -> GetJsApiTicketResponse:
        """接口英文名：get_jsapi_ticket.

        该接口用于获取企业的 JS-SDK 签名票据。

        Returns:
            GetJsApiTicketResponse: 包含 ticket、expires_in。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。

        Notes:
            https://developer.work.weixin.qq.com/document/path/90506
        """
        return await self._arequest(
            "GET",
            "/cgi-bin/get_jsapi_ticket",
            result_processor=response_parser(GetJsApiTicketResponse),
        )

    async def get_launch_code(
        self, **fields: Unpack[GetLaunchCodeBody]
    ) -> GetLaunchCodeResponse:
        """接口英文名：get_launch_code.

        该接口用于打开个人聊天窗口schema。

        Args:
            **fields (Unpack[GetLaunchCodeBody]): GetLaunchCodeBody 定义的关键字参数。
                operator_user_id: 必填。当前操作者的userid，协议字段 operator_userid。
                single_chat: 必填。参数数据结构体。须含 userid。

        Returns:
            GetLaunchCodeResponse: 包含 launch_code。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。

        Notes:
            https://developer.work.weixin.qq.com/document/path/94345
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/get_launch_code",
            json=self._checked_body(GetLaunchCodeBody, fields),
            result_processor=response_parser(GetLaunchCodeResponse),
        )

    async def get_callback_ip(self) -> GetCallbackIpResponse:
        """接口英文名：getcallbackip.

        该接口用于获取企业微信回调服务器的 IP 段。

        Returns:
            GetCallbackIpResponse: 包含 ip_list。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。

        Notes:
            https://developer.work.weixin.qq.com/document/path/92521
        """
        return await self._arequest(
            "GET",
            "/cgi-bin/getcallbackip",
            result_processor=response_parser(GetCallbackIpResponse),
        )

    async def get_token(self) -> AccessTokenResponse:
        """接口英文名：gettoken.

        该接口用于获取当前企业应用的接口调用凭据。

        Returns:
            AccessTokenResponse: 保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。

        Notes:
            https://developer.work.weixin.qq.com/document/path/91039
        """
        self.client._require_role("self-built", "customized")
        return await self._arequest(
            "GET",
            "/cgi-bin/gettoken",
            params=CorpTokenParams(
                corp_id=self.client._require_credential("app_id"),
                corp_secret=self.client._require_credential("secret_id"),
            ).to_payload(),
            credential=None,
            allow_retry=False,
            result_processor=response_parser(AccessTokenResponse),
        )

    get_jsapi_ticket = get_js_api_ticket
    getcallbackip = get_callback_ip
    gettoken = get_token
