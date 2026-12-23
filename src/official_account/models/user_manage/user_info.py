"""公众号用户管理用户信息的数据模型."""

from typing import Annotated, List, Optional, Union

from pydantic import Field

from ....core.models import (
    BaseRequest,
    BaseResponse,
    JSONNumber,
    JSONValue,
    RequestFields,
    RequestObject,
    max_utf8_bytes,
)
from ....core.models import StatusResponse as StatusResponse
from ._shared import GetTagFansData


class UserInfoLookup(RequestFields, total=False):
    """用户条目.

    Attributes:
        lang: 语言。
    """

    lang: Annotated[Optional[str], Field(default="zh_CN")]


class GetFansParams(BaseRequest):
    """分页获取关注当前账号的用户 OpenID的查询参数.

    Attributes:
        next_open_id: 上一批列表的最后一个OPENID，不填默认从头开始拉取。协议字段为 next_openid。
    """

    next_open_id: Optional[str] = Field(
        None,
        alias="next_openid",
        description="上一批列表的最后一个OPENID，不填默认从头开始拉取",
    )


class UserInfoParams(BaseRequest):
    """根据 OpenID 查询用户的关注状态和基本信息的查询参数.

    Attributes:
        open_id: 普通用户的标识，对当前公众号唯一。协议字段为 openid。
        lang: 返回国家地区语言版本。
    """

    open_id: str = Field(
        alias="openid", min_length=1, description="普通用户的标识，对当前公众号唯一"
    )
    lang: Optional[str] = Field(None, description="返回国家地区语言版本")


class BatchUserInfoUserInfoList(BaseResponse):
    """用户条目.

    Attributes:
        subscribe: 用户是否订阅该公众号标识，值为0时，代表此用户没有关注该公众号，拉取不到其余信息。
        open_id: 用户的标识，对当前公众号唯一。协议字段为 openid。
        nickname: 注意：该字段不再提供。
        sex: 注意：该字段不再提供。
        language: 注意：该字段不再提供。
        city: 注意：该字段不再提供。
        province: 注意：该字段不再提供。
        country: 注意：该字段不再提供。
        head_img_url: 注意：该字段不再提供。协议字段为 headimgurl。
        subscribe_time: 用户关注时间，为时间戳。
        union_id: 只有在用户将公众号绑定到微信开放平台帐号后，才会出现该字段。协议字段为 unionid。
        remark: 公众号运营者对粉丝的备注，公众号运营者可在微信公众平台用户管理界面对粉丝添加备注。
        group_id: 用户所在的分组ID（暂时兼容用户分组旧接口）。协议字段为 groupid。
        tag_id_list: 用户被打上的标签ID列表。协议字段为 tagid_list。
        subscribe_scene: 返回用户关注的渠道来源。
        qr_scene: 二维码扫码场景（开发者自定义）。
        qr_scene_str: 二维码扫码场景描述（开发者自定义）。
    """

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
    """根据一组 OpenID 批量查询用户基本信息的响应数据.

    Attributes:
        user_info_list: 用户列表。
    """

    user_info_list: Optional[list[BatchUserInfoUserInfoList]] = Field(
        None, description="用户列表"
    )


class GetBlacklistResponse(BaseResponse):
    """分页获取账号黑名单中的用户 OpenID的响应数据.

    Attributes:
        total: 用户总数。
        count: 本次返回的用户数。
        data: 用户数据。
        next_open_id: 本次列表后一位openid。协议字段为 next_openid。
    """

    total: Optional[int] = Field(None, description="用户总数")
    count: Optional[int] = Field(None, description="本次返回的用户数")
    data: Optional[GetTagFansData] = Field(None, description="用户数据")
    next_open_id: Optional[str] = Field(
        None, alias="next_openid", description="本次列表后一位openid"
    )


class GetFansData(BaseResponse):
    """列表数据.

    Attributes:
        open_id: 用户唯一ID。协议字段为 openid。
    """

    open_id: Optional[list[str]] = Field(None, alias="openid", description="用户唯一ID")


class GetFansResponse(BaseResponse):
    """分页获取关注当前账号的用户 OpenID的响应数据.

    Attributes:
        total: 关注该公众账号的总用户数。
        count: 拉取的OPENID个数，最大值为10000。
        data: 列表数据，OPENID的列表。
        next_open_id: 拉取列表后一个用户的OPENID。协议字段为 next_openid。
    """

    total: Optional[int] = Field(None, description="关注该公众账号的总用户数")
    count: Optional[int] = Field(
        None, ge=0, le=10000, description="拉取的OPENID个数，最大值为10000"
    )
    data: Optional[GetFansData] = Field(None, description="列表数据，OPENID的列表")
    next_open_id: Optional[str] = Field(
        None, alias="next_openid", description="拉取列表后一个用户的OPENID"
    )


class UserInfoResponse(BaseResponse):
    """根据 OpenID 查询用户的关注状态和基本信息的响应数据.

    Attributes:
        subscribe: 用户是否订阅该公众号标识，值为0时，代表此用户没有关注该公众号，拉取不到其余信息。
        open_id: 用户的标识，对当前公众号唯一。协议字段为 openid。
        language: 注意：该字段不再提供。
        subscribe_time: 用户关注时间，为时间戳。
        union_id: 只有在用户将公众号绑定到微信开放平台账号后，才会出现该字段。协议字段为 unionid。
        remark: 公众号运营者对粉丝的备注，公众号运营者可在微信公众平台用户管理界面对粉丝添加备注。
        group_id: 用户所在的分组ID（兼容旧的用户分组接口）。协议字段为 groupid。
        tag_id_list: 用户被打上的标签ID列表。协议字段为 tagid_list。
        subscribe_scene: 返回用户关注的渠道来源。
        qr_scene: 二维码扫码场景（开发者自定义）。
        qr_scene_str: 二维码扫码场景描述（开发者自定义）。
    """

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
    """按 OpenID 批量将用户加入账号黑名单的请求参数.

    Attributes:
        open_id_list: 需要拉黑的openid列表。协议字段为 openid_list。
    """

    open_id_list: List[str] = Field(
        alias="openid_list", description="需要拉黑的openid列表。"
    )


class BatchUnblacklistRequest(BaseRequest):
    """按 OpenID 批量将用户移出账号黑名单的请求参数.

    Attributes:
        open_id_list: 需要取消拉黑的openid列表。协议字段为 openid_list。
    """

    open_id_list: List[str] = Field(
        alias="openid_list", description="需要取消拉黑的openid列表。"
    )


class BatchUserInfoRequest(BaseRequest):
    """根据一组 OpenID 批量查询用户基本信息的请求参数.

    Attributes:
        user_list: 用户列表。
    """

    user_list: List[RequestObject[UserInfoLookup]] = Field(description="用户列表。")


class GetBlacklistRequest(BaseRequest):
    """分页获取账号黑名单中的用户 OpenID的请求参数.

    Attributes:
        begin_open_id: 起始OpenID，为空时从开头拉取。协议字段为 begin_openid。
    """

    begin_open_id: Optional[str] = Field(
        None, alias="begin_openid", description="起始OpenID，为空时从开头拉取。"
    )


class UpdateRemarkRequest(BaseRequest):
    """为指定关注者设置备注名的请求参数.

    Attributes:
        open_id: 用户标识。协议字段为 openid。
        remark: 新的备注名，长度必须小于30字节。
    """

    open_id: str = Field(alias="openid", description="用户标识。")
    remark: Annotated[str, max_utf8_bytes(29)] = Field(
        description="新的备注名，长度必须小于30字节。"
    )
