from typing import Optional

from pydantic import Field

from wechat_sdk.core.models import BaseRequest, BaseResponse
from wechat_sdk.core.models import StatusResponse as StatusResponse


class GetMediaMediaInfoAuditDetail(BaseResponse):
    status: Optional[int] = Field(
        None,
        description="审核状态，需要注意可能存在单个剧集的状态为审核通过，但是剧目整体是未通过的情况，而能不能获取播放链接取决于剧目的审核状态",
    )
    create_time: Optional[int] = Field(None, description="提审时间戳")
    audit_time: Optional[int] = Field(None, description="审核时间戳")
    reason: Optional[str] = Field(None, description="审核备注")
    evidence_material_id_list: Optional[list[str]] = Field(
        None,
        description="审核证据截图id列表，截图id可以用作获取永久素材接口的参数来获得截图内容",
    )


class GetMediaMediaInfo(BaseResponse):
    media_id: Optional[int] = Field(None, description="媒资文件id")
    create_time: Optional[int] = Field(None, description="上传时间，时间戳")
    expire_time: Optional[int] = Field(None, description="过期时间，时间戳")
    drama_id: Optional[int] = Field(None, description="所属剧目id")
    file_size: Optional[str] = Field(None, description="媒资文件大小，单位：字节")
    duration: Optional[int] = Field(None, description="播放时长，单位：秒")
    name: Optional[str] = Field(None, description="媒资文件名")
    description: Optional[str] = Field(None, description="描述")
    cover_url: Optional[str] = Field(None, description="封面图临时链接")
    original_url: Optional[str] = Field(None, description="原始视频临时链接")
    mp4_url: Optional[str] = Field(None, description="mp4格式临时链接")
    hls_url: Optional[str] = Field(None, description="hls格式临时链接")
    audit_detail: Optional[GetMediaMediaInfoAuditDetail] = Field(
        None, description="审核信息"
    )


class GetMediaResponse(BaseResponse):
    media_info: GetMediaMediaInfo = Field(
        description="单集视频的媒资详情，包含媒体 ID、播放时长、链接及审核信息"
    )


class GetMediaLinkMediaInfo(BaseResponse):
    media_id: Optional[int] = Field(None, description="媒资文件id")
    duration: Optional[int] = Field(None, description="播放时长，单位：秒")
    name: Optional[str] = Field(None, description="媒资文件名")
    description: Optional[str] = Field(None, description="描述")
    cover_url: Optional[str] = Field(None, description="封面图临时链接")
    mp4_url: Optional[str] = Field(None, description="mp4格式临时链接")
    hls_url: Optional[str] = Field(None, description="hls格式临时链接")


class GetMediaLinkResponse(BaseResponse):
    media_info: Optional[GetMediaLinkMediaInfo] = Field(
        None, description="媒体播放信息"
    )


class ListMediaMediaInfoList(BaseResponse):
    media_id: Optional[int] = Field(None, description="媒资文件id")
    create_time: Optional[int] = Field(None, description="上传时间，时间戳")
    expire_time: Optional[int] = Field(None, description="过期时间，时间戳")
    drama_id: Optional[int] = Field(None, description="所属剧目id")
    file_size: Optional[str] = Field(None, description="媒资文件大小，单位：字节")
    duration: Optional[int] = Field(None, description="播放时长，单位：秒")
    name: Optional[str] = Field(None, description="媒资文件名")
    description: Optional[str] = Field(None, description="描述")
    cover_url: Optional[str] = Field(None, description="封面图临时链接")
    original_url: Optional[str] = Field(None, description="原始视频临时链接")
    mp4_url: Optional[str] = Field(None, description="mp4格式临时链接")
    hls_url: Optional[str] = Field(None, description="hls格式临时链接")
    audit_detail: Optional[GetMediaMediaInfoAuditDetail] = Field(
        None, description="审核信息"
    )


class ListMediaResponse(BaseResponse):
    media_info_list: Optional[list[ListMediaMediaInfoList]] = Field(
        None, description="媒体文件信息列表"
    )


class DeleteMediaRequest(BaseRequest):
    media_id: int = Field(description="媒资文件id。")


class GetMediaRequest(BaseRequest):
    media_id: int = Field(description="媒资文件id。")


class GetMediaLinkRequest(BaseRequest):
    media_id: int = Field(description="媒资文件id。")
    t: int = Field(description="播放地址的过期时间戳。")
    us: Optional[str] = Field(None, description="链接标识。")
    exper: Optional[int] = Field(
        None, description="试看时长，单位：秒，最大值不能超过视频长度。"
    )
    r_limit: Optional[int] = Field(
        None,
        alias="rlimit",
        le=9,
        description="最多允许多少个不同 IP 的终端播放，以十进制表示，最大值为9，不填表示不做限制。",
    )
    wh_ref: Optional[str] = Field(
        None,
        alias="whref",
        pattern=r"^[^,]+(?:,[^,]+){0,9}$",
        description="允许访问的域名列表，支持1条 - 10条，用半角逗号分隔。",
    )
    bk_ref: Optional[str] = Field(
        None,
        alias="bkref",
        pattern=r"^[^,]+(?:,[^,]+){0,9}$",
        description="禁止访问的域名列表，支持1条 - 10条，用半角逗号分隔。",
    )


class ListMediaRequest(BaseRequest):
    drama_id: Optional[int] = Field(None, description="剧目 ID。")
    media_name: Optional[str] = Field(None, description="按媒资名称精确匹配。")
    media_name_fuzzy: Optional[str] = Field(None, description="按媒资名称模糊匹配。")
    start_time: Optional[int] = Field(None, description="查询时间范围的起点。")
    end_time: Optional[int] = Field(None, description="查询时间范围的终点。")
    limit: Optional[int] = Field(None, description="每次请求的记录数上限。")
    offset: Optional[int] = Field(None, description="从首条记录起计算的分页偏移量。")
