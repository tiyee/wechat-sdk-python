"""企业微信应用管理的数据模型."""

from typing import Annotated, Optional

from pydantic import Field
from typing_extensions import Required, TypedDict

from ...core.models import JSONObject, JSONValue
from ...core.models import StatusResponse as StatusResponse


class MigrateCustomizedAppBody(TypedDict, total=False):
    """将自建应用迁至指定代开发模板时的业务凭据.

    Attributes:
        suite_access_token: 应用访问凭据。
    """

    suite_access_token: Required[str]


class BatchSetWorkbenchDataBody(TypedDict, total=False):
    """批量设置应用在用户工作台展示的数据的 JSON 业务字段.

    Attributes:
        agent_id: 企业应用 ID。协议字段为 agentid。
        user_id_list: 用户 ID 列表。协议字段为 userid_list。
        data: 业务数据。
    """

    agent_id: Required[Annotated[int, Field(alias="agentid")]]
    user_id_list: Required[Annotated[list[str], Field(alias="userid_list")]]
    data: Required[JSONObject]


class DeleteBody(TypedDict, total=False):
    """删除应用的 JSON 业务字段.

    Attributes:
        agent_id: 企业应用 ID。协议字段为 agentid。
    """

    agent_id: Required[Annotated[int, Field(alias="agentid")]]


class GetAdminListResponse(StatusResponse):
    """获取应用管理员列表的返回字段.

    Attributes:
        admin: 应用的管理员列表（不包括外部管理员）。
    """

    admin: JSONValue = Field(None, description="应用的管理员列表（不包括外部管理员）")


class GetAppMigrateFlagBody(TypedDict, total=False):
    """读取历史已授权应用成员敏感信息迁移状态的 JSON 业务字段.

    Attributes:
        app_migrate_type: 应用迁移类型。
    """

    app_migrate_type: int


class GetAppMigrateFlagResponse(StatusResponse):
    """读取历史已授权应用成员敏感信息迁移状态的返回字段.

    Attributes:
        app_migrate_flag: 0-未迁移; 1-迁移完成。
    """

    app_migrate_flag: JSONValue = Field(None, description="0-未迁移; 1-迁移完成")


class GetPermissionsResponse(StatusResponse):
    """获取应用权限详情的返回字段.

    Attributes:
        app_permissions: 应用的权限列表，应用权限为字符串类型，应用权限对应的字符串描述参考附录。
        app_permissions_ext: 应用权限的扩展信息，若存在应用权限为二次授权并且有时效时，返回该字段列表。
    """

    app_permissions: JSONValue = Field(
        None,
        description="应用的权限列表，应用权限为字符串类型，应用权限对应的字符串描述参考附录",
    )
    app_permissions_ext: JSONValue = Field(
        None,
        description="应用权限的扩展信息，若存在应用权限为二次授权并且有时效时，返回该字段列表",
    )


class GetResponse(StatusResponse):
    """获取指定的应用详情的返回字段.

    Attributes:
        agent_id: 企业应用id。协议字段为 agentid。
        name: 企业应用名称。
        square_logo_url: 企业应用方形头像。
        description: 企业应用详情。
        allow_user_infos: 企业应用可见范围（人员），其中包括userid。协议字段为 allow_userinfos。
        allow_partys: 企业应用可见范围（部门）。
        allow_tags: 企业应用可见范围（标签）。
        close: 企业应用是否被停用。
        redirect_domain: 企业应用可信域名。
        report_location_flag: 企业应用是否打开地理位置上报 0：不上报。
        is_report_enter: 是否上报用户进入应用事件。协议字段为 isreportenter。
        home_url: 应用主页url。
        customized_publish_status: 代开发自建应用返回该字段，表示代开发发布状态。
    """

    agent_id: JSONValue = Field(None, alias="agentid", description="企业应用id")
    name: JSONValue = Field(None, description="企业应用名称")
    square_logo_url: JSONValue = Field(None, description="企业应用方形头像")
    description: JSONValue = Field(None, description="企业应用详情")
    allow_user_infos: JSONValue = Field(
        None,
        alias="allow_userinfos",
        description="企业应用可见范围（人员），其中包括userid",
    )
    allow_partys: JSONValue = Field(None, description="企业应用可见范围（部门）")
    allow_tags: JSONValue = Field(None, description="企业应用可见范围（标签）")
    close: JSONValue = Field(None, description="企业应用是否被停用")
    redirect_domain: JSONValue = Field(None, description="企业应用可信域名")
    report_location_flag: JSONValue = Field(
        None, description="企业应用是否打开地理位置上报 0：不上报"
    )
    is_report_enter: JSONValue = Field(
        None, alias="isreportenter", description="是否上报用户进入应用事件"
    )
    home_url: JSONValue = Field(None, description="应用主页url")
    customized_publish_status: JSONValue = Field(
        None, description="代开发自建应用返回该字段，表示代开发发布状态"
    )


class GetWorkbenchDataBody(TypedDict, total=False):
    """获取应用在用户工作台展示的数据的 JSON 业务字段.

    Attributes:
        agent_id: 企业应用 ID。协议字段为 agentid。
        user_id: 用户 ID。协议字段为 userid。
    """

    agent_id: Required[Annotated[int, Field(alias="agentid")]]
    user_id: Required[Annotated[str, Field(alias="userid")]]


class GetWorkbenchTemplateBody(TypedDict, total=False):
    """获取应用在工作台展示的模版的 JSON 业务字段.

    Attributes:
        agent_id: 企业应用 ID。协议字段为 agentid。
    """

    agent_id: Required[Annotated[int, Field(alias="agentid")]]


class GetWorkbenchTemplateResponse(StatusResponse):
    """获取应用在工作台展示的模版的返回字段.

    Attributes:
        type: 类型。
        image: 图片。
        replace_user_data: 是否替换用户数据。
    """

    type: JSONValue = Field(None, description="type")
    image: JSONValue = Field(None, description="image")
    replace_user_data: JSONValue = Field(None, description="replace_user_data")


class ListGroupResponse(StatusResponse):
    """获取企业应用分组列表的返回字段.

    Attributes:
        group_list: 所有应用分组列表，当grouplist size为0时，删除所有分组。
    """

    group_list: JSONValue = Field(
        None,
        alias="grouplist",
        description="所有应用分组列表，当grouplist size为0时，删除所有分组",
    )


class ListResponse(StatusResponse):
    """获取access_token对应的应用列表的返回字段.

    Attributes:
        agent_list: 当前凭证可访问的应用列表。协议字段为 agentlist。
    """

    agent_list: JSONValue = Field(
        None, alias="agentlist", description="当前凭证可访问的应用列表"
    )


class ReplaceGroupBody(TypedDict, total=False):
    """批量设置分组的 JSON 业务字段.

    Attributes:
        reset: 是否重置。
        group_list: 分组列表。协议字段为 grouplist。
    """

    reset: bool
    group_list: Annotated[list[JSONObject], Field(alias="grouplist")]


class SetAppMigrateFlagBody(TypedDict, total=False):
    """设置历史已授权应用成员敏感信息迁移完成的 JSON 业务字段.

    Attributes:
        app_migrate_type: 应用迁移类型。
    """

    app_migrate_type: int


class SetBody(TypedDict, total=False):
    """设置应用的 JSON 业务字段.

    Attributes:
        agent_id: 企业应用 ID。协议字段为 agentid。
        report_location_flag: 位置上报标志。
        logo_media_id: 标志图片素材 ID。协议字段为 logo_mediaid。
        name: 名称。
        description: 描述。
        redirect_domain: 跳转域名。
        is_report_enter: 是否上报进入事件。协议字段为 isreportenter。
        home_url: 首页地址。
        group_id: 分组 ID。协议字段为 groupid。
        order: 顺序。
    """

    agent_id: Required[Annotated[int, Field(alias="agentid")]]
    report_location_flag: int
    logo_media_id: Annotated[str, Field(alias="logo_mediaid")]
    name: str
    description: str
    redirect_domain: str
    is_report_enter: Annotated[int, Field(alias="isreportenter")]
    home_url: str
    group_id: Annotated[int, Field(alias="groupid")]
    order: int


class SetScopeBody(TypedDict, total=False):
    """设置授权应用可见范围的 JSON 业务字段.

    Attributes:
        agent_id: 企业应用 ID。协议字段为 agentid。
        allow_user: 允许的用户。
        allow_party: 允许的部门。
        allow_tag: 允许的标签。
    """

    agent_id: Required[Annotated[int, Field(alias="agentid")]]
    allow_user: list[str]
    allow_party: list[int]
    allow_tag: list[int]


class SetScopeResponse(StatusResponse):
    """设置授权应用可见范围的返回字段.

    Attributes:
        invalid_user: 非法成员列表。协议字段为 invaliduser。
        invalid_party: 非法部门列表。协议字段为 invalidparty。
        invalid_tag: 非法标签列表。协议字段为 invalidtag。
    """

    invalid_user: JSONValue = Field(
        None, alias="invaliduser", description="非法成员列表"
    )
    invalid_party: JSONValue = Field(
        None, alias="invalidparty", description="非法部门列表"
    )
    invalid_tag: JSONValue = Field(None, alias="invalidtag", description="非法标签列表")


class SetWorkbenchDataBody(TypedDict, total=False):
    """设置应用在用户工作台展示的数据的 JSON 业务字段.

    Attributes:
        agent_id: 企业应用 ID。协议字段为 agentid。
        user_id: 用户 ID。协议字段为 userid。
        type: 类型。
        key_data: 关键数据。协议字段为 keydata。
    """

    agent_id: Required[Annotated[int, Field(alias="agentid")]]
    user_id: Required[Annotated[str, Field(alias="userid")]]
    type: Required[str]
    key_data: Annotated[JSONObject, Field(alias="keydata")]


class SetWorkbenchTemplateBody(TypedDict, total=False):
    """设置应用在工作台展示的模版的 JSON 业务字段.

    Attributes:
        agent_id: 企业应用 ID。协议字段为 agentid。
        type: 类型。
        image: 图片。
        replace_user_data: 是否替换用户数据。
    """

    agent_id: Required[Annotated[int, Field(alias="agentid")]]
    type: Required[str]
    image: JSONObject
    replace_user_data: bool


class GetWorkbenchDataResponse(StatusResponse):
    """成员工作台展示的数据.

    Attributes:
        data: 成员工作台展示的数据。
    """

    data: Optional[JSONObject] = Field(None, description="成员工作台展示的数据")
