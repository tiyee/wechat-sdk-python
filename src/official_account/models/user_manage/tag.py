"""公众号用户管理标签的数据模型."""

from typing import List, Optional

from pydantic import Field

from ....core.models import (
    BaseRequest,
    BaseResponse,
    JSONNumber,
    RequestFields,
    RequestObject,
)
from ....core.models import StatusResponse as StatusResponse
from ._shared import GetTagFansData


class TagFields(RequestFields, total=False):
    """标签信息.

    Attributes:
        name: 名称。
    """

    name: Optional[str]


class DeleteTagTagFields(RequestFields, total=False):
    """标签信息.

    Attributes:
        id: 标识符。
    """

    id: Optional[JSONNumber]


class UpdateTagTagFields(RequestFields, total=False):
    """标签信息.

    Attributes:
        id: 标识符。
        name: 名称。
    """

    id: Optional[JSONNumber]
    name: Optional[str]


class CreateTagTag(BaseResponse):
    """标签信息.

    Attributes:
        id: 标签ID。
        name: 标签名。
    """

    id: Optional[int] = Field(None, description="标签ID")
    name: Optional[str] = Field(None, description="标签名")


class CreateTagResponse(BaseResponse):
    """为当前账号创建用户标签的响应数据.

    Attributes:
        tag: 标签信息。
    """

    tag: Optional[CreateTagTag] = Field(None, description="标签信息")


class GetTagFansResponse(BaseResponse):
    """分页查询带有指定标签的关注者 OpenID 列表的响应数据.

    Attributes:
        count: 本次获取的粉丝数量。
        data: 标签下粉丝数据。
        next_open_id: 拉取列表最后一个用户的openid。协议字段为 next_openid。
    """

    count: Optional[int] = Field(None, description="本次获取的粉丝数量")
    data: Optional[GetTagFansData] = Field(None, description="标签下粉丝数据")
    next_open_id: Optional[str] = Field(
        None, alias="next_openid", description="拉取列表最后一个用户的openid"
    )


class GetTagIdListResponse(BaseResponse):
    """查询指定用户已有的标签 ID 列表的响应数据.

    Attributes:
        tag_id_list: 用户的标签列表。协议字段为 tagid_list。
    """

    tag_id_list: Optional[list[JSONNumber]] = Field(
        None, alias="tagid_list", description="用户的标签列表"
    )


class GetTagsTags(BaseResponse):
    """标签条目.

    Attributes:
        id: 标签id，由微信分配。
        name: 标签名，UTF8编码。
        count: 标签下粉丝数。
    """

    id: Optional[int] = Field(None, description="标签id，由微信分配")
    name: Optional[str] = Field(None, description="标签名，UTF8编码")
    count: Optional[int] = Field(None, description="标签下粉丝数")


class GetTagsResponse(BaseResponse):
    """查询当前账号已创建的用户标签的响应数据.

    Attributes:
        tags: 标签列表。
    """

    tags: Optional[list[GetTagsTags]] = Field(None, description="标签列表")


class BatchTaggingRequest(BaseRequest):
    """为一批用户添加指定标签的请求参数.

    Attributes:
        open_id_list: 粉丝openid列表，最多50个。协议字段为 openid_list。
        tag_id: 标签id。协议字段为 tagid。
    """

    open_id_list: List[str] = Field(
        alias="openid_list", max_length=50, description="粉丝openid列表，最多50个。"
    )
    tag_id: int = Field(alias="tagid", description="标签id。")


class BatchUntaggingRequest(BaseRequest):
    """为一批用户移除指定标签的请求参数.

    Attributes:
        open_id_list: 粉丝openid列表。协议字段为 openid_list。
        tag_id: 标签id。协议字段为 tagid。
    """

    open_id_list: List[str] = Field(alias="openid_list", description="粉丝openid列表。")
    tag_id: int = Field(alias="tagid", description="标签id。")


class CreateTagRequest(BaseRequest):
    """为当前账号创建用户标签的请求参数.

    Attributes:
        tag: 标签信息。
    """

    tag: RequestObject[TagFields] = Field(description="标签信息。")


class DeleteTagRequest(BaseRequest):
    """删除指定的用户标签的请求参数.

    Attributes:
        tag: 标签信息。
    """

    tag: Optional[RequestObject[DeleteTagTagFields]] = Field(
        None, description="标签信息。"
    )


class GetTagFansRequest(BaseRequest):
    """分页查询带有指定标签的关注者 OpenID 列表的请求参数.

    Attributes:
        tag_id: 标签 ID。协议字段为 tagid。
        next_open_id: 第一个拉取的OPENID，不填默认从头开始拉取。协议字段为 next_openid。
    """

    tag_id: Optional[int] = Field(None, alias="tagid", description="标签 ID。")
    next_open_id: Optional[str] = Field(
        None,
        alias="next_openid",
        description="第一个拉取的OPENID，不填默认从头开始拉取。",
    )


class GetTagIdListRequest(BaseRequest):
    """查询指定用户已有的标签 ID 列表的请求参数.

    Attributes:
        open_id: 用户 openid。
    """

    open_id: str = Field(alias="openid", description="用户 openid。")


class UpdateTagRequest(BaseRequest):
    """修改指定用户标签的名称的请求参数.

    Attributes:
        tag: 标签信息。
    """

    tag: RequestObject[UpdateTagTagFields] = Field(description="标签信息。")
