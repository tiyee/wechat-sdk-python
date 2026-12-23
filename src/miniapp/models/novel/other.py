"""小程序小说辅助服务的数据模型."""

from typing import List

from pydantic import Field

from ....core.models import BaseRequest, JSONValue
from ....core.models import StatusResponse as StatusResponse


class NovelReaderSetRecmdNovelRequest(BaseRequest):
    """设置小说作品的读后推荐的请求参数.

    Attributes:
        recmd_type: 推荐小说的类型：1-android(付费小说) 2-ios(全文免费小说)。
        book_id_list: 推荐小说的 book_id 数组。
    """

    recmd_type: int = Field(
        description="推荐小说的类型：1-android(付费小说) 2-ios(全文免费小说)。"
    )
    book_id_list: List[JSONValue] = Field(description="推荐小说的 book_id 数组。")
