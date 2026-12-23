# Generated from src/work/api/service/auth.py by tools/generate_aio_api.py.
"""企业微信服务商授权接口."""

from typing_extensions import Unpack

from ....core.responses import response_parser
from ...models.query import CodeParams
from ...models.service.auth import (
    GetUserDetail3rdBody,
    GetUserDetail3rdResponse,
    GetUserInfo3rdResponse,
)
from .. import WorkAPI


class AuthAPI(WorkAPI):
    """企业微信服务商授权接口."""

    async def get_user_detail_3rd(
        self, **fields: Unpack[GetUserDetail3rdBody]
    ) -> GetUserDetail3rdResponse:
        """接口英文名：getuserdetail3rd.

        该接口用于获取访问用户敏感信息。

        Args:
            **fields (Unpack[GetUserDetail3rdBody]): GetUserDetail3rdBody 定义的关键字参数。
                user_ticket: 必填。成员票据。

        Returns:
            GetUserDetail3rdResponse: 包含 corp_id、user_id、name、gender 等业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。

        Notes:
            https://developer.work.weixin.qq.com/document/path/91122
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/service/auth/getuserdetail3rd",
            json=self._checked_body(GetUserDetail3rdBody, fields),
            credential="suite",
            result_processor=response_parser(GetUserDetail3rdResponse),
        )

    async def get_user_info_3rd(self, *, code: str) -> GetUserInfo3rdResponse:
        """接口英文名：getuserinfo3rd.

        该接口用于获取访问用户身份。

        Args:
            code (str): 用户完成网页授权后取得的临时授权码。

        Returns:
            GetUserInfo3rdResponse: 包含 corp_id、user_id、user_ticket、expires_in 等业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。

        Notes:
            https://developer.work.weixin.qq.com/document/path/91121
        """
        return await self._arequest(
            "GET",
            "/cgi-bin/service/auth/getuserinfo3rd",
            params=CodeParams(code=code).to_payload(),
            credential="suite",
            allow_retry=False,
            result_processor=response_parser(GetUserInfo3rdResponse),
        )

    getuserdetail3rd = get_user_detail_3rd
    getuserinfo3rd = get_user_info_3rd
