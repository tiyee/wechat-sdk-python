from typing import Optional, Union

from pydantic import Field

from wechat_sdk.core.models import BaseResponse


class GetAuthorizedObjectsObjects(BaseResponse):
    drama_id: Optional[int] = Field(None, description="授权的剧目ID")
    authorizer_appid: Optional[str] = Field(None, description="授权方小程序id")
    authorized_time: Optional[int] = Field(None, description="授权时间戳")
    authz_expire_time: Optional[int] = Field(None, description="授权到期时间戳")


class GetAuthorizedObjectsResponse(BaseResponse):
    total_count: Optional[int] = Field(None, description="当前查询条件下的记录总数")
    objects: Optional[list[GetAuthorizedObjectsObjects]] = Field(
        None, description="被授权信息"
    )


class AuthorizeCopyrightResult(BaseResponse):
    drama_id: Optional[int] = Field(None, description="授权剧目 id")
    errcode: Optional[Union[int, str]] = Field(None, description="该剧目授权时的错误码")
    errmsg: Optional[str] = Field(None, description="该剧目授权时的错误原因")
