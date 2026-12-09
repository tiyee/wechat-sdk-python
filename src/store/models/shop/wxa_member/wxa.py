from typing import List, Optional

from pydantic import Field

from .....core.models import (
    BaseRequest,
    BaseResponse,
    RequestFields,
    RequestObject,
)
from .....core.models import StatusResponse as StatusResponse


class InfoFields(RequestFields, total=False):
    identity: Optional[str]
    outer_userid: Optional[str]


class V3WxaGetUserInfoInfo(BaseResponse):
    identity: Optional[str] = Field(None, description="小程序定义的用户会员身份")
    outer_user_id: Optional[str] = Field(
        None, alias="outer_userid", description="小程序定义的用户会员 id"
    )
    related_shop_app_id: Optional[list[str]] = Field(
        None, alias="related_shop_appid", description="用户当前已关联的小店列表"
    )


class V3WxaGetUserInfoResponse(BaseResponse):
    info: Optional[V3WxaGetUserInfoInfo] = Field(None, description="小程序会员信息")


class V3WxaGetUserListList(BaseResponse):
    identity: Optional[str] = Field(None, description="小程序定义的用户会员身份")
    outer_user_id: Optional[str] = Field(
        None, alias="outer_userid", description="小程序定义的用户会员 id"
    )
    wxa_open_id: Optional[str] = Field(
        None, alias="wxa_openid", description="小程序用户 openid"
    )
    related_shop_app_id: Optional[list[str]] = Field(
        None, alias="related_shop_appid", description="用户已绑定的小店 appid 列表"
    )
    out_user_id: Optional[str] = Field(
        None, alias="out_userid", description="商户侧用户标识"
    )


class V3WxaGetUserListResponse(BaseResponse):
    list: Optional[List[V3WxaGetUserListList]] = Field(
        None, description="小程序会员列表"
    )


class V3WxaGetShopListList(BaseResponse):
    shop_app_id: Optional[str] = Field(
        None, alias="shop_appid", description="小店 appid"
    )


class V3WxaGetShopListResponse(BaseResponse):
    list: Optional[List[V3WxaGetShopListList]] = Field(
        None, description="已关联小店列表"
    )


class V3WxaAddUserInfoRequest(BaseRequest):
    session_id: str = Field(
        description="用户操作的会话 id，由小店传递给小程序，有效期 10 分钟。"
    )
    wxa_open_id: str = Field(alias="wxa_openid", description="小程序用户 openid。")
    info: RequestObject[InfoFields] = Field(description="小程序会员信息。")


class V3WxaUpdateUserInfoRequest(BaseRequest):
    wxa_open_id: str = Field(alias="wxa_openid", description="小程序用户 openid。")
    info: RequestObject[InfoFields] = Field(description="小程序会员信息。")


class V3WxaGetUserInfoRequest(BaseRequest):
    wxa_open_id: str = Field(alias="wxa_openid", description="小程序用户 openid。")


class V3WxaGetUserListRequest(BaseRequest):
    offset: int = Field(description="偏移量。")
    limit: int = Field(description="本次读取数量。")


class V3WxaDelUserInfoRequest(BaseRequest):
    wxa_open_id: str = Field(alias="wxa_openid", description="小程序用户 openid。")
