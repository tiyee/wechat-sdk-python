"""小程序短剧应用授权的数据模型."""

from typing import Optional

from pydantic import Field

from ....core.models import BaseRequest, BaseResponse
from ....core.models import StatusResponse as StatusResponse
from ._shared import (
    GetAuthorizedObjectsResponse as GetAuthorizedObjectsResponse,
)


class GetAuthorizeAppsObjects(BaseResponse):
    """授权信息条目.

    Attributes:
        authorized_app_id: 被授权方小程序id。协议字段为 authorized_appid。
        authorized_time: 授权时间戳。
        authz_expire_time: 授权到期时间戳。
    """

    authorized_app_id: Optional[str] = Field(
        None, alias="authorized_appid", description="被授权方小程序id"
    )
    authorized_time: Optional[int] = Field(None, description="授权时间戳")
    authz_expire_time: Optional[int] = Field(None, description="授权到期时间戳")


class GetAuthorizeAppsResponse(BaseResponse):
    """查询账号授权信息的响应数据.

    Attributes:
        objects: 授权信息。
    """

    objects: Optional[list[GetAuthorizeAppsObjects]] = Field(
        None, description="授权信息"
    )


class AuthorizeAppRequest(BaseRequest):
    """增加账号授权的请求参数.

    Attributes:
        authorized_app_id: 被授权方小程序id。协议字段为 authorized_appid。
        authz_expire_time: 不传或者传0，表示永久有效。
    """

    authorized_app_id: str = Field(
        alias="authorized_appid", description="被授权方小程序id。"
    )
    authz_expire_time: Optional[int] = Field(
        0, description="不传或者传0，表示永久有效。"
    )


class DeauthorizeAppRequest(BaseRequest):
    """解除账号授权的请求参数.

    Attributes:
        authorized_app_id: 被授权方小程序id。协议字段为 authorized_appid。
    """

    authorized_app_id: str = Field(
        alias="authorized_appid", description="被授权方小程序id。"
    )


class GetAuthorizedObjectsRequest(BaseRequest):
    """查询被授权信息的请求参数.

    Attributes:
        authorizer_app_id: 授权方小程序id。协议字段为 authorizer_appid。
        offset: 偏移值，分页请求用。
        limit: 分页大小，默认100，最大值为1000。
    """

    authorizer_app_id: Optional[str] = Field(
        None, alias="authorizer_appid", description="授权方小程序id。"
    )
    offset: Optional[int] = Field(None, description="偏移值，分页请求用。")
    limit: Optional[int] = Field(
        100, le=1000, description="分页大小，默认100，最大值为1000。"
    )
