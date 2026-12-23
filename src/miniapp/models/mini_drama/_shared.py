"""小程序短剧公共字段的数据模型."""

from typing import Optional, Union

from pydantic import Field

from ....core.models import BaseResponse


class GetAuthorizedObjectsObjects(BaseResponse):
    """被授权信息条目.

    Attributes:
        drama_id: 授权的剧目ID。
        authorizer_app_id: 授权方小程序id。协议字段为 authorizer_appid。
        authorized_time: 授权时间戳。
        authz_expire_time: 授权到期时间戳。
    """

    drama_id: Optional[int] = Field(None, description="授权的剧目ID")
    authorizer_app_id: Optional[str] = Field(
        None, alias="authorizer_appid", description="授权方小程序id"
    )
    authorized_time: Optional[int] = Field(None, description="授权时间戳")
    authz_expire_time: Optional[int] = Field(None, description="授权到期时间戳")


class GetAuthorizedObjectsResponse(BaseResponse):
    """已获授权的对象列表.

    Attributes:
        total_count: 当前查询条件下的记录总数。
        objects: 被授权信息。
    """

    total_count: Optional[int] = Field(None, description="当前查询条件下的记录总数")
    objects: Optional[list[GetAuthorizedObjectsObjects]] = Field(
        None, description="被授权信息"
    )


class AuthorizeCopyrightResult(BaseResponse):
    """版权授权处理结果.

    Attributes:
        drama_id: 授权剧目 id。
        err_code: 该剧目授权时的错误码。协议字段为 errcode。
        err_msg: 该剧目授权时的错误原因。协议字段为 errmsg。
    """

    drama_id: Optional[int] = Field(None, description="授权剧目 id")
    err_code: Optional[Union[int, str]] = Field(
        None, alias="errcode", description="该剧目授权时的错误码"
    )
    err_msg: Optional[str] = Field(
        None, alias="errmsg", description="该剧目授权时的错误原因"
    )
