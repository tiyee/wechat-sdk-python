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
    name: Optional[str]


class DeleteTagTagFields(RequestFields, total=False):
    id: Optional[JSONNumber]


class UpdateTagTagFields(RequestFields, total=False):
    id: Optional[JSONNumber]
    name: Optional[str]


class CreateTagTag(BaseResponse):
    id: Optional[int] = Field(None, description="标签ID")
    name: Optional[str] = Field(None, description="标签名")


class CreateTagResponse(BaseResponse):
    tag: Optional[CreateTagTag] = Field(None, description="标签信息")


class GetTagFansResponse(BaseResponse):
    count: Optional[int] = Field(None, description="本次获取的粉丝数量")
    data: Optional[GetTagFansData] = Field(None, description="标签下粉丝数据")
    next_open_id: Optional[str] = Field(
        None, alias="next_openid", description="拉取列表最后一个用户的openid"
    )


class GetTagIdListResponse(BaseResponse):
    tag_id_list: Optional[list[JSONNumber]] = Field(
        None, alias="tagid_list", description="用户的标签列表"
    )


class GetTagsTags(BaseResponse):
    id: Optional[int] = Field(None, description="标签id，由微信分配")
    name: Optional[str] = Field(None, description="标签名，UTF8编码")
    count: Optional[int] = Field(None, description="标签下粉丝数")


class GetTagsResponse(BaseResponse):
    tags: Optional[list[GetTagsTags]] = Field(None, description="标签列表")


class BatchTaggingRequest(BaseRequest):
    open_id_list: List[str] = Field(
        alias="openid_list", max_length=50, description="粉丝openid列表，最多50个。"
    )
    tag_id: int = Field(alias="tagid", description="标签id。")


class BatchUntaggingRequest(BaseRequest):
    open_id_list: List[str] = Field(alias="openid_list", description="粉丝openid列表。")
    tag_id: int = Field(alias="tagid", description="标签id。")


class CreateTagRequest(BaseRequest):
    tag: RequestObject[TagFields] = Field(description="标签信息。")


class DeleteTagRequest(BaseRequest):
    tag: Optional[RequestObject[DeleteTagTagFields]] = Field(
        None, description="标签信息。"
    )


class GetTagFansRequest(BaseRequest):
    tag_id: Optional[int] = Field(None, alias="tagid", description="标签 ID。")
    next_open_id: Optional[str] = Field(
        None,
        alias="next_openid",
        description="第一个拉取的OPENID，不填默认从头开始拉取。",
    )


class GetTagIdListRequest(BaseRequest):
    open_id: str = Field(alias="openid", description="用户 openid。")


class UpdateTagRequest(BaseRequest):
    tag: RequestObject[UpdateTagTagFields] = Field(description="标签信息。")
