# Generated from src/pay/api/offline_face_mch/organizations.py by tools/generate_aio_api.py.
"""微信支付刷脸商户机构管理接口."""

from typing import Optional

from ....core.request import parse_query, validate_request
from ....core.responses import response_parser
from ..._resource import JSON, PayResource, segment
from ...models.offline_face_mch.organizations import (
    EmptyResponse,
    GetOrganizationsParams,
    GetOrganizationsResponse,
    GetUserResponse,
    UpdateUserRequest,
)


class OrganizationsAPI(PayResource):
    """微信支付刷脸商户机构管理接口."""

    @validate_request
    async def get_organizations(
        self,
        *,
        organization_id: Optional[str] = None,
        organization_name: Optional[str] = None,
    ) -> GetOrganizationsResponse:
        """接口英文名：GET /v3/offlinefacemch/organizations.

        该接口用于查询校园刷脸机构。

        Args:
            organization_id (Optional[str]): 校园刷脸机构 ID。
            organization_name (Optional[str]): 机构名称。

        Returns:
            GetOrganizationsResponse: 包含 organization_id、organization_name。

        Notes:
            https://pay.weixin.qq.com/wiki/doc/wxfacepay/develop/k12-development-guidelines.html
        """
        return await self._arequest(
            "GET",
            "/v3/offlinefacemch/organizations",
            params=parse_query(
                GetOrganizationsParams,
                {
                    "organization_id": organization_id,
                    "organization_name": organization_name,
                },
            ),
            result_processor=response_parser(GetOrganizationsResponse),
        )

    @validate_request
    async def get_user(
        self, *, organization_id: str, out_user_id: str
    ) -> GetUserResponse:
        """接口英文名：GET /v3/offlinefacemch/organizations/{organization_id}/users/out-user-id/{out_user_id}.

        该接口用于查询机构刷脸用户信息。

        Args:
            organization_id (str): 校园刷脸机构 ID。
            out_user_id (str): 商户侧的用户标识。

        Returns:
            GetUserResponse: 包含 user_id、out_user_id、organization_id、user_name 等字段。

        Notes:
            https://pay.weixin.qq.com/wiki/doc/wxfacepay/develop/k12-development-guidelines.html
        """
        return await self._arequest(
            "GET",
            f"/v3/offlinefacemch/organizations/{segment(organization_id)}/users/out-user-id/{segment(out_user_id)}",
            result_processor=response_parser(GetUserResponse),
        )

    @validate_request
    async def update_user(
        self,
        *,
        organization_id: str,
        out_user_id: str,
        user_name: str,
        user_type: str,
        student_info: Optional[JSON] = None,
        staff_info: Optional[JSON] = None,
        status: Optional[str] = None,
        phone: Optional[str] = None,
    ) -> EmptyResponse:
        """接口英文名：PATCH /v3/offlinefacemch/organizations/{organization_id}/users/out-user-id/{out_user_id}.

        该接口用于修改机构刷脸用户信息。

        Args:
            organization_id (str): 校园刷脸机构 ID。
            out_user_id (str): 商户侧的用户标识。
            user_name (str): 姓名。传入明文，由 Client 加密后发送。
            user_type (str): 用户类型。
            student_info (Optional[JSON]): 学生信息。
            staff_info (Optional[JSON]): 职工信息。
            status (Optional[str]): 状态。
            phone (Optional[str]): 手机号。传入明文，由 Client 加密后发送。

        Returns:
            EmptyResponse: 微信支付成功响应没有包体。

        Notes:
            https://pay.weixin.qq.com/wiki/doc/wxfacepay/develop/k12-development-guidelines.html
        """
        return await self.client._sensitive_request(
            "PATCH",
            self._url(
                f"/v3/offlinefacemch/organizations/{segment(organization_id)}/users/out-user-id/{segment(out_user_id)}"
            ),
            UpdateUserRequest(
                user_name=user_name,
                user_type=user_type,
                student_info=student_info,
                staff_info=staff_info,
                status=status,
                phone=phone,
            ).to_payload(),
            ("user_name", "phone"),
            asynchronous=True,
            result_processor=response_parser(EmptyResponse),
        )

    @validate_request
    async def terminate_contract(
        self, *, organization_id: str, user_id: str
    ) -> EmptyResponse:
        """接口英文名：POST /v3/offlinefacemch/organizations/{organization_id}/users/user-id/{user_id}/terminate-contract.

        该接口用于解除机构用户刷脸签约。

        Args:
            organization_id (str): 校园刷脸机构 ID。
            user_id (str): 用户标识。

        Returns:
            EmptyResponse: 微信支付成功响应没有包体。

        Notes:
            https://pay.weixin.qq.com/wiki/doc/wxfacepay/develop/k12-development-guidelines.html
        """
        return await self._arequest(
            "POST",
            f"/v3/offlinefacemch/organizations/{segment(organization_id)}/users/user-id/{segment(user_id)}/terminate-contract",
            result_processor=response_parser(EmptyResponse),
        )
