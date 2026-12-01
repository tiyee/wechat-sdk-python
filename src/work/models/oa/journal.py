from typing import Optional

from pydantic import Field
from typing_extensions import Required, TypedDict

from wechat_sdk.core.models import JSONObject, StatusResponse


class DownloadWedriveFileBody(TypedDict, total=False):
    """下载微盘文件的 JSON 业务字段。"""

    journaluuid: Required[str]
    fileid: Required[str]


class DownloadWedriveFileResponse(StatusResponse):
    """下载微盘文件的返回字段。"""

    download_url: Optional[str] = Field(None, description="下载请求url (有效期2个小时)")
    cookie_name: Optional[str] = Field(None, description="下载请求带cookie的key")
    cookie_value: Optional[str] = Field(None, description="下载请求带cookie的value")


class GetRecordDetailBody(TypedDict, total=False):
    """获取汇报记录详情的 JSON 业务字段。"""

    journaluuid: Required[str]


class GetRecordDetailResponse(StatusResponse):
    """获取汇报记录详情的返回字段。"""

    info: Optional[JSONObject] = Field(None, description="汇报详情")


class GetRecordListBody(TypedDict, total=False):
    """批量获取汇报记录单号的 JSON 业务字段。"""

    starttime: Required[int]
    endtime: Required[int]
    cursor: Required[int]
    limit: Required[int]
    filters: list[JSONObject]


class GetRecordListResponse(StatusResponse):
    """批量获取汇报记录单号的返回字段。"""

    journaluuid_list: Optional[list[str]] = Field(None, description="汇报记录id列表")
    next_cursor: Optional[int] = Field(None, description="下一次拉取游标")
    endflag: Optional[int] = Field(None, description="0代表还有数据，1代表已无数据")


class GetStatListBody(TypedDict, total=False):
    """获取汇报统计数据的 JSON 业务字段。"""

    template_id: Required[str]
    starttime: Required[int]
    endtime: Required[int]


class GetStatListResponse(StatusResponse):
    """获取汇报统计数据的返回字段。"""

    stat_list: Optional[list[JSONObject]] = Field(None, description="统计数据列表")
