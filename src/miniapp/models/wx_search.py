from typing import List, Optional

from pydantic import Field

from ...core.models import (
    BaseRequest,
    JSONNumber,
    JSONObject,
    JSONValue,
    RequestFields,
    RequestObject,
)
from ...core.models import StatusResponse as StatusResponse


class AuthorFields(RequestFields, total=False):
    author_name: Optional[str]
    author_title: Optional[str]
    author_portrait: Optional[str]


class VideoFields(RequestFields, total=False):
    video_title: Optional[str]
    video_length: Optional[JSONNumber]
    video_img: Optional[str]


class DataListFields(RequestFields, total=False):
    update: Optional[JSONNumber]
    content_id: Optional[str]
    page_type: Optional[JSONNumber]
    h5_url: Optional[str]
    title: Optional[str]
    abstract: Optional[list[JSONValue]]
    referer: Optional[str]
    cover_img_url: Optional[str]
    mainbody: Optional[str]
    author: Optional[AuthorFields]
    video: Optional[list[VideoFields]]
    time_publish: Optional[JSONNumber]
    time_modify: Optional[JSONNumber]
    extra_info: Optional[JSONObject]


class PagesFields(RequestFields, total=False):
    path: Optional[str]
    query: Optional[str]
    data_list: Optional[list[DataListFields]]


class SubmitPagesRequest(BaseRequest):
    pages: List[RequestObject[PagesFields]] = Field(
        description="请求提交的小程序页面信息数组，一次可提交多个页面的信息。"
    )
