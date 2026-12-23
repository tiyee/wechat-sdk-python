"""微信小店商品送礼活动的数据模型."""

from typing import Annotated, Optional

from pydantic import Field

from .....core.models import (
    BaseRequest,
    BaseResponse,
    JSONValue,
    RequestFields,
    RequestObject,
)
from .....core.models import StatusResponse as StatusResponse


class GiftActivityDetail(RequestFields, total=False):
    """活动详情.

    Attributes:
        main_products: 主营商品，最小长度为 1，最大长度为 1000。
    """

    main_products: Optional[
        Annotated[list[JSONValue], Field(min_length=1, max_length=1000)]
    ]


class AddGiftActivityResponse(BaseResponse):
    """创建赠品活动的响应数据.

    Attributes:
        activity_id: 买赠活动 ID ，创建成功后返回。
    """

    activity_id: Optional[str] = Field(None, description="买赠活动 ID ，创建成功后返回")


class AddGiftActivityRequest(BaseRequest):
    """创建赠品活动的请求参数.

    Attributes:
        activity_id: 买赠活动 id ，如果不填，则自动生成。
        title: 买赠活动标题。
        start_time: 买赠活动开始时间(秒级时间戳)，只能取大于等于当前时间的值，且距离当前时间不得超过 30 天。
        end_time: 买赠活动结束时间(秒级时间戳)。
        detail: 活动详情。
    """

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
    """删除赠品活动的请求参数.

    Attributes:
        activity_id: 买赠活动 ID。
    """

    activity_id: int = Field(description="买赠活动 ID。")


class StopGiftActivityRequest(BaseRequest):
    """停止赠品活动的请求参数.

    Attributes:
        activity_id: 买赠活动 ID。
    """

    activity_id: str = Field(description="买赠活动 ID。")
