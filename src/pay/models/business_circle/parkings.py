from typing import Optional

from pydantic import Field

from wechat_sdk.core.models import BaseRequest
from wechat_sdk.core.models import EmptyResponse as EmptyResponse


class SyncRequest(BaseRequest):
    sub_mch_id: Optional[str] = Field(None, alias="sub_mchid", description="子商户号。")
    brand_id: int = Field(alias="brandid", description="品牌ID。")
    app_id: str = Field(alias="appid", description="调用账号的 AppID")
    open_id: str = Field(alias="openid", description="用户标识。")
    plate_number: str = Field(description="车牌号。")
    state: str = Field(description="状态。")
    time: str = Field(description="时间。")
