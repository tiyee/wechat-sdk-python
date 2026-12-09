# Generated from src/work/api/agent.py by tools/generate_aio_api.py.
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
    async def batch_set_workbench_data(
        self, **fields: Unpack[BatchSetWorkbenchDataBody]
    ) -> StatusResponse:
        """接口英文名：batch_set_workbench_data

        该接口用于批量设置应用在用户工作台展示的数据。

        :param fields: 已声明的关键字参数使用蛇形命名，嵌套字典使用微信协议字段名。
        :type fields: Unpack[BatchSetWorkbenchDataBody]
        :returns: StatusResponse 对象，保留微信返回的业务字段。
        :rtype: StatusResponse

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
        """接口英文名：claim_customized_app

        该接口用于自建应用迁移成代开发应用。

        :param fields: 已声明的关键字参数使用蛇形命名，嵌套字典使用微信协议字段名。
        :type fields: Unpack[MigrateCustomizedAppBody]
        :returns: StatusResponse 对象，保留微信返回的业务字段。
        :rtype: StatusResponse

        https://developer.work.weixin.qq.com/document/path/99617
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/agent/claim_customized_app",
            json=self._checked_body(MigrateCustomizedAppBody, fields),
            result_processor=response_parser(StatusResponse),
        )

    async def delete(self, **fields: Unpack[DeleteBody]) -> StatusResponse:
        """接口英文名：delete

        该接口用于删除应用。

        :param fields: 已声明的关键字参数使用蛇形命名，嵌套字典使用微信协议字段名。
        :type fields: Unpack[DeleteBody]
        :returns: StatusResponse 对象，保留微信返回的业务字段。
        :rtype: StatusResponse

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
        """接口英文名：get

        该接口用于获取指定的应用详情。

        :param agent_id: 目标企业应用的 AgentID。
        :type agent_id: int
        :returns: GetResponse 对象，保留微信返回的业务字段。
        :rtype: GetResponse

        https://developer.work.weixin.qq.com/document/path/90227
        """
        return await self._arequest(
            "GET",
            "/cgi-bin/agent/get",
            params=AgentIdParams(agent_id=agent_id).to_payload(),
            result_processor=response_parser(GetResponse),
        )

    async def get_admin_list(self, **fields: JSONValue) -> GetAdminListResponse:
        """接口英文名：get_admin_list

        该接口用于获取应用管理员列表。

        :param fields: 按微信字段名传入 JSON 请求体，嵌套对象使用字典。
        :type fields: JSONValue
        :returns: GetAdminListResponse 对象，保留微信返回的业务字段。
        :rtype: GetAdminListResponse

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
        """接口英文名：get_app_migrate_flag

        该接口用于读取历史已授权应用成员敏感信息迁移状态。

        此方法为兼容入口，当前公开文档正文未列出此路由。

        :param fields: 已声明的关键字参数使用蛇形命名，嵌套字典使用微信协议字段名。
        :type fields: Unpack[GetAppMigrateFlagBody]

        自建应用、第三方应用暂不支持此接口。

        :returns: GetAppMigrateFlagResponse 对象，保留微信返回的业务字段。
        :rtype: GetAppMigrateFlagResponse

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
        """接口英文名：get_permissions

        该接口用于获取应用权限详情。

        :param fields: 按微信字段名传入 JSON 请求体，嵌套对象使用字典。
        :type fields: JSONValue
        :returns: GetPermissionsResponse 对象，保留微信返回的业务字段。
        :rtype: GetPermissionsResponse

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
        """接口英文名：get_workbench_data

        该接口用于获取应用在用户工作台展示的数据。

        :param fields: 已声明的关键字参数使用蛇形命名，嵌套字典使用微信协议字段名。
        :type fields: Unpack[GetWorkbenchDataBody]
        :returns: GetWorkbenchDataResponse 对象，保留微信返回的业务字段。
        :rtype: GetWorkbenchDataResponse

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
        """接口英文名：get_workbench_template

        该接口用于获取应用在工作台展示的模版。

        :param fields: 已声明的关键字参数使用蛇形命名，嵌套字典使用微信协议字段名。
        :type fields: Unpack[GetWorkbenchTemplateBody]
        :returns: GetWorkbenchTemplateResponse 对象，保留微信返回的业务字段。
        :rtype: GetWorkbenchTemplateResponse

        https://developer.work.weixin.qq.com/document/path/92535
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/agent/get_workbench_template",
            json=self._checked_body(GetWorkbenchTemplateBody, fields),
            result_processor=response_parser(GetWorkbenchTemplateResponse),
        )

    async def list(self) -> ListResponse:
        """接口英文名：list

        该接口用于获取access_token对应的应用列表。

        :returns: ListResponse 对象，保留微信返回的业务字段。
        :rtype: ListResponse

        https://developer.work.weixin.qq.com/document/path/90227
        """
        return await self._arequest(
            "GET",
            "/cgi-bin/agent/list",
            result_processor=response_parser(ListResponse),
        )

    async def list_group(self) -> ListGroupResponse:
        """接口英文名：list_group

        该接口用于获取企业应用分组列表。

        :returns: ListGroupResponse 对象，保留微信返回的业务字段。
        :rtype: ListGroupResponse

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
        """接口英文名：migrate_to_customized_app

        该接口用于自建应用迁移成代开发自建应用。

        :param fields: 已声明的关键字参数使用蛇形命名，嵌套字典使用微信协议字段名。
        :type fields: Unpack[MigrateCustomizedAppBody]
        :returns: StatusResponse 对象，保留微信返回的业务字段。
        :rtype: StatusResponse

        https://developer.work.weixin.qq.com/document/path/96072
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/agent/migrate_to_customized_app",
            json=self._checked_body(MigrateCustomizedAppBody, fields),
            result_processor=response_parser(StatusResponse),
        )

    async def replace_group(self, **fields: Unpack[ReplaceGroupBody]) -> StatusResponse:
        """接口英文名：replace_group

        该接口用于批量设置分组。

        :param fields: 已声明的关键字参数使用蛇形命名，嵌套字典使用微信协议字段名。
        :type fields: Unpack[ReplaceGroupBody]
        :returns: StatusResponse 对象，保留微信返回的业务字段。
        :rtype: StatusResponse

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
        """接口英文名：set

        该接口用于设置当前企业凭据对应的应用。

        代开发和第三方应用不可调用。

        :param fields: 已声明的关键字参数使用蛇形命名，嵌套字典使用微信协议字段名。
        :type fields: Unpack[SetBody]
        :returns: StatusResponse 对象，保留微信返回的业务字段。
        :rtype: StatusResponse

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
        """接口英文名：set_app_migrate_flag

        该接口用于设置历史已授权应用成员敏感信息迁移完成。

        此方法为兼容入口，当前公开文档正文未列出此路由。

        :param fields: 已声明的关键字参数使用蛇形命名，嵌套字典使用微信协议字段名。
        :type fields: Unpack[SetAppMigrateFlagBody]

        自建应用、第三方应用暂不支持此接口。

        :returns: StatusResponse 对象，保留微信返回的业务字段。
        :rtype: StatusResponse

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
        """接口英文名：set_scope

        该接口用于设置授权应用可见范围。

        :param fields: 已声明的关键字参数使用蛇形命名，嵌套字典使用微信协议字段名。
        :type fields: Unpack[SetScopeBody]
        :param access_token: 查询新企业注册状态返回的 contact_sync.access_token。
        :type access_token: str
        :returns: SetScopeResponse 对象，保留微信返回的业务字段。
        :rtype: SetScopeResponse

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
        """接口英文名：set_workbench_data

        该接口用于设置应用在用户工作台展示的数据。

        :param fields: 已声明的关键字参数使用蛇形命名，嵌套字典使用微信协议字段名。
        :type fields: Unpack[SetWorkbenchDataBody]
        :returns: StatusResponse 对象，保留微信返回的业务字段。
        :rtype: StatusResponse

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
        """接口英文名：set_workbench_template

        该接口用于设置应用在工作台展示的模版。

        :param fields: 已声明的关键字参数使用蛇形命名，嵌套字典使用微信协议字段名。
        :type fields: Unpack[SetWorkbenchTemplateBody]
        :returns: StatusResponse 对象，保留微信返回的业务字段。
        :rtype: StatusResponse

        https://developer.work.weixin.qq.com/document/path/92535
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/agent/set_workbench_template",
            json=self._checked_body(SetWorkbenchTemplateBody, fields),
            result_processor=response_parser(StatusResponse),
        )
