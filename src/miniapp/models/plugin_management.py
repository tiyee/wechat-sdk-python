"""小程序插件管理的数据模型."""

from typing import Literal, Optional

from pydantic import Field, model_validator

from ...core.models import BaseRequest, BaseResponse
from ...core.models import StatusResponse as StatusResponse


class ManagePluginPluginList(BaseResponse):
    """插件列表中的插件信息.

    Attributes:
        app_id: 插件 appId。协议字段为 appid。
        status: 插件状态。1表示申请中；2表示申请通过；3表示被拒绝；4表示申请已超时。
        nickname: 插件昵称。
        head_img_url: 插件头像。协议字段为 headimgurl。
    """

    app_id: Optional[str] = Field(None, alias="appid", description="插件 appId")
    status: Optional[int] = Field(
        None,
        description="插件状态。1表示申请中；2表示申请通过；3表示被拒绝；4表示申请已超时",
    )
    nickname: Optional[str] = Field(None, description="插件昵称")
    head_img_url: Optional[str] = Field(
        None, alias="headimgurl", description="插件头像"
    )


class ManagePluginResponse(BaseResponse):
    """管理小程序使用的插件的响应数据.

    Attributes:
        plugin_list: 申请或使用中的插件信息列表，当 action == 'list' 时返回。
    """

    plugin_list: Optional[list[ManagePluginPluginList]] = Field(
        None, description="申请或使用中的插件信息列表，当 action == 'list' 时返回"
    )


class ManagePluginApplicationApplyListCategories(BaseResponse):
    """使用者的类目条目.

    Attributes:
        first: 一级类目名称。
        second: 二级类目名称。
    """

    first: Optional[str] = Field(None, description="一级类目名称")
    second: Optional[str] = Field(None, description="二级类目名称")


class ManagePluginApplicationApplyList(BaseResponse):
    """插件使用方条目.

    Attributes:
        app_id: 使用者的appid。
        status: 插件状态。
        nickname: 使用者的昵称。
        head_img_url: 使用者的头像。协议字段为 headimgurl。
        reason: 使用者的申请说明。
        apply_url: 使用者的小程序码。
        create_time: 使用者的申请时间。
        categories: 使用者的类目。
    """

    app_id: Optional[str] = Field(None, alias="appid", description="使用者的appid")
    status: Optional[int] = Field(None, description="插件状态")
    nickname: Optional[str] = Field(None, description="使用者的昵称")
    head_img_url: Optional[str] = Field(
        None, alias="headimgurl", description="使用者的头像"
    )
    reason: Optional[str] = Field(None, description="使用者的申请说明")
    apply_url: Optional[str] = Field(None, description="使用者的小程序码")
    create_time: Optional[str] = Field(None, description="使用者的申请时间")
    categories: Optional[list[ManagePluginApplicationApplyListCategories]] = Field(
        None, description="使用者的类目"
    )


class ManagePluginApplicationResponse(BaseResponse):
    """处理其他小程序使用插件的申请的响应数据.

    Attributes:
        apply_list: 插件使用方列表，action为"dev_apply_list"时返回。
    """

    apply_list: Optional[list[ManagePluginApplicationApplyList]] = Field(
        None, description='插件使用方列表，action为"dev_apply_list"时返回'
    )


class ManagePluginRequest(BaseRequest):
    """管理小程序使用的插件的请求参数.

    Attributes:
        action: action可取值为"list"、"apply"、 "unbind"、"update"。
        plugin_app_id: 插件的 appid。协议字段为 plugin_appid。
        reason: 当action是"apply"时必填，申请原因。
        user_version: 当action是"update"时使用。
    """

    action: Literal["list", "apply", "unbind", "update"] = Field(
        description='action可取值为"list"、"apply"、 "unbind"、"update"。'
    )
    plugin_app_id: Optional[str] = Field(
        None, alias="plugin_appid", description="插件的 appid。"
    )
    reason: Optional[str] = Field(
        None, description='当action是"apply"时必填，申请原因。'
    )
    user_version: Optional[str] = Field(None, description='当action是"update"时使用。')

    @model_validator(mode="after")
    def validate_action_fields(self):
        """校验插件操作所需的字段.

        Returns:
            通过校验的 ManagePluginRequest 实例。
        """
        if self.action != "list" and not self.plugin_app_id:
            raise ValueError("plugin_appid is required for this action")
        if self.action == "apply" and not self.reason:
            raise ValueError("reason is required for apply")
        return self


class ManagePluginApplicationRequest(BaseRequest):
    """处理其他小程序使用插件的申请的请求参数.

    Attributes:
        action: 插件申请管理操作。
        app_id: action为"dev_agree"时填写，使用者的 appid，同意申请时填写。
        page: action为"dev_apply_list"时填写，要拉取第几页的数据。
        num: action为"dev_apply_list"时填写，每页的记录数。
        reason: action为"dev_refuse"时填写，拒绝理由。
    """

    action: str = Field(description="插件申请管理操作。")
    app_id: Optional[str] = Field(
        None,
        alias="appid",
        description='action为"dev_agree"时填写，使用者的 appid，同意申请时填写。',
    )
    page: Optional[int] = Field(
        None, description='action为"dev_apply_list"时填写，要拉取第几页的数据。'
    )
    num: Optional[int] = Field(
        None, description='action为"dev_apply_list"时填写，每页的记录数。'
    )
    reason: Optional[str] = Field(
        None, description='action为"dev_refuse"时填写，拒绝理由。'
    )
