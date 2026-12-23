"""小程序短剧授权的数据模型."""

from typing import List, Optional, Union

from pydantic import Field, model_validator

from ....core.models import BaseRequest, BaseResponse, JSONNumber
from ....core.models import StatusResponse as StatusResponse
from ._shared import AuthorizeCopyrightResult
from ._shared import (
    GetAuthorizedObjectsResponse as GetAuthorizedObjectsResponse,
)


class AuthorizeDramaRequest(BaseRequest):
    """增加剧目授权的请求参数.

    Attributes:
        drama_id: 授权的剧目ID。
        authorized: 被授权方小程序id。
        authz_expire_time: 不传或者传0，表示永久有效。
        authorized_app_id: 被授权的小程序 AppID。协议字段为 authorized_appid。
    """

    drama_id: list[int] = Field(min_length=1, description="授权的剧目ID")
    authorized: Optional[str] = Field(None, description="被授权方小程序id")
    authz_expire_time: Optional[int] = Field(0, description="不传或者传0，表示永久有效")
    authorized_app_id: Optional[str] = Field(
        None, alias="authorized_appid", description="被授权的小程序 AppID"
    )

    @model_validator(mode="after")
    def check_recipient(self):
        """检查短剧授权对象.

        Returns:
            通过校验的 AuthorizeDramaRequest 实例。
        """
        if not (self.authorized or self.authorized_app_id):
            raise ValueError("请指定被授权方小程序 AppID")
        if (
            self.authorized
            and self.authorized_app_id
            and self.authorized != self.authorized_app_id
        ):
            raise ValueError("authorized 与 authorized_app_id 必须指向同一小程序")
        return self


AuthorizeDramaParams = AuthorizeDramaRequest


class AuthorizeDramaResponse(BaseResponse):
    """增加剧目授权的响应数据.

    Attributes:
        result: 剧目的授权结果。
    """

    result: Optional[list[AuthorizeCopyrightResult]] = Field(
        None, description="剧目的授权结果"
    )


class DeauthorizeDramaResult(BaseResponse):
    """剧目的解除授权结果条目.

    Attributes:
        drama_id: 授权剧目 id。
        err_code: 该剧目授权时的错误码。协议字段为 errcode。
        err_msg: 该剧目授权时的错误原因。协议字段为 errmsg。
    """

    drama_id: Optional[int] = Field(None, description="授权剧目 id")
    err_code: Optional[Union[int, str]] = Field(
        None, alias="errcode", description="该剧目授权时的错误码"
    )
    err_msg: Optional[Union[JSONNumber, str]] = Field(
        None, alias="errmsg", description="该剧目授权时的错误原因"
    )


class DeauthorizeDramaResponse(BaseResponse):
    """解除剧目授权的响应数据.

    Attributes:
        result: 剧目的解除授权结果。
    """

    result: Optional[list[DeauthorizeDramaResult]] = Field(
        None, description="剧目的解除授权结果"
    )


class GetAuthorizeObjectsObjects(BaseResponse):
    """授权信息条目.

    Attributes:
        drama_id: 授权的剧目ID。
        authorized_app_id: 被授权方小程序id。协议字段为 authorized_appid。
        authorized_time: 授权时间戳。
        authz_expire_time: 授权到期时间戳。
    """

    drama_id: Optional[int] = Field(None, description="授权的剧目ID")
    authorized_app_id: Optional[str] = Field(
        None, alias="authorized_appid", description="被授权方小程序id"
    )
    authorized_time: Optional[int] = Field(None, description="授权时间戳")
    authz_expire_time: Optional[int] = Field(None, description="授权到期时间戳")


class GetAuthorizeObjectsResponse(BaseResponse):
    """查询授权信息的响应数据.

    Attributes:
        total_count: 当前查询条件下的记录总数。
        objects: 授权信息。
    """

    total_count: Optional[int] = Field(None, description="当前查询条件下的记录总数")
    objects: Optional[list[GetAuthorizeObjectsObjects]] = Field(
        None, description="授权信息"
    )


class DeauthorizeDramaRequest(BaseRequest):
    """解除剧目授权的请求参数.

    Attributes:
        drama_id: 解除授权剧目ID。
        authorized_app_id: 被授权方小程序id。协议字段为 authorized_appid。
    """

    drama_id: List[int] = Field(description="解除授权剧目ID。")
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


class GetAuthorizeObjectsRequest(BaseRequest):
    """查询授权信息的请求参数.

    Attributes:
        drama_id: 查询的剧目ID。
        authorized_app_id: 查询的被授权方小程序id。协议字段为 authorized_appid。
        offset: 偏移值，分页请求用。
        limit: 分页大小，默认100，最大值为1000。
    """

    drama_id: Optional[int] = Field(None, description="查询的剧目ID。")
    authorized_app_id: Optional[str] = Field(
        None, alias="authorized_appid", description="查询的被授权方小程序id。"
    )
    offset: Optional[int] = Field(None, description="偏移值，分页请求用。")
    limit: Optional[int] = Field(
        100, le=1000, description="分页大小，默认100，最大值为1000。"
    )
