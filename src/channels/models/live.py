from typing import Optional, Union

from pydantic import Field

from wechat_sdk.core.models import BaseResponse
from wechat_sdk.core.models import StatusResponse as StatusResponse


class GetFinderLiveRecordListLiveList(BaseResponse):
    export_id: Optional[str] = Field(None, description="直播id")
    description: Optional[str] = Field(None, description="直播描述")
    cover_url: Optional[str] = Field(None, description="直播封面")
    nickname: Optional[str] = Field(None, description="开播视频号昵称")
    head_url: Optional[str] = Field(None, description="开播视频号头像")


class GetFinderLiveRecordListResponse(BaseResponse):
    live_list: Optional[list[GetFinderLiveRecordListLiveList]] = Field(
        None, description="直播记录列表"
    )


class GetFinderLiveNoticeRecordListLiveNoticeList(BaseResponse):
    notice_id: Optional[str] = Field(None, description="预约id")
    status: Optional[int] = Field(None, description="预约状态")
    status_wording: Optional[str] = Field(None, description="预约状态说明")
    start_time: Optional[str] = Field(None, description="预约直播开始时间")
    description: Optional[str] = Field(None, description="预约描述")
    nickname: Optional[str] = Field(None, description="开播视频号昵称")
    head_url: Optional[str] = Field(None, description="开播视频号头像")


class GetFinderLiveNoticeRecordListResponse(BaseResponse):
    live_notice_list: Optional[
        Union[
            GetFinderLiveNoticeRecordListLiveNoticeList,
            list[GetFinderLiveNoticeRecordListLiveNoticeList],
        ]
    ] = Field(None, description="直播预告记录列表")
