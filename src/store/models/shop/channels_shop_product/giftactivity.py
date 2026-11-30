from typing import Annotated, Optional

from pydantic import Field

from wechat_sdk.core.models import (
    BaseRequest,
    BaseResponse,
    JSONValue,
    RequestFields,
    RequestObject,
)
from wechat_sdk.core.models import StatusResponse as StatusResponse


class GiftActivityDetail(RequestFields, total=False):
    main_products: Optional[
        Annotated[list[JSONValue], Field(min_length=1, max_length=1000)]
    ]


class AddGiftActivityResponse(BaseResponse):
    activity_id: Optional[str] = Field(None, description="买赠活动 ID ，创建成功后返回")


class AddGiftActivityRequest(BaseRequest):
    activity_id: Optional[int] = Field(
        None, description="买赠活动 id ，如果不填，则自动生成。"
    )
    title: str = Field(description="买赠活动标题。")
    start_time: int = Field(
        description="买赠活动开始时间(秒级时间戳)，只能取大于等于当前时间的值，且距离当前时间不得超过 30 天。"
    )
    end_time: int = Field(description="买赠活动结束时间(秒级时间戳)。")
    detail: RequestObject[GiftActivityDetail] = Field(description="活动详情。")


class DeleteGiftActivityRequest(BaseRequest):
    activity_id: int = Field(description="买赠活动 ID。")


class StopgiftactivityRequest(BaseRequest):
    activity_id: str = Field(description="买赠活动 ID。")
