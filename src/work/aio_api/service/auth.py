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
            **fields (Unpack[GetUserDetail3rdBody]): 必填参数为 user_ticket。按 GetUserDetail3rdBody 的 Python 字段名传参，嵌套字典使用微信协议字段名。

        Returns:
            GetUserDetail3rdResponse: 包含 corp_id、user_id、name、gender 等业务字段。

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
