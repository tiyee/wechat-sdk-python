from typing import Literal, Optional

from pydantic import Field, model_validator

from wechat_sdk.core.models import BaseRequest, BaseResponse
from wechat_sdk.core.models import StatusResponse as StatusResponse


class ManagePluginPluginList(BaseResponse):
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
    plugin_list: Optional[list[ManagePluginPluginList]] = Field(
        None, description="申请或使用中的插件信息列表，当 action == 'list' 时返回"
    )


class ManagePluginApplicationApplyListCategories(BaseResponse):
    first: Optional[str] = Field(None, description="一级类目名称")
    second: Optional[str] = Field(None, description="二级类目名称")


class ManagePluginApplicationApplyList(BaseResponse):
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
    apply_list: Optional[list[ManagePluginApplicationApplyList]] = Field(
        None, description='插件使用方列表，action为"dev_apply_list"时返回'
    )


class ManagePluginRequest(BaseRequest):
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
        if self.action != "list" and not self.plugin_app_id:
            raise ValueError("plugin_appid is required for this action")
        if self.action == "apply" and not self.reason:
            raise ValueError("reason is required for apply")
        return self


class ManagePluginApplicationRequest(BaseRequest):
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
