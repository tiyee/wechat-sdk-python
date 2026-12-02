# Generated from src/miniapp/api/live_broadcast/role_management.py by tools/generate_aio_api.py.
from typing import Optional

from wechat_sdk.core.request import parse_query, validate_request
from wechat_sdk.core.responses import response_parser
from wechat_sdk.miniapp.aio_api._base import MiniAppAPI
from wechat_sdk.miniapp.models.live_broadcast.role_management import (
    DeleteRoleRequest,
    GetRoleListDwRequest,
    GetRoleListDwResponse,
    GetRoleListParams,
    GetRoleListResponse,
    StatusResponse,
)


class RoleManagementAPI(MiniAppAPI):
    @validate_request
    async def delete_role(self, username: str, role: int) -> StatusResponse:
        """接口英文名：deleteRole

        该接口用于移除成员角色。

        :param username: 用户的微信号。
        :type username: str
        :param role: 删除用户的角色。
        :type role: int
        :returns: StatusResponse 对象，记录微信返回的操作状态。errcode 为非零值时，客户端抛出接口异常。
        :rtype: StatusResponse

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
        """接口英文名：getRoleList

        该接口用于查询成员列表。

        :param offset: 起始偏移量, 默认0。
        :type offset: Optional[int]
        :param limit: 查询个数，最大30，默认10。
        :type limit: Optional[int]
        :param keyword: 搜索的微信号或昵称，不传则返回全部。
        :type keyword: Optional[str]
        :returns: GetRoleListResponse 对象，包含 total、list。
        :rtype: GetRoleListResponse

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
        """接口英文名：getRoleListdw

        该接口用于设置成员角色。

        :param username: 用户的微信号。
        :type username: str
        :param role: 设置用户的角色。
        :type role: int
        :returns: GetRoleListDwResponse 对象中的 code_url 表示如果主播未实名认证，需要先前往“小程序直播”小程序进行实名验证。
        :rtype: GetRoleListDwResponse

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
