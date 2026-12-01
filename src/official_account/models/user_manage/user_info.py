from typing import Annotated, List, Optional, Union

from pydantic import Field

from wechat_sdk.core.models import (
    BaseRequest,
    BaseResponse,
    JSONNumber,
    JSONValue,
    RequestFields,
    RequestObject,
    max_utf8_bytes,
)
from wechat_sdk.core.models import StatusResponse as StatusResponse
from wechat_sdk.official_account.models.user_manage._shared import GetTagFansData


class UserInfoLookup(RequestFields, total=False):
    lang: Annotated[Optional[str], Field(default="zh_CN")]


class GetFansParams(BaseRequest):
    next_open_id: Optional[str] = Field(
        None,
        alias="next_openid",
        description="上一批列表的最后一个OPENID，不填默认从头开始拉取",
    )


class UserInfoParams(BaseRequest):
    open_id: str = Field(
        alias="openid", min_length=1, description="普通用户的标识，对当前公众号唯一"
    )
    lang: Optional[str] = Field(None, description="返回国家地区语言版本")


class BatchUserInfoUserInfoList(BaseResponse):
    subscribe: Optional[JSONNumber] = Field(
        None,
        description="用户是否订阅该公众号标识，值为0时，代表此用户没有关注该公众号，拉取不到其余信息",
    )
    open_id: Optional[str] = Field(
        None, alias="openid", description="用户的标识，对当前公众号唯一"
    )
    nickname: Optional[str] = Field(None, description="注意：该字段不再提供")
    sex: Optional[JSONNumber] = Field(None, description="注意：该字段不再提供")
    language: Optional[str] = Field(None, description="注意：该字段不再提供")
    city: Optional[str] = Field(None, description="注意：该字段不再提供")
    province: Optional[str] = Field(None, description="注意：该字段不再提供")
    country: Optional[str] = Field(None, description="注意：该字段不再提供")
    head_img_url: Optional[str] = Field(
        None, alias="headimgurl", description="注意：该字段不再提供"
    )
    subscribe_time: Optional[int] = Field(None, description="用户关注时间，为时间戳")
    union_id: Optional[str] = Field(
        None,
        alias="unionid",
        description="只有在用户将公众号绑定到微信开放平台帐号后，才会出现该字段",
    )
    remark: Optional[str] = Field(
        None,
        description="公众号运营者对粉丝的备注，公众号运营者可在微信公众平台用户管理界面对粉丝添加备注",
    )
    group_id: Optional[JSONNumber] = Field(
        None, alias="groupid", description="用户所在的分组ID（暂时兼容用户分组旧接口）"
    )
    tag_id_list: Optional[JSONValue] = Field(
        None, alias="tagid_list", description="用户被打上的标签ID列表"
    )
    subscribe_scene: Optional[Union[JSONNumber, str]] = Field(
        None, description="返回用户关注的渠道来源"
    )
    qr_scene: Optional[JSONNumber] = Field(
        None, description="二维码扫码场景（开发者自定义）"
    )
    qr_scene_str: Optional[str] = Field(
        None, description="二维码扫码场景描述（开发者自定义）"
    )


class BatchUserInfoResponse(BaseResponse):
    user_info_list: Optional[list[BatchUserInfoUserInfoList]] = Field(
        None, description="用户列表"
    )


class GetBlacklistResponse(BaseResponse):
    total: Optional[int] = Field(None, description="用户总数")
    count: Optional[int] = Field(None, description="本次返回的用户数")
    data: Optional[GetTagFansData] = Field(None, description="用户数据")
    next_open_id: Optional[str] = Field(
        None, alias="next_openid", description="本次列表后一位openid"
    )


class GetFansData(BaseResponse):
    open_id: Optional[list[str]] = Field(None, alias="openid", description="用户唯一ID")


class GetFansResponse(BaseResponse):
    total: Optional[int] = Field(None, description="关注该公众账号的总用户数")
    count: Optional[int] = Field(
        None, ge=0, le=10000, description="拉取的OPENID个数，最大值为10000"
    )
    data: Optional[GetFansData] = Field(None, description="列表数据，OPENID的列表")
    next_open_id: Optional[str] = Field(
        None, alias="next_openid", description="拉取列表后一个用户的OPENID"
    )


class UserInfoResponse(BaseResponse):
    subscribe: Optional[JSONNumber] = Field(
        None,
        description="用户是否订阅该公众号标识，值为0时，代表此用户没有关注该公众号，拉取不到其余信息",
    )
    open_id: Optional[str] = Field(
        None, alias="openid", description="用户的标识，对当前公众号唯一"
    )
    language: Optional[str] = Field(None, description="注意：该字段不再提供")
    subscribe_time: Optional[int] = Field(None, description="用户关注时间，为时间戳")
    union_id: Optional[str] = Field(
        None,
        alias="unionid",
        description="只有在用户将公众号绑定到微信开放平台账号后，才会出现该字段",
    )
    remark: Optional[str] = Field(
        None,
        description="公众号运营者对粉丝的备注，公众号运营者可在微信公众平台用户管理界面对粉丝添加备注",
    )
    group_id: Optional[JSONNumber] = Field(
        None, alias="groupid", description="用户所在的分组ID（兼容旧的用户分组接口）"
    )
    tag_id_list: Optional[list[int]] = Field(
        None, alias="tagid_list", description="用户被打上的标签ID列表"
    )
    subscribe_scene: Optional[str] = Field(None, description="返回用户关注的渠道来源")
    qr_scene: Optional[JSONNumber] = Field(
        None, description="二维码扫码场景（开发者自定义）"
    )
    qr_scene_str: Optional[str] = Field(
        None, description="二维码扫码场景描述（开发者自定义）"
    )


class BatchBlacklistRequest(BaseRequest):
    open_id_list: List[str] = Field(
        alias="openid_list", description="需要拉黑的openid列表。"
    )


class BatchUnblacklistRequest(BaseRequest):
    open_id_list: List[str] = Field(
        alias="openid_list", description="需要取消拉黑的openid列表。"
    )


class BatchUserInfoRequest(BaseRequest):
    user_list: List[RequestObject[UserInfoLookup]] = Field(description="用户列表。")


class GetBlacklistRequest(BaseRequest):
    begin_open_id: Optional[str] = Field(
        None, alias="begin_openid", description="起始OpenID，为空时从开头拉取。"
    )


class UpdateRemarkRequest(BaseRequest):
    open_id: str = Field(alias="openid", description="用户标识。")
    remark: Annotated[str, max_utf8_bytes(29)] = Field(
        description="新的备注名，长度必须小于30字节。"
    )
