"""小程序搜索的数据模型."""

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
    """作者资料.

    Attributes:
        author_name: 作者名称。
        author_title: 作者头衔。
        author_portrait: 作者头像。
    """

    author_name: Optional[str]
    author_title: Optional[str]
    author_portrait: Optional[str]


class VideoFields(RequestFields, total=False):
    """视频信息.

    Attributes:
        video_title: 视频标题。
        video_length: 视频长度。
        video_img: 视频封面图片。
    """

    video_title: Optional[str]
    video_length: Optional[JSONNumber]
    video_img: Optional[str]


class DataListFields(RequestFields, total=False):
    """数据列表条目.

    Attributes:
        update: 更新内容。
        content_id: 内容 ID。
        page_type: 页面类型。
        h5_url: H5 页面地址。
        title: 标题。
        abstract: 摘要。
        referer: 来源页面。
        cover_img_url: 封面图片地址。
        mainbody: 主体信息。
        author: 作者。
        video: 视频内容。
        time_publish: 发布时间。
        time_modify: 修改时间。
        extra_info: 补充信息。
    """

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
    """页面路径及参数.

    Attributes:
        path: 以 pages/开头的小程序页面路径。
        query: 查询参数。
        data_list: 小程序页面的数据，一个页面可以同时提交多个结构化信息。
    """

    path: Optional[str]
    query: Optional[str]
    data_list: Optional[list[DataListFields]]


class SubmitPagesRequest(BaseRequest):
    """搜一搜数据推送的请求参数.

    Attributes:
        pages: 请求提交的小程序页面信息数组，一次可提交多个页面的信息。
    """

    pages: List[RequestObject[PagesFields]] = Field(
        description="请求提交的小程序页面信息数组，一次可提交多个页面的信息。"
    )
