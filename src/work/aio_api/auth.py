# Generated from src/work/api/auth.py by tools/generate_aio_api.py.
from typing_extensions import Unpack

from ...core.responses import response_parser
from ..models.auth import (
    GetTfaInfoBody,
    GetTfaInfoResponse,
    GetUserDetailBody,
    GetUserDetailResponse,
    GetUserInfoResponse,
)
from ..models.query import CodeParams
from . import WorkAPI


class AuthAPI(WorkAPI):
    async def get_tfa_info(
        self, **fields: Unpack[GetTfaInfoBody]
    ) -> GetTfaInfoResponse:
        """接口英文名：get_tfa_info

        该接口用于获取用户二次验证信息。

        仅通讯录同步或自建应用可调用。

        :param fields: 已声明的关键字参数使用蛇形命名，嵌套字典使用微信协议字段名。
        :type fields: Unpack[GetTfaInfoBody]
        :returns: GetTfaInfoResponse 对象，保留微信返回的业务字段。
        :rtype: GetTfaInfoResponse

        https://developer.work.weixin.qq.com/document/path/99499
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/auth/get_tfa_info",
            json=self._checked_body(GetTfaInfoBody, fields),
            unsupported=("customized", "third-party"),
            result_processor=response_parser(GetTfaInfoResponse),
        )

    async def get_user_detail(
        self, **fields: Unpack[GetUserDetailBody]
    ) -> GetUserDetailResponse:
        """接口英文名：getuserdetail

        该接口用于获取访问用户敏感信息。

        :param fields: 已声明的关键字参数使用蛇形命名，嵌套字典使用微信协议字段名。
        :type fields: Unpack[GetUserDetailBody]
        :returns: GetUserDetailResponse 对象，保留微信返回的业务字段。
        :rtype: GetUserDetailResponse

        https://developer.work.weixin.qq.com/document/path/95833
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/auth/getuserdetail",
            json=self._checked_body(GetUserDetailBody, fields),
            result_processor=response_parser(GetUserDetailResponse),
        )

    async def get_user_info(self, *, code: str) -> GetUserInfoResponse:
        """接口英文名：getuserinfo

        该接口用于获取访问用户身份。

        :param code: 用户完成网页授权后取得的临时授权码。
        :type code: str
        :returns: GetUserInfoResponse 对象，保留微信返回的业务字段。
        :rtype: GetUserInfoResponse

        https://developer.work.weixin.qq.com/document/path/91023
        """
        return await self._arequest(
            "GET",
            "/cgi-bin/auth/getuserinfo",
            params=CodeParams(code=code).to_payload(),
            allow_retry=False,
            result_processor=response_parser(GetUserInfoResponse),
        )

    getuserdetail = get_user_detail
    getuserinfo = get_user_info
