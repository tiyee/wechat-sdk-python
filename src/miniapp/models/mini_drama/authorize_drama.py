from typing import List, Optional, Union

from pydantic import Field, model_validator

from wechat_sdk.core.models import BaseRequest, BaseResponse, JSONNumber
from wechat_sdk.core.models import StatusResponse as StatusResponse
from wechat_sdk.miniapp.models.mini_drama._shared import AuthorizeCopyrightResult
from wechat_sdk.miniapp.models.mini_drama._shared import (
    GetAuthorizedObjectsResponse as GetAuthorizedObjectsResponse,
)


class AuthorizeDramaRequest(BaseRequest):
    drama_id: list[int] = Field(min_length=1, description="授权的剧目ID")
    authorized: Optional[str] = Field(None, description="被授权方小程序id")
    authz_expire_time: Optional[int] = Field(0, description="不传或者传0，表示永久有效")
    authorized_app_id: Optional[str] = Field(
        None, alias="authorized_appid", description="被授权的小程序 AppID"
    )

    @model_validator(mode="after")
    def check_recipient(self):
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
    result: Optional[list[AuthorizeCopyrightResult]] = Field(
        None, description="剧目的授权结果"
    )


class DeauthorizeDramaResult(BaseResponse):
    drama_id: Optional[int] = Field(None, description="授权剧目 id")
    err_code: Optional[Union[int, str]] = Field(
        None, alias="errcode", description="该剧目授权时的错误码"
    )
    err_msg: Optional[Union[JSONNumber, str]] = Field(
        None, alias="errmsg", description="该剧目授权时的错误原因"
    )


class DeauthorizeDramaResponse(BaseResponse):
    result: Optional[list[DeauthorizeDramaResult]] = Field(
        None, description="剧目的解除授权结果"
    )


class GetAuthorizeObjectsObjects(BaseResponse):
    drama_id: Optional[int] = Field(None, description="授权的剧目ID")
    authorized_app_id: Optional[str] = Field(
        None, alias="authorized_appid", description="被授权方小程序id"
    )
    authorized_time: Optional[int] = Field(None, description="授权时间戳")
    authz_expire_time: Optional[int] = Field(None, description="授权到期时间戳")


class GetAuthorizeObjectsResponse(BaseResponse):
    total_count: Optional[int] = Field(None, description="当前查询条件下的记录总数")
    objects: Optional[list[GetAuthorizeObjectsObjects]] = Field(
        None, description="授权信息"
    )


class DeauthorizeDramaRequest(BaseRequest):
    drama_id: List[int] = Field(description="解除授权剧目ID。")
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


class GetAuthorizeObjectsRequest(BaseRequest):
    drama_id: Optional[int] = Field(None, description="查询的剧目ID。")
    authorized_app_id: Optional[str] = Field(
        None, alias="authorized_appid", description="查询的被授权方小程序id。"
    )
    offset: Optional[int] = Field(None, description="偏移值，分页请求用。")
    limit: Optional[int] = Field(
        100, le=1000, description="分页大小，默认100，最大值为1000。"
    )
