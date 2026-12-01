from typing import Optional

from pydantic import Field

from wechat_sdk.core.models import BaseRequest, BaseResponse
from wechat_sdk.core.models import StatusResponse as StatusResponse
from wechat_sdk.miniapp.models.mini_drama._shared import (
    GetAuthorizedObjectsResponse as GetAuthorizedObjectsResponse,
)


class GetAuthorizeAppsObjects(BaseResponse):
    authorized_app_id: Optional[str] = Field(
        None, alias="authorized_appid", description="被授权方小程序id"
    )
    authorized_time: Optional[int] = Field(None, description="授权时间戳")
    authz_expire_time: Optional[int] = Field(None, description="授权到期时间戳")


class GetAuthorizeAppsResponse(BaseResponse):
    objects: Optional[list[GetAuthorizeAppsObjects]] = Field(
        None, description="授权信息"
    )


class AuthorizeAppRequest(BaseRequest):
    authorized_app_id: str = Field(
        alias="authorized_appid", description="被授权方小程序id。"
    )
    authz_expire_time: Optional[int] = Field(
        0, description="不传或者传0，表示永久有效。"
    )


class DeauthorizeAppRequest(BaseRequest):
    authorized_app_id: str = Field(
        alias="authorized_appid", description="被授权方小程序id。"
    )


class GetAuthorizedObjectsRequest(BaseRequest):
    authorizer_app_id: Optional[str] = Field(
        None, alias="authorizer_appid", description="授权方小程序id。"
    )
    offset: Optional[int] = Field(None, description="偏移值，分页请求用。")
    limit: Optional[int] = Field(
        100, le=1000, description="分页大小，默认100，最大值为1000。"
    )
