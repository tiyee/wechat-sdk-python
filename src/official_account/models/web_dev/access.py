from typing import Literal, Optional

from pydantic import Field

from wechat_sdk.core.models import BaseRequest, BaseResponse, JSONNumber
from wechat_sdk.core.models import StatusResponse as StatusResponse


class SnsAccessTokenParams(BaseRequest):
    app_id: str = Field(alias="appid", min_length=1, description="公众号的唯一标识")
    secret: str = Field(min_length=1, description="公众号的 appsecret")
    code: str = Field(description="填写第一步获取的 code 参数")
    grant_type: Literal["authorization_code"] = Field(
        description="填写为 authorization_code"
    )


class SnsAuthParams(BaseRequest):
    access_token: str = Field(
        min_length=1, description="接口调用凭证，可使用 access_token"
    )
    open_id: str = Field(alias="openid", min_length=1, description="用户的唯一标识")


class SnsRefreshTokenParams(BaseRequest):
    app_id: str = Field(alias="appid", min_length=1, description="公众号的唯一标识")
    grant_type: Literal["refresh_token"] = Field(description="填写为refresh_token")
    refresh_token: str = Field(
        min_length=1, description="填写通过access_token获取到的refresh_token参数"
    )


class SnsUserInfoParams(BaseRequest):
    access_token: str = Field(
        min_length=1, description="接口调用凭证，可使用 access_token"
    )
    open_id: str = Field(alias="openid", min_length=1, description="用户的唯一标识")
    lang: Optional[Literal["zh_CN", "zh_TW", "en"]] = Field(
        None, description="返回国家地区语言版本，zh_CN 简体，zh_TW 繁体，en 英语"
    )


class SnsAccessTokenResponse(BaseResponse):
    access_token: str = Field(
        description="网页授权接口调用凭证,注意：此access_token与基础支持的access_token不同"
    )
    expires_in: int = Field(description="access_token接口调用凭证超时时间，单位（秒）")
    refresh_token: str = Field(description="用户刷新access_token")
    open_id: str = Field(
        alias="openid",
        description="用户唯一标识，请注意，在未关注公众号时，用户访问公众号的网页，也会产生一个用户和公众号唯一的OpenID",
    )
    scope: Optional[str] = Field(None, description="授权范围")
    union_id: Optional[str] = Field(
        None,
        alias="unionid",
        description='用户统一标识（针对一个微信开放平台账号下的应用，同一用户的 unionid 是唯一的），只有当scope为"snsapi_userinfo"时返回',
    )
    is_snapshot_user: Optional[int] = Field(
        None,
        alias="is_snapshotuser",
        description="是否为快照页模式虚拟账号，只有当用户是快照页模式虚拟账号时返回，值为1",
    )


class SnsRefreshTokenResponse(BaseResponse):
    access_token: str = Field(
        description="网页授权接口调用凭证,注意：此access_token与基础支持的access_token不同"
    )
    expires_in: int = Field(description="access_token接口调用凭证超时时间，单位（秒）")
    refresh_token: str = Field(description="用户刷新access_token")
    open_id: str = Field(alias="openid", description="用户唯一标识")
    scope: str = Field(description="用户授权的作用域，使用逗号（,）分隔")


class SnsUserInfoResponse(BaseResponse):
    open_id: Optional[str] = Field(None, alias="openid", description="用户的唯一标识")
    nickname: Optional[str] = Field(None, description="用户昵称")
    sex: Optional[JSONNumber] = Field(
        None, description="用户的性别，值为1时是男性，值为2时是女性，值为0时是未知"
    )
    head_img_url: Optional[str] = Field(
        None,
        alias="headimgurl",
        description="用户头像，最后一个数值代表正方形头像大小（有0、46、64、96、132数值可选，0代表640*640正方形头像），用户没有头像时该项为空",
    )
    union_id: Optional[str] = Field(
        None,
        alias="unionid",
        description="只有在管理员将公众号绑定到微信开放平台账号后，才会出现该字段",
    )
    province: Optional[str] = Field(None, description="用户个人资料填写的省份")
    city: Optional[str] = Field(None, description="普通用户个人资料填写的城市")
    country: Optional[str] = Field(None, description="国家，如中国为CN")
    privilege: Optional[list[str]] = Field(
        None, description="用户特权信息，json 数组，如微信沃卡用户为（chinaunicom）"
    )
