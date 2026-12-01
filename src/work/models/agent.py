from typing import Annotated, Optional

from pydantic import Field
from typing_extensions import Required, TypedDict

from wechat_sdk.core.models import JSONObject, JSONValue
from wechat_sdk.core.models import StatusResponse as StatusResponse


class MigrateCustomizedAppBody(TypedDict, total=False):
    """将自建应用迁至指定代开发模板时的业务凭据。"""

    suite_access_token: Required[str]


class BatchSetWorkbenchDataBody(TypedDict, total=False):
    """批量设置应用在用户工作台展示的数据的 JSON 业务字段。"""

    agent_id: Required[Annotated[JSONValue, Field(alias="agentid")]]
    user_id_list: Required[Annotated[list[JSONValue], Field(alias="userid_list")]]
    data: Required[JSONObject]


class DeleteBody(TypedDict, total=False):
    """删除应用的 JSON 业务字段。"""

    agent_id: Required[Annotated[JSONValue, Field(alias="agentid")]]


class GetAdminListResponse(StatusResponse):
    """获取应用管理员列表的返回字段。"""

    admin: JSONValue = Field(None, description="应用的管理员列表（不包括外部管理员）")


class GetAppMigrateFlagBody(TypedDict, total=False):
    """读取历史已授权应用成员敏感信息迁移状态的 JSON 业务字段。"""

    app_migrate_type: JSONValue


class GetAppMigrateFlagResponse(StatusResponse):
    """读取历史已授权应用成员敏感信息迁移状态的返回字段。"""

    app_migrate_flag: JSONValue = Field(None, description="0-未迁移; 1-迁移完成")


class GetPermissionsResponse(StatusResponse):
    """获取应用权限详情的返回字段。"""

    app_permissions: JSONValue = Field(
        None,
        description="应用的权限列表，应用权限为字符串类型，应用权限对应的字符串描述参考附录",
    )
    app_permissions_ext: JSONValue = Field(
        None,
        description="应用权限的扩展信息，若存在应用权限为二次授权并且有时效时，返回该字段列表",
    )


class GetResponse(StatusResponse):
    """获取指定的应用详情的返回字段。"""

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
    """获取应用在用户工作台展示的数据的 JSON 业务字段。"""

    agent_id: Required[Annotated[JSONValue, Field(alias="agentid")]]
    user_id: Required[Annotated[JSONValue, Field(alias="userid")]]


class GetWorkbenchTemplateBody(TypedDict, total=False):
    """获取应用在工作台展示的模版的 JSON 业务字段。"""

    agent_id: Required[Annotated[JSONValue, Field(alias="agentid")]]


class GetWorkbenchTemplateResponse(StatusResponse):
    """获取应用在工作台展示的模版的返回字段。"""

    type: JSONValue = Field(None, description="type")
    image: JSONValue = Field(None, description="image")
    replace_user_data: JSONValue = Field(None, description="replace_user_data")


class ListGroupResponse(StatusResponse):
    """获取企业应用分组列表的返回字段。"""

    group_list: JSONValue = Field(
        None,
        alias="grouplist",
        description="所有应用分组列表，当grouplist size为0时，删除所有分组",
    )


class ListResponse(StatusResponse):
    """获取access_token对应的应用列表的返回字段。"""

    agent_list: JSONValue = Field(
        None, alias="agentlist", description="当前凭证可访问的应用列表"
    )


class ReplaceGroupBody(TypedDict, total=False):
    """批量设置分组的 JSON 业务字段。"""

    reset: JSONValue
    group_list: Annotated[list[JSONValue], Field(alias="grouplist")]


class SetAppMigrateFlagBody(TypedDict, total=False):
    """设置历史已授权应用成员敏感信息迁移完成的 JSON 业务字段。"""

    app_migrate_type: JSONValue


class SetBody(TypedDict, total=False):
    """设置应用的 JSON 业务字段。"""

    agent_id: Required[Annotated[JSONValue, Field(alias="agentid")]]
    report_location_flag: JSONValue
    logo_media_id: Annotated[JSONValue, Field(alias="logo_mediaid")]
    name: JSONValue
    description: JSONValue
    redirect_domain: JSONValue
    is_report_enter: Annotated[JSONValue, Field(alias="isreportenter")]
    home_url: JSONValue
    group_id: Annotated[JSONValue, Field(alias="groupid")]
    order: JSONValue


class SetScopeBody(TypedDict, total=False):
    """设置授权应用可见范围的 JSON 业务字段。"""

    agent_id: Required[Annotated[JSONValue, Field(alias="agentid")]]
    allow_user: list[JSONValue]
    allow_party: list[JSONValue]
    allow_tag: list[JSONValue]


class SetScopeResponse(StatusResponse):
    """设置授权应用可见范围的返回字段。"""

    invalid_user: JSONValue = Field(
        None, alias="invaliduser", description="非法成员列表"
    )
    invalid_party: JSONValue = Field(
        None, alias="invalidparty", description="非法部门列表"
    )
    invalid_tag: JSONValue = Field(None, alias="invalidtag", description="非法标签列表")


class SetWorkbenchDataBody(TypedDict, total=False):
    """设置应用在用户工作台展示的数据的 JSON 业务字段。"""

    agent_id: Required[Annotated[JSONValue, Field(alias="agentid")]]
    user_id: Required[Annotated[JSONValue, Field(alias="userid")]]
    type: Required[JSONValue]
    key_data: Annotated[JSONObject, Field(alias="keydata")]


class SetWorkbenchTemplateBody(TypedDict, total=False):
    """设置应用在工作台展示的模版的 JSON 业务字段。"""

    agent_id: Required[Annotated[JSONValue, Field(alias="agentid")]]
    type: Required[JSONValue]
    image: JSONObject
    replace_user_data: JSONValue


class GetWorkbenchDataResponse(StatusResponse):
    """成员工作台展示的数据。"""

    data: Optional[JSONObject] = Field(None, description="成员工作台展示的数据")
