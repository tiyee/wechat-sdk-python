# Generated from src/work/api/agent.py by tools/generate_aio_api.py.
"""企业微信应用管理接口."""

from typing_extensions import Unpack

from ...core.models import JSONValue, StatusResponse, validate_json_object
from ...core.request import renamed_keywords
from ...core.responses import response_parser
from .._field_names import wire_body
from ..models.agent import (
    BatchSetWorkbenchDataBody,
    DeleteBody,
    GetAdminListResponse,
    GetAppMigrateFlagBody,
    GetAppMigrateFlagResponse,
    GetPermissionsResponse,
    GetResponse,
    GetWorkbenchDataBody,
    GetWorkbenchDataResponse,
    GetWorkbenchTemplateBody,
    GetWorkbenchTemplateResponse,
    ListGroupResponse,
    ListResponse,
    MigrateCustomizedAppBody,
    ReplaceGroupBody,
    SetAppMigrateFlagBody,
    SetBody,
    SetScopeBody,
    SetScopeResponse,
    SetWorkbenchDataBody,
    SetWorkbenchTemplateBody,
)
from ..models.query import AccessTokenParams, AgentIdParams
from . import WorkAPI


class AgentAPI(WorkAPI):
    """企业微信应用管理接口."""

    async def batch_set_workbench_data(
        self, **fields: Unpack[BatchSetWorkbenchDataBody]
    ) -> StatusResponse:
        """接口英文名：batch_set_workbench_data.

        该接口用于批量设置应用在用户工作台展示的数据。

        Args:
            **fields (Unpack[BatchSetWorkbenchDataBody]): 必填参数为 agent_id、user_id_list、data。按 BatchSetWorkbenchDataBody 的 Python 字段名传参，嵌套字典使用微信协议字段名。

        Returns:
            StatusResponse: 微信返回的操作状态，包含错误码和状态说明。

        Notes:
            https://developer.work.weixin.qq.com/document/path/92535
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/agent/batch_set_workbench_data",
            json=self._checked_body(BatchSetWorkbenchDataBody, fields),
            result_processor=response_parser(StatusResponse),
        )

    async def claim_customized_app(
        self, **fields: Unpack[MigrateCustomizedAppBody]
    ) -> StatusResponse:
        """接口英文名：claim_customized_app.

        该接口用于自建应用迁移成代开发应用。

        Args:
            **fields (Unpack[MigrateCustomizedAppBody]): 必填参数为 suite_access_token。按 MigrateCustomizedAppBody 的 Python 字段名传参，嵌套字典使用微信协议字段名。

        Returns:
            StatusResponse: 微信返回的操作状态，包含错误码和状态说明。

        Notes:
            https://developer.work.weixin.qq.com/document/path/99617
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/agent/claim_customized_app",
            json=self._checked_body(MigrateCustomizedAppBody, fields),
            result_processor=response_parser(StatusResponse),
        )

    async def delete(self, **fields: Unpack[DeleteBody]) -> StatusResponse:
        """接口英文名：delete.

        该接口用于删除应用。

        Args:
            **fields (Unpack[DeleteBody]): 必填参数为 agent_id。按 DeleteBody 的 Python 字段名传参，嵌套字典使用微信协议字段名。

        Returns:
            StatusResponse: 微信返回的操作状态，包含错误码和状态说明。

        Notes:
            https://developer.work.weixin.qq.com/document/path/92827
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/agent/delete",
            json=self._checked_body(DeleteBody, fields),
            result_processor=response_parser(StatusResponse),
        )

    @renamed_keywords(agentid="agent_id")
    async def get(self, *, agent_id: int) -> GetResponse:
        """接口英文名：get.

        该接口用于获取指定的应用详情。

        Args:
            agent_id (int): 目标企业应用的 AgentID。

        Returns:
            GetResponse: 包含 agent_id、name、square_logo_url、description 等业务字段。

        Notes:
            https://developer.work.weixin.qq.com/document/path/90227
        """
        return await self._arequest(
            "GET",
            "/cgi-bin/agent/get",
            params=AgentIdParams(agent_id=agent_id).to_payload(),
            result_processor=response_parser(GetResponse),
        )

    async def get_admin_list(self, **fields: JSONValue) -> GetAdminListResponse:
        """接口英文名：get_admin_list.

        该接口用于获取应用管理员列表。

        Args:
            **fields (JSONValue): 按微信字段名传入 JSON 请求体，嵌套对象使用字典。

        Returns:
            GetAdminListResponse: 包含 admin。

        Notes:
            https://developer.work.weixin.qq.com/document/path/100073
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/agent/get_admin_list",
            json=validate_json_object(fields),
            result_processor=response_parser(GetAdminListResponse),
        )

    async def get_app_migrate_flag(
        self, **fields: Unpack[GetAppMigrateFlagBody]
    ) -> GetAppMigrateFlagResponse:
        """接口英文名：get_app_migrate_flag.

        该接口用于读取历史已授权应用成员敏感信息迁移状态。

        此方法为兼容入口，当前公开文档正文未列出此路由。

        Args:
            **fields (Unpack[GetAppMigrateFlagBody]): 按 GetAppMigrateFlagBody 的 Python 字段名传参，嵌套字典使用微信协议字段名。

        Returns:
            GetAppMigrateFlagResponse: 包含 app_migrate_flag。

        Notes:
            https://developer.work.weixin.qq.com/document/path/96518
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/agent/get_app_migrate_flag",
            json=wire_body(GetAppMigrateFlagBody, fields),
            unsupported=("self-built", "third-party"),
            result_processor=response_parser(GetAppMigrateFlagResponse),
        )

    async def get_permissions(self, **fields: JSONValue) -> GetPermissionsResponse:
        """接口英文名：get_permissions.

        该接口用于获取应用权限详情。

        Args:
            **fields (JSONValue): 按微信字段名传入 JSON 请求体，嵌套对象使用字典。

        Returns:
            GetPermissionsResponse: 包含 app_permissions、app_permissions_ext。

        Notes:
            https://developer.work.weixin.qq.com/document/path/99052
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/agent/get_permissions",
            json=validate_json_object(fields),
            result_processor=response_parser(GetPermissionsResponse),
        )

    async def get_workbench_data(
        self, **fields: Unpack[GetWorkbenchDataBody]
    ) -> GetWorkbenchDataResponse:
        """接口英文名：get_workbench_data.

        该接口用于获取应用在用户工作台展示的数据。

        Args:
            **fields (Unpack[GetWorkbenchDataBody]): 必填参数为 agent_id、user_id。按 GetWorkbenchDataBody 的 Python 字段名传参，嵌套字典使用微信协议字段名。

        Returns:
            GetWorkbenchDataResponse: 包含 data。

        Notes:
            https://developer.work.weixin.qq.com/document/path/92535
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/agent/get_workbench_data",
            json=self._checked_body(GetWorkbenchDataBody, fields),
            result_processor=response_parser(GetWorkbenchDataResponse),
        )

    async def get_workbench_template(
        self, **fields: Unpack[GetWorkbenchTemplateBody]
    ) -> GetWorkbenchTemplateResponse:
        """接口英文名：get_workbench_template.

        该接口用于获取应用在工作台展示的模版。

        Args:
            **fields (Unpack[GetWorkbenchTemplateBody]): 必填参数为 agent_id。按 GetWorkbenchTemplateBody 的 Python 字段名传参，嵌套字典使用微信协议字段名。

        Returns:
            GetWorkbenchTemplateResponse: 包含 type、image、replace_user_data。

        Notes:
            https://developer.work.weixin.qq.com/document/path/92535
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/agent/get_workbench_template",
            json=self._checked_body(GetWorkbenchTemplateBody, fields),
            result_processor=response_parser(GetWorkbenchTemplateResponse),
        )

    async def list(self) -> ListResponse:
        """接口英文名：list.

        该接口用于获取access_token对应的应用列表。

        Returns:
            ListResponse: 包含 agent_list。

        Notes:
            https://developer.work.weixin.qq.com/document/path/90227
        """
        return await self._arequest(
            "GET",
            "/cgi-bin/agent/list",
            result_processor=response_parser(ListResponse),
        )

    async def list_group(self) -> ListGroupResponse:
        """接口英文名：list_group.

        该接口用于获取企业应用分组列表。

        Returns:
            ListGroupResponse: 包含 group_list。

        Notes:
            https://developer.work.weixin.qq.com/document/path/92820
        """
        return await self._arequest(
            "GET",
            "/cgi-bin/agent/list_group",
            result_processor=response_parser(ListGroupResponse),
        )

    async def migrate_to_customized_app(
        self, **fields: Unpack[MigrateCustomizedAppBody]
    ) -> StatusResponse:
        """接口英文名：migrate_to_customized_app.

        该接口用于自建应用迁移成代开发自建应用。

        Args:
            **fields (Unpack[MigrateCustomizedAppBody]): 必填参数为 suite_access_token。按 MigrateCustomizedAppBody 的 Python 字段名传参，嵌套字典使用微信协议字段名。

        Returns:
            StatusResponse: 微信返回的操作状态，包含错误码和状态说明。

        Notes:
            https://developer.work.weixin.qq.com/document/path/96072
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/agent/migrate_to_customized_app",
            json=self._checked_body(MigrateCustomizedAppBody, fields),
            result_processor=response_parser(StatusResponse),
        )

    async def replace_group(self, **fields: Unpack[ReplaceGroupBody]) -> StatusResponse:
        """接口英文名：replace_group.

        该接口用于批量设置分组。

        Args:
            **fields (Unpack[ReplaceGroupBody]): 按 ReplaceGroupBody 的 Python 字段名传参，嵌套字典使用微信协议字段名。

        Returns:
            StatusResponse: 微信返回的操作状态，包含错误码和状态说明。

        Notes:
            https://developer.work.weixin.qq.com/document/path/92820
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/agent/replace_group",
            json=self._checked_body(
                ReplaceGroupBody,
                fields,
                required=() if fields.get("reset") else ("group_list",),
            ),
            result_processor=response_parser(StatusResponse),
        )

    async def set(self, **fields: Unpack[SetBody]) -> StatusResponse:
        """接口英文名：set.

        该接口用于设置当前企业凭据对应的应用。

        代开发和第三方应用不可调用。

        Args:
            **fields (Unpack[SetBody]): 必填参数为 agent_id。按 SetBody 的 Python 字段名传参，嵌套字典使用微信协议字段名。

        Returns:
            StatusResponse: 微信返回的操作状态，包含错误码和状态说明。

        Notes:
            https://developer.work.weixin.qq.com/document/path/90228
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/agent/set",
            unsupported=("customized", "third-party"),
            json=self._checked_body(SetBody, fields),
            result_processor=response_parser(StatusResponse),
        )

    async def set_app_migrate_flag(
        self, **fields: Unpack[SetAppMigrateFlagBody]
    ) -> StatusResponse:
        """接口英文名：set_app_migrate_flag.

        该接口用于设置历史已授权应用成员敏感信息迁移完成。

        此方法为兼容入口，当前公开文档正文未列出此路由。

        Args:
            **fields (Unpack[SetAppMigrateFlagBody]): 按 SetAppMigrateFlagBody 的 Python 字段名传参，嵌套字典使用微信协议字段名。

        Returns:
            StatusResponse: 微信返回的操作状态，包含错误码和状态说明。

        Notes:
            https://developer.work.weixin.qq.com/document/path/96518
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/agent/set_app_migrate_flag",
            json=wire_body(SetAppMigrateFlagBody, fields),
            unsupported=("self-built", "third-party"),
            result_processor=response_parser(StatusResponse),
        )

    async def set_scope(
        self, *, access_token: str, **fields: Unpack[SetScopeBody]
    ) -> SetScopeResponse:
        """接口英文名：set_scope.

        该接口用于设置授权应用可见范围。

        Args:
            access_token (str): 查询新企业注册状态返回的 contact_sync.access_token。
            **fields (Unpack[SetScopeBody]): 必填参数为 agent_id。按 SetScopeBody 的 Python 字段名传参，嵌套字典使用微信协议字段名。

        Returns:
            SetScopeResponse: 包含 invalid_user、invalid_party、invalid_tag。

        Notes:
            https://developer.work.weixin.qq.com/document/path/90583
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/agent/set_scope",
            json=self._checked_body(SetScopeBody, fields),
            credential=None,
            params=AccessTokenParams(access_token=access_token).to_payload(),
            result_processor=response_parser(SetScopeResponse),
        )

    async def set_workbench_data(
        self, **fields: Unpack[SetWorkbenchDataBody]
    ) -> StatusResponse:
        """接口英文名：set_workbench_data.

        该接口用于设置应用在用户工作台展示的数据。

        Args:
            **fields (Unpack[SetWorkbenchDataBody]): 必填参数为 agent_id、user_id、type。按 SetWorkbenchDataBody 的 Python 字段名传参，嵌套字典使用微信协议字段名。

        Returns:
            StatusResponse: 微信返回的操作状态，包含错误码和状态说明。

        Notes:
            https://developer.work.weixin.qq.com/document/path/92535
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/agent/set_workbench_data",
            json=self._checked_body(SetWorkbenchDataBody, fields),
            result_processor=response_parser(StatusResponse),
        )

    async def set_workbench_template(
        self, **fields: Unpack[SetWorkbenchTemplateBody]
    ) -> StatusResponse:
        """接口英文名：set_workbench_template.

        该接口用于设置应用在工作台展示的模版。

        Args:
            **fields (Unpack[SetWorkbenchTemplateBody]): 必填参数为 agent_id、type。按 SetWorkbenchTemplateBody 的 Python 字段名传参，嵌套字典使用微信协议字段名。

        Returns:
            StatusResponse: 微信返回的操作状态，包含错误码和状态说明。

        Notes:
            https://developer.work.weixin.qq.com/document/path/92535
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/agent/set_workbench_template",
            json=self._checked_body(SetWorkbenchTemplateBody, fields),
            result_processor=response_parser(StatusResponse),
        )
