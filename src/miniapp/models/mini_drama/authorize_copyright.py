from typing import List, Optional

from pydantic import Field

from wechat_sdk.core.models import BaseRequest, BaseResponse
from wechat_sdk.core.models import StatusResponse as StatusResponse
from wechat_sdk.miniapp.models.mini_drama._shared import AuthorizeCopyrightResult


class AuthorizeCopyrightResponse(BaseResponse):
    result: Optional[list[AuthorizeCopyrightResult]] = Field(
        None, description="授权的结果"
    )


class DeauthorizeCopyrightResponse(BaseResponse):
    result: Optional[list[AuthorizeCopyrightResult]] = Field(
        None, description="解除授权的结果"
    )


class GetCopyrightAuthorizationListList(BaseResponse):
    authorizer_app_id: Optional[str] = Field(
        None, alias="authorizer_appid", description="授权方小程序 id"
    )
    authorization_type: Optional[int] = Field(None, description="授权类型")
    authorized_app_id: Optional[str] = Field(
        None, alias="authorized_appid", description="被授权方小程序 id"
    )
    authorized_subject_cert_no: Optional[str] = Field(
        None, description="被授权方主体证件号"
    )
    drama_id: Optional[int] = Field(None, description="授权剧目 id")
    authorized_time: Optional[int] = Field(None, description="授权时间戳")
    expire_time: Optional[int] = Field(
        None, description="授权到期时间戳，0 表示长期有效"
    )


class GetCopyrightAuthorizationListResponse(BaseResponse):
    list: Optional[List[GetCopyrightAuthorizationListList]] = Field(
        None, description="授权信息"
    )
    total_count: Optional[int] = Field(None, description="总数")


class GetCopyrightAuthorizedListResponse(BaseResponse):
    list: Optional[List[GetCopyrightAuthorizationListList]] = Field(
        None, description="被授权信息"
    )
    total_count: Optional[int] = Field(None, description="总数")


class AuthorizeCopyrightRequest(BaseRequest):
    authorization_type: int = Field(
        description="授权类型：1. 授权给主体；2. 授权给小程序。"
    )
    authorized_app_id: Optional[str] = Field(
        None,
        alias="authorized_appid",
        description="被授权方小程序id，INLINECODE_2 为 2 时必填。",
    )
    authorized_subject_cert_no: Optional[str] = Field(
        None,
        description="被授权方主体证件号，必须为统一社会信用代码，INLINECODE_3 为 1 时必填。",
    )
    drama_ids: Optional[List[int]] = Field(
        None, max_length=100, description="要授权的受版权保护的剧目 id，最多 100 个。"
    )
    expire_time: Optional[int] = Field(0, description="不传或者传 0，表示永久有效。")


class DeauthorizeCopyrightRequest(BaseRequest):
    authorization_type: int = Field(
        description="被授权方授权类型：1. 主体；2. 小程序。"
    )
    authorized_app_id: Optional[str] = Field(
        None,
        alias="authorized_appid",
        description="被授权方小程序id，INLINECODE_2 为 2 时必填。",
    )
    authorized_subject_cert_no: Optional[str] = Field(
        None,
        description="被授权方主体证件号，必须为统一社会信用代码，INLINECODE_3 为 1 时必填。",
    )
    drama_ids: Optional[List[int]] = Field(
        None,
        max_length=100,
        description="要解除授权的受版权保护的剧目 id，最多 100 个。",
    )


class GetCopyrightAuthorizationListRequest(BaseRequest):
    authorization_type: Optional[int] = Field(
        0,
        description="授权类型：1. 授权给主体；2. 授权给小程序。不填默认值为 0，表示查询全部。",
    )
    authorized_app_id: Optional[str] = Field(
        None,
        alias="authorized_appid",
        description="被授权方小程序id，authorization_type 为 2 时必填。",
    )
    authorized_subject_cert_no: Optional[str] = Field(
        None,
        description="被授权方主体证件号，必须为统一社会信用代码，authorization_type 为 1 时必填。",
    )
    drama_id: Optional[int] = Field(None, description="授权剧目 id。")
    offset: Optional[int] = Field(None, description="偏移值，分页请求用。")
    limit: Optional[int] = Field(
        100, le=1000, description="分页大小，默认 100，最大值为 1000。"
    )


class GetCopyrightAuthorizedListRequest(BaseRequest):
    authorizer_app_id: Optional[str] = Field(
        None, alias="authorizer_appid", description="授权方小程序id，不填表示查全部。"
    )
    offset: Optional[int] = Field(None, description="偏移值，分页请求用。")
    limit: Optional[int] = Field(
        100, le=1000, description="分页大小，默认 100，最大值为 1000。"
    )
