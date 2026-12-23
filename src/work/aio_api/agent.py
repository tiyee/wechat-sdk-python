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

        data 须包含 type 和对应的同名内容对象。

        Args:
            **fields (Unpack[BatchSetWorkbenchDataBody]): BatchSetWorkbenchDataBody 定义的关键字参数。
                agent_id: 必填。企业应用标识，协议字段 agentid。
                user_id_list: 必填。需要设置的用户userid列表，最多1000个，协议字段 userid_list。
                data: 必填。工作台数据。须设置 type 和对应的同名内容对象。须含 type。

        Returns:
            StatusResponse: 微信返回的操作状态，包含错误码和状态说明。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。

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
            **fields (Unpack[MigrateCustomizedAppBody]): MigrateCustomizedAppBody 定义的关键字参数。
                suite_access_token: 必填。代开发应用模版接口调用凭证，获取方法与第三方应用凭证相同。

        Returns:
            StatusResponse: 微信返回的操作状态，包含错误码和状态说明。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。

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
            **fields (Unpack[DeleteBody]): DeleteBody 定义的关键字参数。
                agent_id: 必填。企业应用标识，协议字段 agentid。

        Returns:
            StatusResponse: 微信返回的操作状态，包含错误码和状态说明。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。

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

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。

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

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。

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
            **fields (Unpack[GetAppMigrateFlagBody]): GetAppMigrateFlagBody 定义的关键字参数。除必填项和注明条件的字段外均可省略。
                app_migrate_type: 应用迁移类型。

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

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。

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
            **fields (Unpack[GetWorkbenchDataBody]): GetWorkbenchDataBody 定义的关键字参数。
                agent_id: 必填。企业应用标识，协议字段 agentid。
                user_id: 必填。成员标识，协议字段 userid。

        Returns:
            GetWorkbenchDataResponse: 包含 data。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。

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
            **fields (Unpack[GetWorkbenchTemplateBody]): GetWorkbenchTemplateBody 定义的关键字参数。
                agent_id: 必填。企业应用标识，协议字段 agentid。

        Returns:
            GetWorkbenchTemplateResponse: 包含 type、image、replace_user_data。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。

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

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。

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

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。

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
            **fields (Unpack[MigrateCustomizedAppBody]): MigrateCustomizedAppBody 定义的关键字参数。
                suite_access_token: 必填。代开发应用模版接口调用凭证，获取方法与第三方应用凭证相同。

        Returns:
            StatusResponse: 微信返回的操作状态，包含错误码和状态说明。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。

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

        未指定 reset=True 时，须提供 group_list。

        Args:
            **fields (Unpack[ReplaceGroupBody]): ReplaceGroupBody 定义的关键字参数。除必填项和注明条件的字段外均可省略。
                reset: 传 True 恢复默认分组排序，传 False 或省略时须提供 group_list。
                group_list: 完整的应用分组列表。传空列表删除所有分组，协议字段 grouplist。

        Returns:
            StatusResponse: 微信返回的操作状态，包含错误码和状态说明。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。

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
            **fields (Unpack[SetBody]): SetBody 定义的关键字参数。除必填项和注明条件的字段外均可省略。
                agent_id: 必填。企业应用标识，协议字段 agentid。
                report_location_flag: 0 不上报地理位置，1 在进入会话时上报。
                logo_media_id: 企业应用头像的mediaid，通过接口上传图片获得mediaid，上传后会自动裁剪成方形和圆形两个头像，
                    协议字段 logo_mediaid。
                name: 企业应用名称，长度不超过32个utf8字符。
                description: 企业应用详情，长度为4至120个utf8字符。
                redirect_domain: 企业应用可信域名。注意：域名需通过所有权校验，否则jssdk功能将受限，此时返回。
                is_report_enter: 是否上报用户进入应用事件。0：不接收；1：接收，协议字段 isreportenter。
                home_url: 应用主页url。url必须以http或者https开头（为了提高安全性，建议使用https）。
                group_id: 应用所在分组的标识，协议字段 groupid。
                order: 应用在分组中的排序值。

        Returns:
            StatusResponse: 微信返回的操作状态，包含错误码和状态说明。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。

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
            **fields (Unpack[SetAppMigrateFlagBody]): SetAppMigrateFlagBody 定义的关键字参数。除必填项和注明条件的字段外均可省略。
                app_migrate_type: 应用迁移类型。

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

        传入注册时取得的通讯录同步临时凭据。

        Args:
            access_token (str): 查询新企业注册状态返回的 contact_sync.access_token。
            **fields (Unpack[SetScopeBody]): SetScopeBody 定义的关键字参数。除必填项和注明条件的字段外均可省略。
                agent_id: 必填。企业应用标识，协议字段 agentid。
                allow_user: 应用可见范围（成员）若未填该字段，则清空可见范围中成员列表。
                allow_party: 应用可见范围（部门）若未填该字段，则清空可见范围中部门列表。
                allow_tag: 应用可见范围（标签）若未填该字段，则清空可见范围中标签列表。

        Returns:
            SetScopeResponse: 包含 invalid_user、invalid_party、invalid_tag。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。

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

        须提供 type 对应的内容，keydata 类型使用 key_data。

        Args:
            **fields (Unpack[SetWorkbenchDataBody]): SetWorkbenchDataBody 定义的关键字参数。除必填项和注明条件的字段外均可省略。
                agent_id: 必填。企业应用标识，协议字段 agentid。
                user_id: 必填。成员标识，协议字段 userid。
                type: 必填。目前支持 "keydata"、 "image"、 "list" 、"webview"。
                key_data: type 为 "keydata" 时必填，协议字段 keydata。须含 items。
                image: type 为 "image" 时必填。展示图片及跳转目标。须含 url。
                list: type 为 "list" 时必填。展示列表及各行的跳转目标。须含 items。
                webview: type 为 "webview" 时必填。展示网页及点击行为。须含 url。

        Returns:
            StatusResponse: 微信返回的操作状态，包含错误码和状态说明。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。

        Notes:
            https://developer.work.weixin.qq.com/document/path/92535
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/agent/set_workbench_data",
            json=self._checked_body(SetWorkbenchDataBody, fields, content_key="type"),
            result_processor=response_parser(StatusResponse),
        )

    async def set_workbench_template(
        self, **fields: Unpack[SetWorkbenchTemplateBody]
    ) -> StatusResponse:
        """接口英文名：set_workbench_template.

        该接口用于设置应用在工作台展示的模版。

        Args:
            **fields (Unpack[SetWorkbenchTemplateBody]): SetWorkbenchTemplateBody 定义的关键字参数。除必填项和注明条件的字段外均可省略。
                agent_id: 必填。企业应用标识，协议字段 agentid。
                type: 必填。模板类型。传 "normal" 恢复普通展示模式。
                key_data: type 为 "keydata" 时的默认关键数据，协议字段 keydata。须含 items。
                image: type 为 "image" 时的默认图片和跳转链接。须含 url。
                list: type 为 "list" 时的默认展示列表。须含 items。
                webview: type 为 "webview" 时的默认展示网页。须含 url。
                replace_user_data: 传 True 覆盖所有成员的工作台数据，默认 False。

        Returns:
            StatusResponse: 微信返回的操作状态，包含错误码和状态说明。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。

        Notes:
            https://developer.work.weixin.qq.com/document/path/92535
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/agent/set_workbench_template",
            json=self._checked_body(SetWorkbenchTemplateBody, fields),
            result_processor=response_parser(StatusResponse),
        )
