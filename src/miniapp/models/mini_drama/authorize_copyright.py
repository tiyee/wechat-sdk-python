"""小程序短剧版权授权的数据模型."""

from typing import List, Optional

from pydantic import Field

from ....core.models import BaseRequest, BaseResponse
from ....core.models import StatusResponse as StatusResponse
from ._shared import AuthorizeCopyrightResult


class AuthorizeCopyrightResponse(BaseResponse):
    """增加版权授权的响应数据.

    Attributes:
        result: 授权的结果。
    """

    result: Optional[list[AuthorizeCopyrightResult]] = Field(
        None, description="授权的结果"
    )


class DeauthorizeCopyrightResponse(BaseResponse):
    """解除版权授权的响应数据.

    Attributes:
        result: 解除授权的结果。
    """

    result: Optional[list[AuthorizeCopyrightResult]] = Field(
        None, description="解除授权的结果"
    )


class GetCopyrightAuthorizationListList(BaseResponse):
    """授权信息条目.

    Attributes:
        authorizer_app_id: 授权方小程序 id。协议字段为 authorizer_appid。
        authorization_type: 授权类型。
        authorized_app_id: 被授权方小程序 id。协议字段为 authorized_appid。
        authorized_subject_cert_no: 被授权方主体证件号。
        drama_id: 授权剧目 id。
        authorized_time: 授权时间戳。
        expire_time: 授权到期时间戳，0 表示长期有效。
    """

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
    """查询版权授权信息的响应数据.

    Attributes:
        list: 授权信息。
        total_count: 总数。
    """

    list: Optional[List[GetCopyrightAuthorizationListList]] = Field(
        None, description="授权信息"
    )
    total_count: Optional[int] = Field(None, description="总数")


class GetCopyrightAuthorizedListResponse(BaseResponse):
    """查询被版权授权信息的响应数据.

    Attributes:
        list: 被授权信息。
        total_count: 总数。
    """

    list: Optional[List[GetCopyrightAuthorizationListList]] = Field(
        None, description="被授权信息"
    )
    total_count: Optional[int] = Field(None, description="总数")


class AuthorizeCopyrightRequest(BaseRequest):
    """增加版权授权的请求参数.

    Attributes:
        authorization_type: 授权类型：1. 授权给主体；2. 授权给小程序。
        authorized_app_id: 被授权方小程序id，INLINECODE_2 为 2 时必填。协议字段为 authorized_appid。
        authorized_subject_cert_no: 被授权方主体证件号，必须为统一社会信用代码，INLINECODE_3 为 1 时必填。
        drama_ids: 要授权的受版权保护的剧目 id，最多 100 个。
        expire_time: 不传或者传 0，表示永久有效。
    """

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
    """解除版权授权的请求参数.

    Attributes:
        authorization_type: 被授权方授权类型：1. 主体；2. 小程序。
        authorized_app_id: 被授权方小程序id，INLINECODE_2 为 2 时必填。协议字段为 authorized_appid。
        authorized_subject_cert_no: 被授权方主体证件号，必须为统一社会信用代码，INLINECODE_3 为 1 时必填。
        drama_ids: 要解除授权的受版权保护的剧目 id，最多 100 个。
    """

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
    """查询版权授权信息的请求参数.

    Attributes:
        authorization_type: 授权类型：1. 授权给主体；2. 授权给小程序。不填默认值为 0，表示查询全部。
        authorized_app_id: 被授权方小程序id，authorization_type 为 2 时必填。协议字段为 authorized_appid。
        authorized_subject_cert_no: 被授权方主体证件号，必须为统一社会信用代码，authorization_type 为 1 时必填。
        drama_id: 授权剧目 id。
        offset: 偏移值，分页请求用。
        limit: 分页大小，默认 100，最大值为 1000。
    """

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
    """查询被版权授权信息的请求参数.

    Attributes:
        authorizer_app_id: 授权方小程序id，不填表示查全部。协议字段为 authorizer_appid。
        offset: 偏移值，分页请求用。
        limit: 分页大小，默认 100，最大值为 1000。
    """

    authorizer_app_id: Optional[str] = Field(
        None, alias="authorizer_appid", description="授权方小程序id，不填表示查全部。"
    )
    offset: Optional[int] = Field(None, description="偏移值，分页请求用。")
    limit: Optional[int] = Field(
        100, le=1000, description="分页大小，默认 100，最大值为 1000。"
    )
