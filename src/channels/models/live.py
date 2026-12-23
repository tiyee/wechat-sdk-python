"""视频号直播的数据模型."""

from typing import Optional, Union

from pydantic import Field

from ...core.models import BaseResponse
from ...core.models import StatusResponse as StatusResponse


class GetFinderLiveRecordListLiveList(BaseResponse):
    """直播记录条目.

    Attributes:
        export_id: 直播id。
        description: 直播描述。
        cover_url: 直播封面。
        nickname: 开播视频号昵称。
        head_url: 开播视频号头像。
    """

    export_id: Optional[str] = Field(None, description="直播id")
    description: Optional[str] = Field(None, description="直播描述")
    cover_url: Optional[str] = Field(None, description="直播封面")
    nickname: Optional[str] = Field(None, description="开播视频号昵称")
    head_url: Optional[str] = Field(None, description="开播视频号头像")


class GetFinderLiveRecordListResponse(BaseResponse):
    """查询当前视频号的直播记录的响应数据.

    Attributes:
        live_list: 直播记录列表。
    """

    live_list: Optional[list[GetFinderLiveRecordListLiveList]] = Field(
        None, description="直播记录列表"
    )


class GetFinderLiveNoticeRecordListLiveNoticeList(BaseResponse):
    """直播预告记录条目.

    Attributes:
        notice_id: 预约id。
        status: 预约状态。
        status_wording: 预约状态说明。
        start_time: 预约直播开始时间。
        description: 预约描述。
        nickname: 开播视频号昵称。
        head_url: 开播视频号头像。
    """

    notice_id: Optional[str] = Field(None, description="预约id")
    status: Optional[int] = Field(None, description="预约状态")
    status_wording: Optional[str] = Field(None, description="预约状态说明")
    start_time: Optional[str] = Field(None, description="预约直播开始时间")
    description: Optional[str] = Field(None, description="预约描述")
    nickname: Optional[str] = Field(None, description="开播视频号昵称")
    head_url: Optional[str] = Field(None, description="开播视频号头像")


class GetFinderLiveNoticeRecordListResponse(BaseResponse):
    """查询当前视频号的直播预约记录的响应数据.

    Attributes:
        live_notice_list: 直播预告记录列表。
    """

    live_notice_list: Optional[
        Union[
            GetFinderLiveNoticeRecordListLiveNoticeList,
            list[GetFinderLiveNoticeRecordListLiveNoticeList],
        ]
    ] = Field(None, description="直播预告记录列表")
