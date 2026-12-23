# Generated from src/miniapp/api/live_broadcast/role_management.py by tools/generate_aio_api.py.
"""小程序直播角色管理接口."""

from typing import Optional

from ....core.request import parse_query, validate_request
from ....core.responses import response_parser
from ...models.live_broadcast.role_management import (
    DeleteRoleRequest,
    GetRoleListDwRequest,
    GetRoleListDwResponse,
    GetRoleListParams,
    GetRoleListResponse,
    StatusResponse,
)
from .._base import MiniAppAPI


class RoleManagementAPI(MiniAppAPI):
    """小程序直播角色管理接口."""

    @validate_request
    async def delete_role(self, username: str, role: int) -> StatusResponse:
        """接口英文名：deleteRole.

        该接口用于移除成员角色。

        Args:
            username (str): 用户的微信号。
            role (int): 删除用户的角色。

        Returns:
            StatusResponse: 记录微信返回的操作状态。errcode 为非零值时，客户端抛出接口异常。

        Notes:
            适用账号：以微信实际开通的业务权限为准。
            调用凭据：access_token 或 authorizer_access_token。
            官方页面：https://developers.weixin.qq.com/miniprogram/dev/server/API/livebroadcast/role-management/api_deleterole.html
            Markdown：https://developers.weixin.qq.com/miniprogram/dev/server/API/livebroadcast/role-management/api_deleterole.md
        """
        return await self._arequest(
            "POST",
            "/wxaapi/broadcast/role/deleterole",
            json=DeleteRoleRequest(username=username, role=role).to_payload(),
            result_processor=response_parser(StatusResponse),
        )

    @validate_request
    async def get_role_list(
        self,
        *,
        offset: Optional[int] = 0,
        limit: Optional[int] = 10,
        keyword: Optional[str] = None,
    ) -> GetRoleListResponse:
        """接口英文名：getRoleList.

        该接口用于查询成员列表。

        Args:
            offset (Optional[int]): 起始偏移量, 默认0。
            limit (Optional[int]): 查询个数，最大30，默认10。
            keyword (Optional[str]): 搜索的微信号或昵称，不传则返回全部。

        Returns:
            GetRoleListResponse: 包含 total、list。

        Notes:
            适用账号：以微信实际开通的业务权限为准。
            调用凭据：access_token 或 authorizer_access_token。
            官方页面：https://developers.weixin.qq.com/miniprogram/dev/server/API/livebroadcast/role-management/api_getrolelist.html
            Markdown：https://developers.weixin.qq.com/miniprogram/dev/server/API/livebroadcast/role-management/api_getrolelist.md
        """
        return await self._arequest(
            "GET",
            "/wxaapi/broadcast/role/getrolelist",
            params=parse_query(
                GetRoleListParams,
                {"offset": offset, "limit": limit, "keyword": keyword},
            ),
            result_processor=response_parser(GetRoleListResponse),
        )

    @validate_request
    async def get_role_list_dw(self, username: str, role: int) -> GetRoleListDwResponse:
        """接口英文名：getRoleListdw.

        该接口用于设置成员角色。

        Args:
            username (str): 用户的微信号。
            role (int): 设置用户的角色。

        Returns:
            GetRoleListDwResponse: code_url 表示如果主播未实名认证，需要先前往“小程序直播”小程序进行实名验证。

        Notes:
            适用账号：以微信实际开通的业务权限为准。
            调用凭据：access_token 或 authorizer_access_token。
            官方页面：https://developers.weixin.qq.com/miniprogram/dev/server/API/livebroadcast/role-management/api_getrolelistdw.html
            Markdown：https://developers.weixin.qq.com/miniprogram/dev/server/API/livebroadcast/role-management/api_getrolelistdw.md
        """
        return await self._arequest(
            "POST",
            "/wxaapi/broadcast/role/addrole",
            json=GetRoleListDwRequest(username=username, role=role).to_payload(),
            result_processor=response_parser(GetRoleListDwResponse),
        )
