"""微信小店小程序会员的数据模型."""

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
    """小程序会员信息.

    Attributes:
        identity: 小程序定义的用户会员身份。
        outer_userid: 小程序定义的用户会员 id。
    """

    identity: Optional[str]
    outer_userid: Optional[str]


class V3WxaGetUserInfoInfo(BaseResponse):
    """小程序会员信息.

    Attributes:
        identity: 小程序定义的用户会员身份。
        outer_user_id: 小程序定义的用户会员 id。协议字段为 outer_userid。
        related_shop_app_id: 用户当前已关联的小店列表。协议字段为 related_shop_appid。
    """

    identity: Optional[str] = Field(None, description="小程序定义的用户会员身份")
    outer_user_id: Optional[str] = Field(
        None, alias="outer_userid", description="小程序定义的用户会员 id"
    )
    related_shop_app_id: Optional[list[str]] = Field(
        None, alias="related_shop_appid", description="用户当前已关联的小店列表"
    )


class V3WxaGetUserInfoResponse(BaseResponse):
    """获取小程序会员信息的响应数据.

    Attributes:
        info: 小程序会员信息。
    """

    info: Optional[V3WxaGetUserInfoInfo] = Field(None, description="小程序会员信息")


class V3WxaGetUserListList(BaseResponse):
    """小程序会员条目.

    Attributes:
        identity: 小程序定义的用户会员身份。
        outer_user_id: 小程序定义的用户会员 id。协议字段为 outer_userid。
        wxa_open_id: 小程序用户 openid。协议字段为 wxa_openid。
        related_shop_app_id: 用户已绑定的小店 appid 列表。协议字段为 related_shop_appid。
        out_user_id: 商户侧用户标识。协议字段为 out_userid。
    """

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
    """获取小程序会员列表的响应数据.

    Attributes:
        list: 小程序会员列表。
    """

    list: Optional[List[V3WxaGetUserListList]] = Field(
        None, description="小程序会员列表"
    )


class V3WxaGetShopListList(BaseResponse):
    """已关联小店条目.

    Attributes:
        shop_app_id: 小店 appid。协议字段为 shop_appid。
    """

    shop_app_id: Optional[str] = Field(
        None, alias="shop_appid", description="小店 appid"
    )


class V3WxaGetShopListResponse(BaseResponse):
    """获取小程序已关联小店列表的响应数据.

    Attributes:
        list: 已关联小店列表。
    """

    list: Optional[List[V3WxaGetShopListList]] = Field(
        None, description="已关联小店列表"
    )


class V3WxaAddUserInfoRequest(BaseRequest):
    """新增小程序会员信息的请求参数.

    Attributes:
        session_id: 用户操作的会话 id，由小店传递给小程序，有效期 10 分钟。
        wxa_open_id: 小程序用户 openid。协议字段为 wxa_openid。
        info: 小程序会员信息。
    """

    session_id: str = Field(
        description="用户操作的会话 id，由小店传递给小程序，有效期 10 分钟。"
    )
    wxa_open_id: str = Field(alias="wxa_openid", description="小程序用户 openid。")
    info: RequestObject[InfoFields] = Field(description="小程序会员信息。")


class V3WxaUpdateUserInfoRequest(BaseRequest):
    """更新小程序会员信息的请求参数.

    Attributes:
        wxa_open_id: 小程序用户 openid。协议字段为 wxa_openid。
        info: 小程序会员信息。
    """

    wxa_open_id: str = Field(alias="wxa_openid", description="小程序用户 openid。")
    info: RequestObject[InfoFields] = Field(description="小程序会员信息。")


class V3WxaGetUserInfoRequest(BaseRequest):
    """获取小程序会员信息的请求参数.

    Attributes:
        wxa_open_id: 小程序用户 openid。协议字段为 wxa_openid。
    """

    wxa_open_id: str = Field(alias="wxa_openid", description="小程序用户 openid。")


class V3WxaGetUserListRequest(BaseRequest):
    """获取小程序会员列表的请求参数.

    Attributes:
        offset: 偏移量。
        limit: 本次读取数量。
    """

    offset: int = Field(description="偏移量。")
    limit: int = Field(description="本次读取数量。")


class V3WxaDelUserInfoRequest(BaseRequest):
    """删除小程序会员信息的请求参数.

    Attributes:
        wxa_open_id: 小程序用户 openid。协议字段为 wxa_openid。
    """

    wxa_open_id: str = Field(alias="wxa_openid", description="小程序用户 openid。")
