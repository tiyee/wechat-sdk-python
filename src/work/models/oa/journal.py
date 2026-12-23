"""企业微信办公汇报的数据模型."""

from typing import Annotated, Optional

from pydantic import Field
from typing_extensions import Required, TypedDict

from ....core.models import JSONObject, StatusResponse


class DownloadWeDriveFileBody(TypedDict, total=False):
    """下载微盘文件的 JSON 业务字段.

    Attributes:
        journal_uuid: 日志唯一标识。协议字段为 journaluuid。
        file_id: 文件 ID。协议字段为 fileid。
    """

    journal_uuid: Required[Annotated[str, Field(alias="journaluuid")]]
    file_id: Required[Annotated[str, Field(alias="fileid")]]


class DownloadWeDriveFileResponse(StatusResponse):
    """下载微盘文件的返回字段.

    Attributes:
        download_url: 下载请求url (有效期2个小时)。
        cookie_name: 下载请求带cookie的key。
        cookie_value: 下载请求带cookie的value。
    """

    download_url: Optional[str] = Field(None, description="下载请求url (有效期2个小时)")
    cookie_name: Optional[str] = Field(None, description="下载请求带cookie的key")
    cookie_value: Optional[str] = Field(None, description="下载请求带cookie的value")


class GetRecordDetailBody(TypedDict, total=False):
    """获取汇报记录详情的 JSON 业务字段.

    Attributes:
        journal_uuid: 日志唯一标识。协议字段为 journaluuid。
    """

    journal_uuid: Required[Annotated[str, Field(alias="journaluuid")]]


class GetRecordDetailResponse(StatusResponse):
    """获取汇报记录详情的返回字段.

    Attributes:
        info: 汇报详情。
    """

    info: Optional[JSONObject] = Field(None, description="汇报详情")


class GetRecordListBody(TypedDict, total=False):
    """批量获取汇报记录单号的 JSON 业务字段.

    Attributes:
        start_time: 开始时间。协议字段为 starttime。
        end_time: 结束时间。协议字段为 endtime。
        cursor: 分页游标。
        limit: 每页返回数量上限。
        filters: 过滤器列表。
    """

    start_time: Required[Annotated[int, Field(alias="starttime")]]
    end_time: Required[Annotated[int, Field(alias="endtime")]]
    cursor: Required[int]
    limit: Required[int]
    filters: list[JSONObject]


class GetRecordListResponse(StatusResponse):
    """批量获取汇报记录单号的返回字段.

    Attributes:
        journal_uuid_list: 汇报记录id列表。协议字段为 journaluuid_list。
        next_cursor: 下一次拉取游标。
        end_flag: 0代表还有数据，1代表已无数据。协议字段为 endflag。
    """

    journal_uuid_list: Optional[list[str]] = Field(
        None, alias="journaluuid_list", description="汇报记录id列表"
    )
    next_cursor: Optional[int] = Field(None, description="下一次拉取游标")
    end_flag: Optional[int] = Field(
        None, alias="endflag", description="0代表还有数据，1代表已无数据"
    )


class GetStatListBody(TypedDict, total=False):
    """获取汇报统计数据的 JSON 业务字段.

    Attributes:
        template_id: 模板 ID。
        start_time: 开始时间。协议字段为 starttime。
        end_time: 结束时间。协议字段为 endtime。
    """

    template_id: Required[str]
    start_time: Required[Annotated[int, Field(alias="starttime")]]
    end_time: Required[Annotated[int, Field(alias="endtime")]]


class GetStatListResponse(StatusResponse):
    """获取汇报统计数据的返回字段.

    Attributes:
        stat_list: 统计数据列表。
    """

    stat_list: Optional[list[JSONObject]] = Field(None, description="统计数据列表")


DownloadWedriveFileBody = DownloadWeDriveFileBody
DownloadWedriveFileResponse = DownloadWeDriveFileResponse
