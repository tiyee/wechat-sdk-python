from typing import List

from pydantic import Field

from wechat_sdk.core.models import BaseRequest, JSONValue
from wechat_sdk.core.models import StatusResponse as StatusResponse


class NovelReaderSetRecmdNovelRequest(BaseRequest):
    recmd_type: int = Field(
        description="推荐小说的类型：1-android(付费小说) 2-ios(全文免费小说)。"
    )
    book_id_list: List[JSONValue] = Field(description="推荐小说的 book_id 数组。")
