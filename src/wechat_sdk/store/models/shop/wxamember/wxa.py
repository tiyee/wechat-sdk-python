from typing import List, Optional

from pydantic import Field

from wechat_sdk.core.models import BaseRequest, BaseResponse, JSONObject
from wechat_sdk.core.models import StatusResponse as StatusResponse


class V3WxaGetUserInfoInfo(BaseResponse):
    identity: Optional[str] = Field(None, description="小程序定义的用户会员身份")
    outer_userid: Optional[str] = Field(None, description="小程序定义的用户会员 id")
    related_shop_appid: Optional[list[str]] = Field(
        None, description="用户当前已关联的小店列表"
    )


class V3WxaGetUserInfoResponse(BaseResponse):
    info: Optional[V3WxaGetUserInfoInfo] = Field(None, description="小程序会员信息")


class V3WxaGetUserListList(BaseResponse):
    identity: Optional[str] = Field(None, description="小程序定义的用户会员身份")
    outer_userid: Optional[str] = Field(None, description="小程序定义的用户会员 id")
    wxa_openid: Optional[str] = Field(None, description="小程序用户 openid")
    related_shop_appid: Optional[list[str]] = Field(
        None, description="用户已绑定的小店 appid 列表"
    )
    out_userid: Optional[str] = Field(None, description="商户侧用户标识")


class V3WxaGetUserListResponse(BaseResponse):
    list: Optional[List[V3WxaGetUserListList]] = Field(
        None, description="小程序会员列表"
    )


class V3WxaGetShopListList(BaseResponse):
    shop_appid: Optional[str] = Field(None, description="小店 appid")


class V3WxaGetShopListResponse(BaseResponse):
    list: Optional[List[V3WxaGetShopListList]] = Field(
        None, description="已关联小店列表"
    )


class V3WxaAdduserinfoRequest(BaseRequest):
    session_id: str = Field(
        description="用户操作的会话 id，由小店传递给小程序，有效期 10 分钟。"
    )
    wxa_openid: str = Field(description="小程序用户 openid。")
    info: JSONObject = Field(description="小程序会员信息。")


class V3WxaUpdateuserinfoRequest(BaseRequest):
    wxa_openid: str = Field(description="小程序用户 openid。")
    info: JSONObject = Field(description="小程序会员信息。")


class V3WxaGetUserInfoRequest(BaseRequest):
    wxa_openid: str = Field(description="小程序用户 openid。")


class V3WxaGetUserListRequest(BaseRequest):
    offset: int = Field(description="偏移量。")
    limit: int = Field(description="本次读取数量。")


class V3WxaDeluserinfoRequest(BaseRequest):
    wxa_openid: str = Field(description="小程序用户 openid。")
