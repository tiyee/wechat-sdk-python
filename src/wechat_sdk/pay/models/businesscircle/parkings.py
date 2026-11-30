from typing import Optional

from pydantic import Field

from wechat_sdk.core.models import BaseRequest
from wechat_sdk.core.models import EmptyResponse as EmptyResponse


class SyncRequest(BaseRequest):
    sub_mchid: Optional[str] = Field(None, description="子商户号。")
    brandid: int = Field(description="品牌ID。")
    appid: str = Field(description="调用账号的 AppID")
    openid: str = Field(description="用户标识。")
    plate_number: str = Field(description="车牌号。")
    state: str = Field(description="状态。")
    time: str = Field(description="时间。")
